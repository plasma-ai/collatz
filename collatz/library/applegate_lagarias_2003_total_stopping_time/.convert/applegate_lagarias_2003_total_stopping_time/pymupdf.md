LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1

ITERATES


DAVID APPLEGATE AND JEFFREY C. LAGARIAS


Abstract. The total stopping time σ∞(n) of a positive integer n is the min

imal number of iterates of the 3x + 1 function needed to reach the value


1, and is +∞ if no iterate of n reaches 1. It is shown that are infinitely


many positive integers n having a finite total stopping time σ∞(n), such that


σ∞(n) > 6.14316 log n. The proof involves a search of 3x +1 trees to depth 60,


A heuristic argument suggests that for any constant γ < γBP ≈ 41.677647,


a search of all 3x + 1 trees to sufficient depth could produce a proof that


there are infinitely many n such that σ∞(n)      - γ log n. It would require a


very large computation to search 3x + 1 trees to a sufficient depth to produce


a proof that the expected behavior of a “random” 3x + 1 iterate, which is

γ = log 42 /3 [≈] [6][.][95212][,] [occurs] [infinitely] [often.]


AMS Subject Classification (2000): Primary 11B83, Secondary 11Y16,


58F13


1. Introduction


The 3x + 1 problem concerns the behavior under iteration of the 3x + 1 function


T : Z �→ Z given by



T (n) =










n2 if n ≡ 0 (mod 2)



(1) T (n) =
3n+1

 2 if n ≡ 1 (mod 2)



The notorious 3x +1 Conjecture asserts that for each n ≥ 1, some iterate T [(][k][)] (n) =


1. It has been verified for all n < 2.702 × 10 [16] by Oliveira e Silva [11], whose sub

sequent computations have extended this bound to 1.000 × 10 [17] . The dynamical


Date: March 7, 2001.


1


2 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


behavior of the 3x + 1 function has been extensively studied. It is a determinis

tic process which nevertheless appears to exhibit a kind of pseudorandom behav

ior. Surveys on the 3x + 1 problem can be found in Lagarias [8], M¨uller [10] and


Wirsching [15].


To study the behavior of iterates of the 3x + 1 function on the positive integers


quantitatively, we make the following definitions. For each n we call the minimal


k such that T [(][k][)] (n) = 1 the total stopping time of n and denote it σ (n), letting
∞

σ (n) = ∞ if it is otherwise undefined. A rescaled version of the total stopping
∞

time, which we call the stopping time ratio γ(n), defined by


(2) γ(n) := [σ][∞][(][n][)]
log n [.]


A trajectory converges if it has a finite total stopping time, and we consider it to


consist of n and all its iterates up to the first iterate k with T [(][k][)] (n) = 1. Its parity


sequence v(n) is the zero-one vector of length σ (n) giving the residue (mod 2)
∞

of n and its iterates up to T [(][k][−][1)] (n). The ones-ratio ρ(v) of a zero-one vector


v is the ratio of the number of ones in the vector to its length. By extension


the ones ratio ρ(n) of a convergent trajectory is defined to be the fraction of odd


integers appearing in its parity sequence, i.e. the ones-ratio ρ(v(n)). For example,


the trajectory of n = 3 is (3, 5, 8, 4, 2, 1), with total stopping time σ (3) = 5,
∞

parity sequence v(3) = (1, 1, 0, 0, 0) and ones-ratio ρ(3) = 5 [2] [=] [0][.][4][.] [In] [this] [case]

γ(3) = log 35 [≈] [4][.][5512][.]


This paper is concerned with rigorous results concerning the behavior of the

stopping time ratio γ(n). It is well known that γ(n) ≥ log 21 [for] [all] [n][,] [and] [that]

equality holds exactly for n = 2 [k] for k ≥ 1. In this paper our object is to get


lower bounds for the stopping time ratio, of the form γ(n) ≥ γ, for some constant


γ - log 21 [,] [that] [hold] [for] [infinitely] [many] [n][.] [We] [note] [that] [study] [of] [the] [size] [of] [the]


stopping time ratio is essentially the same as studying the size of the ones-ratio, as


given by the following bounds. For any convergent trajectory one has


1
(3) γ(n) ≥
log 2 − ρ(n) log 3 [,]


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 3


while if ρ(n) ≤ .61 then, for any positive ǫ,


1
γ(n) ≤
log 2 − ρ(n) log 3 [+][ ǫ,]


holds provided n is sufficiently large, with n - n0(ǫ). (It is believed that the


condition ρ(n) ≤ .61 should hold for all sufficiently large integers, see below, while


to get a uniform bound in terms of ǫ as above, one needs only assume ρ(n) ≤ c0 <

log 2log 3 [≈] [.][63092][.][) Our] [actual] [analysis] [will] [be] [based] [on] [study] [of] [the] [ones-ratio.]


As background, we review the current conjectures about the size of the stop

ping time ratio. These conjectures were suggested by theoretical results proved for


stochastic models; these models make predictions about the total stopping time


function which successfully match experimental evidence for iterates of the 3x + 1


function. Simple models for average-case behavior of the stopping time function


appear in Crandall [7], Lagarias [8], Rawsthorne [12], Lagarias and Weiss [9] and


Borovkov and Pfeifer [6]. These models predict that the average value of γ(n)


should be


2
log 4/3 [≈] [6][.][95212][,]


which corresponds to a ones-ratio of 2 [1] [,] [and] [that] [nearly] [all] [values] [of] [γ][(][n][)] [should]

be within O(( √log1 n ) [1+][ǫ] ) of this value. This is well supported by experimental


evidence.


Lagarias and Weiss [9] also developed stochastic models to describe the maximal


values attained by the total stopping time. These models are are analyzed using the


theory of large deviations. They predict that the limit superior of γ(n) as n →∞


should be a certain constant γBP ≈ 41.677647, which corresponds to a ones-ratio of


about 0.609091. (This constant is the solution to a certain functional equation given


in [9].) The occurrence of values close to the extremal one are extremely rare events


whose probability can be estimated in the stochastic models, see [9, Section 6]). For


example, the largest value to be expected for n < 10 [17] is about 32, and Oliveira


e Silva’s record number is n = 1, 008, 932, 249, 296, 231 with σ (n) = 1142 and
∞

γ(n) ≈ 33.0558. Backwards search methods have uncovered some larger integers


4 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


which have larger values of γ(n). V. Vyssotsky [13] found that γ(n) ≈ 35.2789 for


n = 37, 664, 971, 860, 959, 140, 595, 765, 286, 740, 059,


which has σ (n) = 2565. He also found the current record value for γ(n) of about
∞

36.40, coming from a number around 10 [110] .


We now turn to the problem considered here, that of obtaining bounds α such


that there are provably infinitely many positive n having γ(n) ≥ γ. The current


best value of α is that associated to the family of numbers n = 2 [k] - 1. It is well


known that after k iterations one reaches T [(][k][)] (n) = 3 [k] - 1. Since this number


cannot get to 1 any faster than a power of 2 (which in fact occurs for k = 2), one


obtains the rigorous lower bound


(4) γ(2 [k] - 1) ≥ [log 2 + log 3] ≈ 3.729.
(log 2) [2]


This corresponds to a ones ratio about 0.387. It is expected that the numbers 3 [k] −1


for most k have iterates behaving like a “random” integer, in which case the lower


bound (4) could be significantly improved for infinitely many k. However, as far as


is currently known, it could be the case that for each ǫ > 0 the bound


1
σ (3 [k]         - 1) < (
∞ log 2 [+][ ǫ][) log(3][k][ −] [1)][,]


holds for all sufficiently large k; if so then (4) could not be improved upon, asymp

totically as k →∞..


The object of this paper is to improve this lower bound, as follows.


Theorem 1.1. There exist infinitely many n ≥ 1 having a convergent trajectory

with a ones-ratio of at least [14] 29 [≈] [0][.][4827][.] [Thus] [there] [is] [an] [infinite] [set] [of] [positive]


integers n such that γ(n) is finite and


29
(5) γ(n) ≥
29 log 2 − 14 log 3 [≈] [6][.][14316][.]


This result is proved by a study of all 3x + 1 trees to depth 60, by extensive


computation, involving paths with up to 29 ones. In the rest of the paper we


describe 3x + 1 trees, the form of proof certificates for lower bounds of the kind in


Theorem 1.1 and the computations.


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 5


2. 3X + 1 Trees


The 3x + 1 iteration when run backwards from any fixed integer a produces a


tree of preimages of a.


A 3x + 1 tree Tk(a) is a rooted, labelled tree of depth k, representing the inverse

iterates T [−][j] (a) for 0 ≤ j ≤ k. The inverse map T [−][1] (n) is multivalued:



T [(][−][1)] (n) =










{2n} if n ≡ 0 or 1 (mod 3),


{2n, [2][n] 3 [−][1] } if n ≡ 2 (mod 3).



The root node a is at depth 0, and a node labelled n at depth d of the tree is


connected by an edge to a node labelled T (n) at depth d − 1 of the tree [1] . Thus


the depth of a node is the number of edges in a path from it to the root node. As


described in [8], the nodes labelled n ≡ 0 (mod 3) give rise only to a linear chain of


nodes labelled n [′] ≡ 0 (mod 3) at higher levels. It is convenient to remove all such


nodes and study a “pruned” tree Tk [∗][(][n][)] [consisting] [of] [nodes] [n] [≡] [0] [(mod] [3).] [That]


is, we study the inverse map on the set of positive integers n̸ ≡ 0 (mod 3) given by



k [∗][(][a][).] [(Nodes] [n] [≡] [5] [(mod] [9)] [are]



T [∗][(][−][1)] (n) =










{2n} if n ≡ 1, 4, 5 or 7 (mod 9),


{2n, [2][n] 3 [−][1] } if n ≡ 2 or 8 (mod 9).



Figure 1 presents some examples of Tk(a) and Tk [∗]



circled to indicate that they have some preimage T [−][1] (n) ≡ 0 (mod 3), and nodes


n ≡ 0 (mod 3) are indicated with a square.)


We assign to each edge of a 3x + 1 tree between depth d and d − 1 an edge label


0 or 1, which is the value n (mod 2) of the endpoint node at depth d. Traversing


a path from a leaf node labelled n in Tk [∗][(][a][)] [at] [depth] [d] [to] [the] [root] [node] [a][,] [the]

successive edge labels encode the initial part of the parity vector v(n) of n, and the


zero-one weight vector w(n; a) is the reversal of the vector v(n) to the root and


gives the sequence of edge labels from the root node to the node n. The weight w


of such a path is the sum of the edge labels on the path, and we sometimes say that

the node n has weight w(n). Note that [w][(] d [n][)] is the ones-ratio of this vector along


1We adopt a convention of “unrolling” any cycles under T, so that the same node label may


appear at different levels of the tree if a cycle is present, cf. Figure 1.


6 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


the path. The max-weight wmax(a) of a tree Tk [∗][(][a][)] [is] [the] [largest] [weight] [among] [all]

paths from a leaf node to the root node. Thus [w][max] k [(][a][)] is the maximal ones-ratio

among any path in the tree Tk [∗][(][a][)] [from] [a] [depth] [k] [node] [to] [the] [root.]

The structure of a pruned 3x + 1 tree Tk [∗][(][a][)] [of] [depth] [k] [is] [its] [isomorphism]


class as a rooted, edge-labelled tree. That is, we say that two pruned 3x + 1



trees Tk [∗]



k [∗][(][a][)] [and] [T] k [∗]



k [∗][(][b][)] [have] [the] [same] [structure] [if] [they] [are] [isomorphic] [as] [rooted]



trees by an isomorphism that preserves edge labels. The structure of a “pruned”


3x + 1 tree Tk [∗][(][a][)] [is] [completely] [determined] [by] [knowledge] [of] [a] [(mod] [3][l][+2][),] [where]

l = wmax(a). To demonstrate this, we grow the tree from the root, labelling each


new node n (mod 3 [m] ), where m is determined recursively, as follows. The root


node is assigned m = wmax(a) + 2. For each node n (mod 3 [m] ) at level d, we assert


m ≥ 2, and if n ≡ 1, 4, 5 or 7 (mod 9) there is a single edge labelled 0 to a node


at level d + 1 labelled 2n (mod 3 [m] ). If n ≡ 2 or 8 (mod 9), there is one node


at depth d + 1 as above plus a second edge labelled 1 to a node at depth d + 1


labelled (2n − 1)/3 (mod 3 [m][−][1] ). Since we started with m = wmax(a) + 2 at the


root node, and since no path has more than wmax(a) edge labels of 1, the value of


the exponents m stays at least 2 all the way to, and including, the leaves at level k.


We can improve on this bound, in one circumstance. We say that a tree Tk [∗][(][a][)]

is critical at max-weight (or max-level) l if it has max-weight wmax(a) = l and if




 - [�]

 



4



t



16 t t 5 t 4 t 1



64


32


16


8


4



t


t



t t



5



t t



20 t t 6



10



t



t



20


10



t


t



t



t



8




 - [�]

 




 - [�]

 



64


32



t


t



t



2



t



3



16



t



4 t
✟ [✟✟✟✟✟✟]



t




 - [�]

 



t



t



t



❦t 16 t t❦



t

❦



5



1



t



8


4



t



2



t



5

 - [�]

 



1 t



t



(i) T5(1) (ii) T5(4) (iii) T5 [∗][(4)]



Figure 1. 3x + 1 trees Tk(a) and “pruned” 3x + 1 tree Tk [∗][(][a][)]


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 7


all nodes at depth k − 1 have weights wmax(a) − 1 or less in their path to the root.


The structure of a critical tree is completely determined by a (mod 3 [l][+1] ) where


l = wmax(a), rather than a (mod 3 [l][+2] ). The proof is the same as before, noting


that the exponent m ≥ 2 on every node up to and including depth k − 1, but m = 1


may occur on some leaf nodes, on paths of weight exactly wmax(a).


For trees of depth k one has l ≤ k, and the case l = k is necessarily critical,


so by the discussion above all pruned tree structures Tk [∗][(][a][)] [are] [determined] [by]

a (mod 3 [k][+1] ). Thus there are at most 2 · 3 [k] distinct pruned tree structures Tk [∗][(][a][)]

of depth k. The actual number R(k) of distinct tree structures is smaller but still


grows exponentially in k.


We now suppose given as data a congruence class a (mod 3 [l][+1] ), and from it we


may grow a “pruned” 3x + 1 tree with root a to the (unique) depth k at which it


becomes critical with max-weight l. We represent a (mod 3 [l][+1] ) as a ternary (or


3-adic) vector c = c(a) = (c0, c1..., cl) of length l + 1, where



a = (clcl−1...c0)3 =



l
�j=0



cj3 [j],



with cj ∈{0, 1, 2}. We label this tree T[l [∗] ] [(][c][).] [Using] [the] [procedure] [above,] [we] [can]

construct node labels for this tree consisting of such 3-adic vectors of variable length


m at each node. Figure 2 illustrates this, depicting the “pruned” tree T5 [∗][(4),] [which]

is critical with max-weight 2, and the same tree T[2](011) computed using root value


4 (mod 27).


We define the ones-ratio ρ(c) for a critical tree T[l [∗] ] [(][c][)] [to] [be]


ρ(c) := [l]

k [,]


where k is the depth of the tree, and l is its criticality level.


3. Lower Bound Certificates


We describe a finite set of information (“certificates”) that are sufficient to yield


proof that there are infinitely many n ≥ 1 having a finite total stopping time whose


8 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


depth



128


64


32


16


8





202


101


012


121


022













4


3


2


1











(i) `T` 6 [∗][(4)] (ii) `T` [3] [∗] [(011)]



6 [∗][(4)]



(ii) `T` [∗]



Figure 2. “Pruned” 3x + 1 tree T[k [∗] ] [(][c][)] [with] [c][ = 110,] [for] [a][ = (011)][3][.]



ones-ratio satisfies the lower bound


(6) ρ(n) ≥ α .


Definition 3.1. A prefix code C for ternary sequences is a finite set of codewords


c = (c0, c1, . . ., cl) ∈{0, 1, 2} [l][+1] of varying lengths l = l(c) having the properties:


(i) If c, c [′] ∈C with c = c [′], then c is not a prefix of c [′] or vice-versa.


(ii) Any infinite sequence s = (s1, s2, s3, . . . ) ∈{0, 1, 2} [N][0] has an initial segment


(s1, s2, . . ., sl+1) that is a codeword in C.


Definition 3.2. A (lower bound) certificate for ones-ratio α consists of:


(i) A finite list C of residue classes a (mod 3 [l][+1] ) for various lengths, l = l(a),


which are exhaustive, in the sense that their associated vectors c(a), together


with the additional vector c0 = 0, form a (ternary) prefix code.


(ii) With each a ∈C with a (mod 3 [l][+1] ) is given a critical path vector w(a) ∈


{0, 1} [k], where k satisfies


l/k ≥ α,


such that w(a) has weight at most l, and if it has weight exactly l, then a one


occurs in its last coordinate, and w(a) = w(n; a) for some leaf node of this


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 9


a (mod 3 [l][+1] ) l k critical path
01 1 2 01
11 1 2 01
021 2 6 000101
121 2 6 000101
0221 3 9 000001101
1221 3 9 000001101
02221 4 12 000100000111
12221 4 11 00010001011
22221 4 11 00010001011
02 1 1 1
12 1 3 001
22 1 1 1
Table 1. Certificate for ρ = [1] 3 [.]


3x + 1 tree, i.e. w(a) is a labelled path in the (3x + 1) tree of a (mod 3 [l][+1] ),


from the root node to some node at depth k.


The certificate vector certifies that the associated critical tree T[l [∗] ] [(][c][(][a][))] [with] [max-]

level l has depth [2] k [′] with k [′] ≤ k and has ones-ratio l/k [′] ≥ α.


As an example, we present in Table 1 a certificate for level α = 1/3. In this table


the numbers a (mod 3 [l][+1] ) are represented in their ternary expansion, so form a


suffix code, rather than a prefix code. (The vectors c(a) reverse the order of the


digits.) This certificate has max-weight 4 and max-depth 12, and consists of 12


different trees.


Definition 3.3. A strong lower bound certificate for ones-ratio α consists of a finite


list C as above satisfying:


(i’) Same as (i) above.


(ii’) With each a (mod 3 [l][+1] ) ∈C are given two critical path vectors wj(a) ∈


{0, 1} [k][j], with weights lj ≤ l, respectively, such that neither is a prefix of the


other, and where kj and lj satisfy


lj/kj ≥ α,


2A single path is a 3x + 1 tree sometimes can be grown to a depth greater than k, from


knowledge of a (mod 3 [l][+1] ), as long as it has weight at most l, and if exactly weight l then it has


a one in its last coordinate.


10 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


and if wj has weight exactly l then it has a 1 in its last coordinate, and each


wj(a) can be found as a labeled path of length kj from the root in the 3x + 1


tree of a (mod 3 [l][+1] ).


As an example, there exists a strong lower bound certificate for α = [1] 3 [which has]


max-weight 4 and max-depth 12, the same as the lower bound certificate above,


but which consists of 42 trees. It appears in Table 2 below.


Theorem 3.1. (i) The existence of a lower bound certificate for ratio α implies:


Given any a ≥ 1 with a̸ ≡ 0 (mod 3), not in a cycle, there exist infinitely many n


having


(7) T [(][k][)] (n) = a,


for some k ≥ 1, and such that the ones-ratio ρ(n; a) := ρ(w(n; a)) of the path from


n to a has


(8) ρ(n; a) = l/k ≥ α,


(ii) The existence of a strong lower bound certificate for ones-ratio α implies: Given


any a ≥ 1 with a ≡ 0 (mod 3) the number of n ≤ x with T [(][k][)] (n) = a for some


k ≥ 1 and with


(9) ρ(n; a) = l/k ≥ α,


is at least c(a)x [δ] for certain c(a) > 0 and δ = δ(a) > 0.


Proof. (i) Since a is not in a cycle, all the nodes in the (infinite) “pruned” 3x + 1


tree T [∗] (n) with root node a have distinct values.

We can find an infinite path s = (s1, s2, s3, . . . ) ∈{0, 1} [N][0] from the root node


a in T [∗] (a) which contains infinitely many nodes satisfying (8). View a as a 3-adic

integer, encoded as


c(a) = (c0, c1, c2, c3, . . . ) ∈{0, 1, 2} [N][0] ;


in which c0 = 0 and cj = 0 for all sufficiently large j. Then c(a) has a prefix in the


certificate C, of length l + 1, say. By property (ii) of the certificate, there exists a


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 11


a (mod 3 [l][+1] ) l k1 critical path 1 k2 critical path 2
001 2 4 0101 6 010001
101 2 4 0101 5 00011
201 2 5 00011 6 010001
0011 3 7 0100101 8 01000011
1011 3 7 0100101 9 010010001
2011 3 8 01000011 9 010010001
111 2 3 010 3 011
211 2 3 011 5 01001
0021 3 8 00010101 9 000100011
1021 3 6 000101 9 000100011
02021 4 10 0001010101 12 000101010001
12021 4 10 0001010101 11 00010100011
22021 4 11 00010100011 12 000101010001
0121 3 8 00000111 9 000101001
1121 3 7 0001011 8 00000111
2121 3 7 0001011 9 000101001
00221 4 11 00000100111 12 000001101001
10221 4 10 0000011011 12 000001101001
20221 4 10 0000011011 11 00000100111
01221 4 11 00000110101 12 000001100011
11221 4 11 00000110101 12 000100010101
21221 4 9 000001101 12 000100010101
002221 5 14 00010000011101 15 000100000110011
102221 5 12 000100000111 15 000100010100101
202221 5 14 00010000011101 15 000100010100101
12221 4 11 00010001011 12 000100000111
22221 4 11 00010001011 12 000001001101
02 1 1 1 3 001
012 2 5 00101 6 000011
0112 3 7 0010101 8 00100011
1112 3 7 0010101 9 001010001
2112 3 8 00100011 9 001010001
212 2 3 001 6 000011
022 2 4 1001 6 100001
122 2 2 11 4 1001
222 2 2 11 6 100001
Table 2. Strong certificate for ρ = 3 [1]


path in the associated tree T[l [∗] 1] [(][c][(][a][))] [from] [leaf] [node] [n] [to] [a] [with]


T [(][k][1][)] (n1) = a


and



ρ(n; a) = [l][1]



(10) ρ(n; a) = ≥ α,



k1


12 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


where k1 is the depth of T[l [∗] ] [(][c][(][a][)).] [Now] [n][1] [∈] [Z][≥][0] [is] [not] [in] [a] [cycle] [and] [n][1] [≡] [0]

( mod 3), so we can repeat the same construction; finding a prefix of c(n1) of length


l2 + 1, say, with tree T[l [∗] 2] [(][c][(][n][1][))] [of] [depth] [k][2] [having] [a] [path] [from leaf] [node] [n][2] [to] [n][1]

with


T [(][k][2][)] (n2) = n1


and



ρ(n2, n1) = [l][2]

k2



≥ α .



Thus


and



T [(][k][1][+][k][2][)] (n2) = a



l2

(11) ρ(n2, a) ≥ min, [l][1] ≥ α .

                 - k2 k1                  


k1



ρ(n2, a) ≥ min



l2

- k2



, [l][1]



Continuing inductively, we find an infinite chain a ← n1 ← n2 ← n3 ← . . . for


which (7) and (8) hold.


(ii) We use a similar argument. Suppose first that a is not in a cycle. Then



at the first round we find two different paths in T[l [∗]




[l [∗] 1] [(][c][(][a][))] [with] [n][1] [→] [a][,] [n][′]




[′] 1 [→] [a]



satisfying (8). At the j-th stage we produce 2 [j] distinct elements nj → a satisfying


(8). Furthermore, if the largest depth tree T[l [∗] ] [(][c][) for][ c][ ∈C] [is][ d][ then, all the elements]

nj are at depth at most jd from the root node a, hence each such element satisifes


nj ≤ 2 [jd] a. Let πa [α][(][x][)] [count] [the] [number] [of] [elements] [≤] [x] [which] [satisfy] [(7)] [and] [(8).]

It follows that for 2 [jd] a ≤ x < 2 [(][j][+][i][)][d] a we have



a [α][(][x][)][ ≥] [2][j] [>] [1]



x 1/d

(12) πa [α][(][x][)][ ≥] [2][j] [>] [1] = c(a)x [1][/d]

2 a

               -               


π [α]



2



x
a




with c(a) = 2 [1] [a][−][1][/d][.]



Now suppose that a is in a cycle, i.e. is periodic. Then in the first tree T[l [∗] ] [(][c][(][a][))]



at least one of the two preimages n1 and n [′] 1 [of] [a] [that] [satisfies] [(9)] [cannot] [be] [in] [the]


periodic cycle containing a. Let it be n1, and we may then apply the argument


above to the tree with root n1 for which



n [α] 1 [(][x][)][ ≥] [1]



π [α]




[.]
2 [(][n][1][)][−][1][/d][x][1][/d]


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 13


But any such element n → n1 → a by adjoining the path from n1 to a, and the


inequality (11) gives


ρ(n, a) ≥ min[ρ(n, n1), ρ(n1, a)] ≥ α .


Thus



(13) πa [α][(][x][)][ ≥] [π] n [α] 1 [(][x][)][ ≥] [1] [≥] [1] [,]
2 [(][n][1][)][−][1][/d][x][1][/d] 4 [a][−][1][/d][x][1][/d]



π [α]



a [α][(][x][)][ ≥] [π] n [α]



n [α] 1 [(][x][)][ ≥] [1]



since n1 ≤ 2 [d] a.


Theorem 3.1 reduces the problem of finding lower bounds for ρ(n) for infinitely


many n to that of finding suitable certificates, resp. strong certificates. Such


certificates can be searched for by computer, as we describe next. We note that for

any fixed α > 2 [1] [the stochastic models studied in Lagarias and Weiss [9] predict that]

the number of n ≤ x that have ρ(n) ≥ α is bounded above by x [γ][(][α][)+][o][(1)] for a certain


exponent γ(α) < 1. (The value γ(α) is effectively computable as the fixed point of


a certain functional equation.) It follows that strong lower bound certificates for


such α, if they could be found, would produce a lower bound qualitatively of the


correct form as what would be expected from the stochastic model predications,


but (presumably) with a much smaller exponent than γ(α).


4. Computational Results


We may search for lower bound certificates resp. strong lower bound certificates


by a “greedy” algorithm, as follows.


Certificate Search Algorithm.


(0) Input Data: α with 0 < α < 1.


(1) Initialization: C = {cij : i ∈{1, 2}, j ∈{0, 1, 2}} with cij = (i, j) ∈{0, 1, 2} [2] .


Set level l = 1. Declare all vectors cij ∈C open.


(2) Tree Test Step: Select an open vector c ∈C, and let l + 1 be the length of


c. Compute Tl [∗][(][c][)] [and] [determine] [its] [depth] [d] [=] [d][(][l,][ c][).] [If] [l/d] [≥] [α] [declare]


the vector c closed. Otherwise split c into three vectors of length l + 2, (c, 0),


(c, 1) and (c, 2), at level l + 1. Update C by deleting c and adding the three


new vectors. Declare the three new vectors open.


14 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


(3) Termination Test: If all c ∈C are closed, halt. Otherwise, repeat the tree


test step.


In order to keep the set of open prefixes C as small as possible during this


algorithm, it is convenient to choose at each test step to examine an open prefix


vector that is one of those currently of greatest level.


This algorithm is not guaranteed to halt, but if it does, it produces a lower


bound certificate for ratio α. The correctness of the algorithm is based on the


observation that C is a prefix code at all times: the “splitting” step replacing c by


(c, 0), (c, 1) and (c, 2) preserves the prefix code property. It is also easy to see that


the algorithm will find a certificate C if any certificate exists for ones-ratio α, and


it will be one of minimal depth.


The algorithm above is easily modified to give a Strong Certificate Search Algo

rithm. It is exactly the same, except that the rule for closing a node is modified: A


vector c ∈C at level l is declared closed (only) if l/d ≥ α and at least two paths of


weight l exist from the root to a leaf of Tl [∗][(][c][).] [If] [the] [algorithm] [halts,] [it] [produces]

a strong lower bound certificate for ones-ratio α.


We searched by computer for certificates and strong certificates, for different


values of α. The certificate and strong certificate for level α = 1/3 presented in


Table 1 and Table 2 were found in this way. The size of certificates grows rapidly


with increasing α. Table 3 presents data giving the maximal value of α for which a


certificate exists in which all trees have a critical path containing at most l ones, for


1 ≤ l < 29, as well as a (not necessarily maximal) value of α for which a certificate


exists for l = 29.


Theorem 4.1. A lower bound certificate C exists for ones-ratio α = [14] 29 [≈] [0][.][4827][.]


Proof. The certificate was found by computer search, of size indicated in Table 3.


The computer search required examining trees to depth 60, with some paths having


29 ones, although the path with the largest ones ratio occured in a tree of depth


58, having 28 ones. It is an interesting feature of this certificate that the “worst”


tree is not one of maximal depth in the search.


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 15


ones-ratio α size |C| max-weight l max-depth k
1/4 = 0.250 6 1 4
2/7 ≈ 0.286 8 2 7
3/10 = 0.300 10 3 10
1/3 ≈ 0.333 12 4 12
5/14 ≈ 0.357 34 5 14
5/14 ≈ 0.357 34 6 14
7/19 ≈ 0.368 68 7 19
8/21 ≈ 0.381 120 8 21
9/23 ≈ 0.391 268 9 23
2/5 = 0.400 276 10 25
11/27 ≈ 0.408 704 11 27
12/29 ≈ 0.414 1522 12 29
13/31 ≈ 0.419 2404 13 31
14/33 ≈ 0.424 4758 14 33
3/7 ≈ 0.429 4782 15 35
16/37 ≈ 0.432 10646 16 37
15/34 ≈ 0.441 42336 17 38
4/9 ≈ 0.444 48718 18 40
19/42 ≈ 0.452 282326 19 42
5/11 ≈ 0.455 285098 20 44
21/46 ≈ 0.457 519802 21 46
11/24 ≈ 0.458 829044 22 48
23/50 = 0.460 1413986 23 50
7/15 ≈ 0.467 4303530 24 51
8/17 ≈ 0.471 8035246 25 53
26/55 ≈ 0.473 16669294 26 55
9/19 ≈ 0.474 16671812 27 57
28/59 ≈ 0.475 26948336 28 59
≥ 14/29 ≈ 0.483 350688758 29 60
Table 3. Size and depth of certificates


Proof of Theorem 1.1. Since a = 1 is in a cycle, we cannot apply Theorem 3.1(i)

directly. Instead we consider n = 41 and note that ρ(n) > 10055 [and][ γ][(][n][)][ >][ 20.] [Now]

we apply Theorem 3.1(i) to n = 41 using α = 29 [14] [and the certificate of Theorem 4.1.]


Then the elements n → 41 produced in Theorem 3.1(i) have n → 41 → 1 hence


ρ(n) ≥ min[ρ(n; 41), ρ(41)] ≥ [14]

29 [,]


as required.


The corresponding results for strong certificates are given in Table 4, giving


the maximal value of α for which a strong certificate exists having trees with all


critical paths having at most l ones. This table is slightly less extensive because


16 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


ones-ratio α size |C| max-weight l max-depth k
1/6 ≈ 0.167 6 1 6
1/4 = 0.250 14 2 8
3/10 = 0.300 26 3 10
4/13 ≈ 0.308 34 4 13
1/3 ≈ 0.333 36 5 15
6/17 ≈ 0.353 98 6 17
7/19 ≈ 0.368 204 7 19
8/21 ≈ 0.381 390 8 21
9/23 ≈ 0.391 848 9 23
2/5 = 0.400 914 10 25
11/27 ≈ 0.407 2242 11 27
12/29 ≈ 0.414 4720 12 29
13/31 ≈ 0.419 8020 13 31
14/33 ≈ 0.424 16044 14 33
3/7 ≈ 0.429 16182 15 35
16/37 ≈ 0.432 34264 16 37
17/39 ≈ 0.436 64960 17 39
18/41 ≈ 0.439 91170 18 41
4/9 ≈ 0.444 158182 19 42
5/11 ≈ 0.455 838262 20 44
21/46 ≈ 0.457 1475962 21 46
11/24 ≈ 0.458 2374052 22 48
23/50 = 0.460 4114846 23 50
6/13 ≈ 0.462 4114922 24 52
23/49 ≈ 0.469 25328092 25 53
26/55 ≈ 0.473 47636512 26 55
9/19 ≈ 0.474 47658126 27 57
28/59 ≈ 0.475 72183824 28 59
Table 4. Size and depth of strong certificates


larger searches were required. The breakpoint values of α are not the same as for


certificates. In many cases they do not involve a larger depth for the largest tree,


but sometimes do.


Let πα(x) count the number of n with 1 < n ≤ x which have finite total stopping


time and ones-ratio ρ(n) ≥ α.


Theorem 4.2. A strong certificate C exists for ones-ratio α = 59 [28] [≈] [0][.][4745][.] [Fur-]


thermore there is a positive constant c such that


πα(x) > cx [1][/][59] .


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 17


Proof. The proof is similar to that for Theorem 4.1. The bound for the exponent


x [1][/][59] comes from (13).


We remark on the size of the certificates versus the computation needed to find


them. Although the certificates are large, they can be verified without computing


the entire tree T[l [∗] ] [(][c][);] [one] [simply] [backtracks along the] [given test] [path(s).] [However]


to find a minimal depth certificate, it appears necessary to calculate much of the


tree T[l [∗] ] [(][c][).] [Thus] [a] [much] [larger] [computation] [seems] [needed] [to] [find] [the] [certificate]


then to check it afterwards. Note that Lagarias and Weiss [9, Theorem 3.1] showed



that the expected number of leaves in a “pruned” 3x + 1 tree of depth d is



43 d.

- 


We now briefly describe the search method to find the maximal value of α for a


given level l, the largest number of ones allowed in a critical path in a certificate.


We initialize the search with α taken to be the maximal value at level l − 1, and


with the given certificate. Given a current test value of α, a rational number, we


proceed with the algorithm above, looking for a certificate at level l. If one exists,


we determine the critical path in the certificate having the largest ones-ratio, which


gave a value α [′], which is our current champion. Then we take as a new test value

α = α [′] + 100001 [and] [search] [it] [to] [level] [l] [for] [a] [certificate.] [If] [we] [get] [a] [new] [certificate]


by level l, we continue. Otherwise, if some tree remains unclosed at level l, we


halt the computation, and the current value of α [′] is maximal at level l. This


search procedure works because the maximal value α must be a rational number


with denominator no larger than the maximal depth k ≤ α [l] [,] [which] [in] [our] [search] [is]


always less than 100. All such values fall inside the Farey sequence of order 100,


and the members of this Farey sequence differ by more than 100001 [.]


The straightforward method of computation to determine the critical path for


a given 3x + 1 tree is to compute the entire tree. If the maximal level l to be


searched is known in advance (as it is in the incremental search algorithm above)


then we can get a speedup by pruning all branches of the tree at the point where


they cannot contribute any critical path, i.e. even if extended to the full allowed


depth k = ⌊ α [l] [⌋] [with] [all] [edge] [labels] [1] [they] [never] [have] [ones-ratio] [exceeding] [α.]


18 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


To conclude the computational results, we give statistics on the structure of


the certificates found, as described by the number of open vectors remaining at a


given level l [′] ≤ l of the certificate search; this value counts the number of prefixes


in the certificate having length at least l [′] . We present data on these values for


different values of α. This data is plotted on a logarithmic scale in Figure 3. When


10 [8]



10 [7]


10 [6]


10 [5]


10 [4]


10 [3]


10 [2]


10 [1]


10 [0]



2 4 6 8 10 12 14 16 18 20 22 24 26 28


level l









Figure 3. Number of open vectors in C by depth, for various


values of α


extrapolated, this data makes some indication of what depth of tree one is likely


to have to search to get a certificate for larger values of α than we obtained. The


rate of increase of α must slow down as l increases, so we view this extrapolation as


indicating a lower bound on the depth to which one will have to search. We note,


however, that the data in Figure 3 exhibits some irregular jumps the value of α,


including a strange non-increase in the value of α from level l = 5 to l = 6.


5. Discussion


(1) How large a lower bound can the method of this paper produce?


The stochastic models for 3x + 1 trees (branching random walk models) studied


in Lagarias and Weiss [9] predict that with probability one a random tree grown


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 19


to a large depth k →∞ will contain a path P having γ(P) - γBP - ǫ, for any


fixed ǫ - 0. However the method of proof given above requires the lower bound


γ0 to be achieved for all trees at some given depth [3], and not just for “almost


all” trees of that depth. In terms of the stochastic models of [9] and [3], we are


sampling an exponential number of trees (namely independently drawing 3 [k] trees


at depth k) out of the double-exponential number of possible trees in the branching


random walk model at this depth, and demanding that they all have γ(P) ≥ γ0.


In our deterministic situation, if this event ever occurs at some level k, it yields


a rigorous proof of the lower bound. In the analogous stochastic model, we should


expect this cutoff event to occur at some finite level k with probability one whenever


the set of “exceptional trees” with γ < γ0 has an exponentially small probability,


less than 3 [−][k], for all sufficiently large k. In [9] a large deviations analysis based


on exactly this idea produced the constant γBP . We conclude that the stochastic


model supports the heuristic that this proof method should be expected to work for


any γ0 < γBP, provided that we can search trees to a sufficient depth, depending


on γ0.


To gain more confidence in this heuristic, it would be interesting to make the


stochastic model analysis of [9] more precise, and to obtain a prediction for each γ0,


of what depth k one should expect to have to go to before an independently gen

erated sample of 3 [k] trees of that depth k for the branching random walk, contains


no maximal path with γ(P) < γ0 with probability at least 2 [1] [.]

(2) Can a lower bound on the ones-ratio of 2 [1] [be] [attained?]


It remains surprising (to us) that a search to depth 60 of all trees was insufficient


to produce a rigorous proof of the bound


2
γ0 ≥
log 4/3 [≈] [6][.][95212][,]


a bound which is believed to apply to the vast majority of initial values n. The


statistical evidence provided by the cutoff values for increasing values of the ones


ratio from 0.41 through 0.48, when extrapolated, seem to indicate that a search to


3 We actually require only that each such tree contain some subtree containing the root vertex,


of possibly smaller depth, having a path which achieves the given bound γ ≥ γ0


20 DAVID APPLEGATE AND JEFFREY C. LAGARIAS


max-weight l of at least 38, which corresponds to trees of depth 76, will be needed.


We experimented on growing a few trees starting from the certificate with ones

ratio 0.48 to see how deep they had to become before a path with ones ratio of 0.50


or greater appeared; these seemed to require depth around 68. If this represents


the “knee” of the curve for 0.50 in Figure 3, then perhaps the depth necessary for


a certificate might be smaller, say 72. In any case this would require a very large


computation.


With regard to extending the computations further, we note that the certificate


search algorithm of §4 is well suited to parallel and distributed computation, since


each open vector can be analyzed separately. Thus it should be possible to search


to considerably greater depth using a network of machines. We leave a rigorous

proof of the lower bound [1] 2 [as] [a] [challenge] [to] [future] [researchers.]


References


[1] D. Applegate and J. C. Lagarias, Density bounds for the 3x+1 problem I. Tree-search method,


Math. Comp. 64 (1995), 411–426.


[2], Density bounds for the 3x + 1 problem II. Krasikov inequalities, Math. Comp. 64


(1995), 427–438.


[3], On the distribution of 3x + 1 trees, Experimental Math. 4 (1995), 101–117.


[4] K. B. Athreiya and P. E. Ney, Branching processes, Springer-Verlag, New York, 1972.


[5] P. Billingsley, Probability and measure, John Wiley & Sons, New York, 1979.


[6] K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model,


preprint, 1993.


[7] R. E. Crandall, On the “3x + 1” problem, Math. Comp. 32 (1978), 1281–1292.


[8] J. C. Lagarias, The 3x + 1 problem and its generalizations, Amer. Math. Monthly 92 (1985),


3–21.


[9] J. C. Lagarias and A. Weiss, The 3x +1 problem: Two stochastic models, Ann. Applied Prob.


2 (1992), 229–261.


[10] H. M¨uller, Das ‘3n + 1’ Problem, Mitteilungen der Math. Ges. Hamburg 12 (1991), 231–251.


[11] T. Oliveira e Silva, Maximum excursion and stopping time record-holders for the 3x + 1


problem: computational results, Math. Comp. 68, No. 1 (1999), 371–384.


[12] D. W. Rawsthorne, Imitation of an iteration, Math. Mag. 58 (1985), 172–176.


[13] V. Vyssotsky, personal communication, 1997.


[14] S. Wagon, The Collatz problem, Math. Intelligencer 7 (1985), 72–76.


LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES 21


[15] G. J. Wirsching, The dynamical system on the natural numbers generated by the 3n + 1


function, Lecture Notes in Math. No. 1681, Springer-Verlag: Berlin 1998.


AT&T Laboratories, Florham Park, NJ 07932-0971


E-mail address, D. Applegate: david@research.att.com


E-mail address, J. C. Lagarias: jcl@research.att.com


