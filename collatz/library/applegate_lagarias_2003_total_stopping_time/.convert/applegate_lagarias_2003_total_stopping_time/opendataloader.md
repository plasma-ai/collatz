arXiv:math/0103054v1 [math.NT] 8 Mar 2001

LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X + 1 ITERATES

DAVID APPLEGATE AND JEFFREY C. LAGARIAS

Abstract. The total stopping time σ∞(n) of a positive integer n is the minimal number of iterates of the 3x + 1 function needed to reach the value 1, and is +∞ if no iterate of n reaches 1. It is shown that are inﬁnitely many positive integers n having a ﬁnite total stopping time σ∞(n), such that σ∞(n) &gt; 6.14316 log n. The proof involves a search of 3x+1 trees to depth 60, A heuristic argument suggests that for any constant γ &lt; γBP ≈ 41.677647, a search of all 3x + 1 trees to suﬃcient depth could produce a proof that there are inﬁnitely many n such that σ∞(n) &gt; γ log n. It would require a very large computation to search 3x + 1 trees to a suﬃcient depth to produce a proof that the expected behavior of a “random” 3x + 1 iterate, which is γ = log24/3 ≈ 6.95212, occurs inﬁnitely often.

AMS Subject Classiﬁcation (2000): Primary 11B83, Secondary 11Y16, 58F13

1. Introduction

The 3x+1 problem concerns the behavior under iteration of the 3x+1 function T : Z  → Z given by

 

n

- 2 if n ≡ 0 (mod 2) 3n+1

- 2 if n ≡ 1 (mod 2)


T(n) =

(1)



The notorious 3x+1 Conjecture asserts that for each n ≥ 1, some iterate T(k)(n) = 1. It has been veriﬁed for all n &lt; 2.702 × 1016 by Oliveira e Silva [11], whose subsequent computations have extended this bound to 1.000 × 1017. The dynamical

Date: March 7, 2001.

1

behavior of the 3x + 1 function has been extensively studied. It is a deterministic process which nevertheless appears to exhibit a kind of pseudorandom behavior. Surveys on the 3x + 1 problem can be found in Lagarias [8], M¨uller [10] and Wirsching [15].

To study the behavior of iterates of the 3x + 1 function on the positive integers quantitatively, we make the following deﬁnitions. For each n we call the minimal

- k such that T(k)(n) = 1 the total stopping time of n and denote it σ∞(n), letting σ∞(n) = ∞ if it is otherwise undeﬁned. A rescaled version of the total stopping time, which we call the stopping time ratio γ(n), deﬁned by


σ∞(n) log n

γ(n) :=

(2) .

A trajectory converges if it has a ﬁnite total stopping time, and we consider it to consist of n and all its iterates up to the ﬁrst iterate k with T(k)(n) = 1. Its parity sequence v(n) is the zero-one vector of length σ∞(n) giving the residue (mod 2) of n and its iterates up to T(k−1)(n). The ones-ratio ρ(v) of a zero-one vector v is the ratio of the number of ones in the vector to its length. By extension the ones ratio ρ(n) of a convergent trajectory is deﬁned to be the fraction of odd integers appearing in its parity sequence, i.e. the ones-ratio ρ(v(n)). For example, the trajectory of n = 3 is (3,5,8,4,2,1), with total stopping time σ∞(3) = 5, parity sequence v(3) = (1,1,0,0,0) and ones-ratio ρ(3) = 52 = 0.4. In this case γ(3) = log 35 ≈ 4.5512.

This paper is concerned with rigorous results concerning the behavior of the stopping time ratio γ(n). It is well known that γ(n) ≥ log 21 for all n, and that equality holds exactly for n = 2k for k ≥ 1. In this paper our object is to get lower bounds for the stopping time ratio, of the form γ(n) ≥ γ, for some constant γ &gt; log1 2, that hold for inﬁnitely many n. We note that study of the size of the stopping time ratio is essentially the same as studying the size of the ones-ratio, as given by the following bounds. For any convergent trajectory one has

1 log 2 − ρ(n)log 3

(3) ,

γ(n) ≥

while if ρ(n) ≤ .61 then, for any positive ǫ,

1 log 2 − ρ(n)log 3

+ ǫ,

γ(n) ≤

holds provided n is suﬃciently large, with n &gt; n0(ǫ). (It is believed that the condition ρ(n) ≤ .61 should hold for all suﬃciently large integers, see below, while to get a uniform bound in terms of ǫ as above, one needs only assume ρ(n) ≤ c0 &lt;

- log 2

- log 3 ≈ .63092.) Our actual analysis will be based on study of the ones-ratio. As background, we review the current conjectures about the size of the stop-


ping time ratio. These conjectures were suggested by theoretical results proved for stochastic models; these models make predictions about the total stopping time function which successfully match experimental evidence for iterates of the 3x + 1 function. Simple models for average-case behavior of the stopping time function appear in Crandall [7], Lagarias [8], Rawsthorne [12], Lagarias and Weiss [9] and Borovkov and Pfeifer [6]. These models predict that the average value of γ(n) should be

2 log 4/3

≈ 6.95212,

which corresponds to a ones-ratio of 21, and that nearly all values of γ(n) should be within O((√log1 n)1+ǫ) of this value. This is well supported by experimental evidence.

Lagarias and Weiss [9] also developed stochastic models to describe the maximal values attained by the total stopping time. These models are are analyzed using the theory of large deviations. They predict that the limit superior of γ(n) as n → ∞ should be a certain constant γBP ≈ 41.677647, which corresponds to a ones-ratio of about 0.609091. (This constant is the solution to a certain functional equation given in [9].) The occurrence of values close to the extremal one are extremely rare events whose probability can be estimated in the stochastic models, see [9, Section 6]). For example, the largest value to be expected for n &lt; 1017 is about 32, and Oliveira e Silva’s record number is n = 1,008,932,249,296,231 with σ∞(n) = 1142 and γ(n) ≈ 33.0558. Backwards search methods have uncovered some larger integers

which have larger values of γ(n). V. Vyssotsky [13] found that γ(n) ≈ 35.2789 for

n = 37,664,971,860,959,140,595,765,286,740,059,

which has σ∞(n) = 2565. He also found the current record value for γ(n) of about 36.40, coming from a number around 10110.

We now turn to the problem considered here, that of obtaining bounds α such that there are provably inﬁnitely many positive n having γ(n) ≥ γ. The current best value of α is that associated to the family of numbers n = 2k − 1. It is well known that after k iterations one reaches T(k)(n) = 3k − 1. Since this number cannot get to 1 any faster than a power of 2 (which in fact occurs for k = 2), one obtains the rigorous lower bound

log 2 + log 3 (log 2)2

γ(2k − 1) ≥

(4) ≈ 3.729.

This corresponds to a ones ratio about 0.387. It is expected that the numbers 3k−1 for most k have iterates behaving like a “random” integer, in which case the lower bound (4) could be signiﬁcantly improved for inﬁnitely many k. However, as far as is currently known, it could be the case that for each ǫ &gt; 0 the bound

1 log 2

σ∞(3k − 1) &lt; (

+ ǫ)log(3k − 1),

holds for all suﬃciently large k; if so then (4) could not be improved upon, asymptotically as k → ∞..

The object of this paper is to improve this lower bound, as follows.

Theorem 1.1. There exist inﬁnitely many n ≥ 1 having a convergent trajectory with a ones-ratio of at least 1429 ≈ 0.4827. Thus there is an inﬁnite set of positive integers n such that γ(n) is ﬁnite and

29 29 log2 − 14 log3

γ(n) ≥

- (5) ≈ 6.14316.


This result is proved by a study of all 3x + 1 trees to depth 60, by extensive computation, involving paths with up to 29 ones. In the rest of the paper we describe 3x + 1 trees, the form of proof certiﬁcates for lower bounds of the kind in Theorem 1.1 and the computations.

2. 3X + 1 Trees

The 3x + 1 iteration when run backwards from any ﬁxed integer a produces a tree of preimages of a.

A 3x+ 1 tree Tk(a) is a rooted, labelled tree of depth k, representing the inverse iterates T−j(a) for 0 ≤ j ≤ k. The inverse map T−1(n) is multivalued:

 

{2n} if n ≡ 0 or 1 (mod 3),

T(−1)(n) =

{2n, 2n3−1} if n ≡ 2 (mod 3).



The root node a is at depth 0, and a node labelled n at depth d of the tree is connected by an edge to a node labelled T(n) at depth d − 1 of the tree1. Thus the depth of a node is the number of edges in a path from it to the root node. As described in [8], the nodes labelled n ≡ 0 (mod 3) give rise only to a linear chain of nodes labelled n′ ≡ 0 (mod 3) at higher levels. It is convenient to remove all such nodes and study a “pruned” tree T ∗

k (n) consisting of nodes n  ≡ 0 (mod 3). That is, we study the inverse map on the set of positive integers n  ≡ 0 (mod 3) given by

 

{2n} if n ≡ 1,4,5 or 7 (mod 9),

T∗(−1)(n) =

{2n, 2n3−1} if n ≡ 2 or 8 (mod 9). Figure 1 presents some examples of Tk(a) and T ∗



k (a). (Nodes n ≡ 5 (mod 9) are circled to indicate that they have some preimage T−1(n) ≡ 0 (mod 3), and nodes n ≡ 0 (mod 3) are indicated with a square.)

We assign to each edge of a 3x + 1 tree between depth d and d − 1 an edge label

- 0 or 1, which is the value n (mod 2) of the endpoint node at depth d. Traversing


a path from a leaf node labelled n in T ∗

k (a) at depth d to the root node a, the successive edge labels encode the initial part of the parity vector v(n) of n, and the zero-one weight vector w(n;a) is the reversal of the vector v(n) to the root and gives the sequence of edge labels from the root node to the node n. The weight w of such a path is the sum of the edge labels on the path, and we sometimes say that the node n has weight w(n). Note that w(dn) is the ones-ratio of this vector along

1We adopt a convention of “unrolling” any cycles under T, so that the same node label may appear at diﬀerent levels of the tree if a cycle is present, cf. Figure 1.

the path. The max-weight wmax(a) of a tree T ∗

k (a) is the largest weight among all paths from a leaf node to the root node. Thus w

max(a)

k is the maximal ones-ratio among any path in the tree T ∗

k (a) from a depth k node to the root. The structure of a pruned 3x + 1 tree T ∗

k (a) of depth k is its isomorphism class as a rooted, edge-labelled tree. That is, we say that two pruned 3x + 1 trees T ∗

k (a) and T ∗

k (b) have the same structure if they are isomorphic as rooted trees by an isomorphism that preserves edge labels. The structure of a “pruned”

k (a) is completely determined by knowledge of a (mod 3l+2), where

- 3x + 1 tree T ∗


- l = wmax(a). To demonstrate this, we grow the tree from the root, labelling each new node n (mod 3m), where m is determined recursively, as follows. The root node is assigned m = wmax(a)+2. For each node n (mod 3m) at level d, we assert
- m ≥ 2, and if n ≡ 1,4,5 or 7 (mod 9) there is a single edge labelled 0 to a node at level d + 1 labelled 2n (mod 3m). If n ≡ 2 or 8 (mod 9), there is one node at depth d + 1 as above plus a second edge labelled 1 to a node at depth d + 1 labelled (2n − 1)/3 (mod 3m−1). Since we started with m = wmax(a) + 2 at the root node, and since no path has more than wmax(a) edge labels of 1, the value of the exponents m stays at least 2 all the way to, and including, the leaves at level k.


We can improve on this bound, in one circumstance. We say that a tree T ∗

k (a) is critical at max-weight (or max-level) l if it has max-weight wmax(a) = l and if

4

5

16 1

2

8

4 ✟✟

1

✟✟

✟✟

✟

2

1

64

32

16

8

4

20 6

10

3

❦

5

64

32

16

8

4

20

10

❦ 5

(i) T5(1) (ii) T5(4) (iii) T5∗(4)

Figure 1. 3x + 1 trees Tk(a) and “pruned” 3x + 1 tree T ∗

k (a)

all nodes at depth k − 1 have weights wmax(a) − 1 or less in their path to the root. The structure of a critical tree is completely determined by a (mod 3l+1) where l = wmax(a), rather than a (mod 3l+2). The proof is the same as before, noting that the exponent m ≥ 2 on every node up to and including depth k−1, but m = 1 may occur on some leaf nodes, on paths of weight exactly wmax(a).

For trees of depth k one has l ≤ k, and the case l = k is necessarily critical, so by the discussion above all pruned tree structures T ∗

k (a) are determined by a (mod 3k+1). Thus there are at most 2 · 3k distinct pruned tree structures T ∗

k (a) of depth k. The actual number R(k) of distinct tree structures is smaller but still grows exponentially in k.

We now suppose given as data a congruence class a (mod 3l+1), and from it we may grow a “pruned” 3x + 1 tree with root a to the (unique) depth k at which it becomes critical with max-weight l. We represent a (mod 3l+1) as a ternary (or 3-adic) vector c = c(a) = (c0,c1...,cl) of length l + 1, where

l

cj3j,

a = (clcl−1...c0)3 =

j=0

with cj ∈ {0,1,2}. We label this tree T ∗

[l](c). Using the procedure above, we can construct node labels for this tree consisting of such 3-adic vectors of variable length

- m at each node. Figure 2 illustrates this, depicting the “pruned” tree T5∗(4), which is critical with max-weight 2, and the same tree T[2](011) computed using root value


- 4 (mod 27).


We deﬁne the ones-ratio ρ(c) for a critical tree T ∗

[l](c) to be

l k

,

ρ(c) :=

where k is the depth of the tree, and l is its criticality level.

3. Lower Bound Certificates

We describe a ﬁnite set of information (“certiﬁcates”) that are suﬃcient to yield proof that there are inﬁnitely many n ≥ 1 having a ﬁnite total stopping time whose

depth

1

128

40

13 5

202

11

0

1

64

20

4

101

02

0

32

10

3

012

01

0

12

16

5

2

121

0

1

8

1

022

0

4 011

0

(i) T6∗(4) (ii) T[3]∗ (011)

Figure 2. “Pruned” 3x + 1 tree T ∗

[k](c) with c = 110, for a = (011)3.

ones-ratio satisﬁes the lower bound

- (6) ρ(n) ≥ α .


- Deﬁnition 3.1. A preﬁx code C for ternary sequences is a ﬁnite set of codewords c = (c0,c1,... ,cl) ∈ {0,1,2}l+1 of varying lengths l = l(c) having the properties:

- (i) If c,c′ ∈ C with c = c′, then c is not a preﬁx of c′ or vice-versa.
- (ii) Any inﬁnite sequence s = (s1,s2,s3,...) ∈ {0,1,2}N


0

has an initial segment (s1,s2,... ,sl+1) that is a codeword in C.

- Deﬁnition 3.2. A (lower bound) certiﬁcate for ones-ratio α consists of:


- (i) A ﬁnite list C of residue classes a (mod 3l+1) for various lengths, l = l(a), which are exhaustive, in the sense that their associated vectors c(a), together with the additional vector c0 = 0, form a (ternary) preﬁx code.
- (ii) With each a ∈ C with a (mod 3l+1) is given a critical path vector w(a) ∈ {0,1}k, where k satisﬁes


l/k ≥ α ,

such that w(a) has weight at most l, and if it has weight exactly l, then a one occurs in its last coordinate, and w(a) = w(n;a) for some leaf node of this

a (mod 3l+1) l k critical path 01 1 2 01 11 1 2 01

021 2 6 000101 121 2 6 000101

0221 3 9 000001101 1221 3 9 000001101

02221 4 12 000100000111 12221 4 11 00010001011 22221 4 11 00010001011

02 1 1 1 12 1 3 001 22 1 1 1

Table 1. Certiﬁcate for ρ = 13.

3x + 1 tree, i.e. w(a) is a labelled path in the (3x + 1) tree of a (mod 3l+1), from the root node to some node at depth k.

The certiﬁcate vector certiﬁes that the associated critical tree T ∗

[l](c(a)) with maxlevel l has depth2 k′ with k′ ≤ k and has ones-ratio l/k′ ≥ α.

As an example, we present in Table 1 a certiﬁcate for level α = 1/3. In this table the numbers a (mod 3l+1) are represented in their ternary expansion, so form a suﬃx code, rather than a preﬁx code. (The vectors c(a) reverse the order of the digits.) This certiﬁcate has max-weight 4 and max-depth 12, and consists of 12 diﬀerent trees.

- Deﬁnition 3.3. A strong lower bound certiﬁcate for ones-ratio α consists of a ﬁnite list C as above satisfying:


- (i’) Same as (i) above.
- (ii’) With each a (mod 3l+1) ∈ C are given two critical path vectors wj(a) ∈


{0,1}k

, with weights lj ≤ l, respectively, such that neither is a preﬁx of the other, and where kj and lj satisfy

j

lj/kj ≥ α ,

2A single path is a 3x + 1 tree sometimes can be grown to a depth greater than k, from knowledge of a (mod 3l+1), as long as it has weight at most l, and if exactly weight l then it has a one in its last coordinate.

and if wj has weight exactly l then it has a 1 in its last coordinate, and each wj(a) can be found as a labeled path of length kj from the root in the 3x+ 1 tree of a (mod 3l+1).

As an example, there exists a strong lower bound certiﬁcate for α = 13 which has max-weight 4 and max-depth 12, the same as the lower bound certiﬁcate above, but which consists of 42 trees. It appears in Table 2 below.

- Theorem 3.1. (i) The existence of a lower bound certiﬁcate for ratio α implies: Given any a ≥ 1 with a  ≡ 0 (mod 3), not in a cycle, there exist inﬁnitely many n having


- (7) T(k)(n) = a ,

for some k ≥ 1, and such that the ones-ratio ρ(n;a) := ρ(w(n;a)) of the path from

- n to a has


- (8) ρ(n;a) = l/k ≥ α ,

(ii) The existence of a strong lower bound certiﬁcate for ones-ratio α implies: Given any a ≥ 1 with a  ≡ 0 (mod 3) the number of n ≤ x with T(k)(n) = a for some

- k ≥ 1 and with


- (9) ρ(n;a) = l/k ≥ α ,


is at least c(a)xδ for certain c(a) &gt; 0 and δ = δ(a) &gt; 0.

Proof. (i) Since a is not in a cycle, all the nodes in the (inﬁnite) “pruned” 3x + 1 tree T ∗(n) with root node a have distinct values.

We can ﬁnd an inﬁnite path s = (s1,s2,s3,...) ∈ {0,1}N

from the root node a in T ∗(a) which contains inﬁnitely many nodes satisfying (8). View a as a 3-adic integer, encoded as

0

c(a) = (c0,c1,c2,c3,...) ∈ {0,1,2}N

;

0

in which c0 = 0 and cj = 0 for all suﬃciently large j. Then c(a) has a preﬁx in the certiﬁcate C, of length l + 1, say. By property (ii) of the certiﬁcate, there exists a

a (mod 3l+1) l k1 critical path 1 k2 critical path 2 001 2 4 0101 6 010001 101 2 4 0101 5 00011 201 2 5 00011 6 010001

0011 3 7 0100101 8 01000011 1011 3 7 0100101 9 010010001 2011 3 8 01000011 9 010010001

111 2 3 010 3 011 211 2 3 011 5 01001

0021 3 8 00010101 9 000100011 1021 3 6 000101 9 000100011

02021 4 10 0001010101 12 000101010001 12021 4 10 0001010101 11 00010100011 22021 4 11 00010100011 12 000101010001

0121 3 8 00000111 9 000101001 1121 3 7 0001011 8 00000111 2121 3 7 0001011 9 000101001

00221 4 11 00000100111 12 000001101001 10221 4 10 0000011011 12 000001101001 20221 4 10 0000011011 11 00000100111 01221 4 11 00000110101 12 000001100011 11221 4 11 00000110101 12 000100010101 21221 4 9 000001101 12 000100010101

002221 5 14 00010000011101 15 000100000110011 102221 5 12 000100000111 15 000100010100101 202221 5 14 00010000011101 15 000100010100101

12221 4 11 00010001011 12 000100000111 22221 4 11 00010001011 12 000001001101

02 1 1 1 3 001

012 2 5 00101 6 000011 0112 3 7 0010101 8 00100011 1112 3 7 0010101 9 001010001 2112 3 8 00100011 9 001010001

212 2 3 001 6 000011 022 2 4 1001 6 100001 122 2 2 11 4 1001 222 2 2 11 6 100001

Table 2. Strong certiﬁcate for ρ = 31

path in the associated tree T ∗

[l1](c(a)) from leaf node n to a with T(k

1)(n1) = a

and

l1 k1

ρ(n;a) =

(10) ≥ α ,

where k1 is the depth of T ∗

[l](c(a)). Now n1 ∈ Z≥0 is not in a cycle and n1  ≡ 0 ( mod 3), so we can repeat the same construction; ﬁnding a preﬁx of c(n1) of length [l2](c(n1)) of depth k2 having a path from leaf node n2 to n1

- l2 + 1, say, with tree T ∗


with

2)(n2) = n1 and

T(k

l2 k2

≥ α.

ρ(n2,n1) =

Thus

1+k2)(n2) = a and

T(k

l1 k1

l2 k2

(11) ≥ α .

,

ρ(n2,a) ≥ min

Continuing inductively, we ﬁnd an inﬁnite chain a ← n1 ← n2 ← n3 ← ... for which (7) and (8) hold.

(ii) We use a similar argument. Suppose ﬁrst that a is not in a cycle. Then at the ﬁrst round we ﬁnd two diﬀerent paths in T ∗

[l1](c(a)) with n1 → a, n′1 → a satisfying (8). At the j-th stage we produce 2j distinct elements nj → a satisfying

(8). Furthermore, if the largest depth tree T ∗

[l](c) for c ∈ C is d then, all the elements nj are at depth at most jd from the root node a, hence each such element satisifes nj ≤ 2jda. Let πaα(x) count the number of elements ≤ x which satisfy (7) and (8). It follows that for 2jda ≤ x &lt; 2(j+i)da we have

x a

- 1

- 2


1/d

(12) = c(a)x1/d

πaα(x) ≥ 2j &gt;

with c(a) = 21a−1/d. Now suppose that a is in a cycle, i.e. is periodic. Then in the ﬁrst tree T ∗

[l](c(a)) at least one of the two preimages n1 and n′1 of a that satisﬁes (9) cannot be in the periodic cycle containing a. Let it be n1, and we may then apply the argument above to the tree with root n1 for which

πnα

(x) ≥

1

- 1

- 2


(n1)−1/dx1/d .

But any such element n → n1 → a by adjoining the path from n1 to a, and the inequality (11) gives

ρ(n,a) ≥ min[ρ(n,n1),ρ(n1,a)] ≥ α .

Thus

1 4

- 1

- 2


(13) a−1/dx1/d ,

(n1)−1/dx1/d ≥

πaα(x) ≥ πnα

(x) ≥

1

since n1 ≤ 2da.

- Theorem 3.1 reduces the problem of ﬁnding lower bounds for ρ(n) for inﬁnitely


many n to that of ﬁnding suitable certiﬁcates, resp. strong certiﬁcates. Such certiﬁcates can be searched for by computer, as we describe next. We note that for any ﬁxed α &gt; 21 the stochastic models studied in Lagarias and Weiss [9] predict that the number of n ≤ x that have ρ(n) ≥ α is bounded above by xγ(α)+o(1) for a certain exponent γ(α) &lt; 1. (The value γ(α) is eﬀectively computable as the ﬁxed point of a certain functional equation.) It follows that strong lower bound certiﬁcates for such α, if they could be found, would produce a lower bound qualitatively of the correct form as what would be expected from the stochastic model predications, but (presumably) with a much smaller exponent than γ(α).

4. Computational Results

We may search for lower bound certiﬁcates resp. strong lower bound certiﬁcates by a “greedy” algorithm, as follows.

Certiﬁcate Search Algorithm.

- (0) Input Data: α with 0 &lt; α &lt; 1.
- (1) Initialization: C = {cij : i ∈ {1,2},j ∈ {0,1,2}} with cij = (i,j) ∈ {0,1,2}2. Set level l = 1. Declare all vectors cij ∈ C open.
- (2) Tree Test Step: Select an open vector c ∈ C, and let l + 1 be the length of


c. Compute T ∗

l (c) and determine its depth d = d(l,c). If l/d ≥ α declare the vector c closed. Otherwise split c into three vectors of length l + 2, (c,0), (c,1) and (c,2), at level l + 1. Update C by deleting c and adding the three new vectors. Declare the three new vectors open.

- (3) Termination Test: If all c ∈ C are closed, halt. Otherwise, repeat the tree test step.


In order to keep the set of open preﬁxes C as small as possible during this algorithm, it is convenient to choose at each test step to examine an open preﬁx vector that is one of those currently of greatest level.

This algorithm is not guaranteed to halt, but if it does, it produces a lower bound certiﬁcate for ratio α. The correctness of the algorithm is based on the observation that C is a preﬁx code at all times: the “splitting” step replacing c by (c,0), (c,1) and (c,2) preserves the preﬁx code property. It is also easy to see that the algorithm will ﬁnd a certiﬁcate C if any certiﬁcate exists for ones-ratio α, and it will be one of minimal depth.

The algorithm above is easily modiﬁed to give a Strong Certiﬁcate Search Algorithm. It is exactly the same, except that the rule for closing a node is modiﬁed: A vector c ∈ C at level l is declared closed (only) if l/d ≥ α and at least two paths of weight l exist from the root to a leaf of T ∗

l (c). If the algorithm halts, it produces a strong lower bound certiﬁcate for ones-ratio α.

We searched by computer for certiﬁcates and strong certiﬁcates, for diﬀerent values of α. The certiﬁcate and strong certiﬁcate for level α = 1/3 presented in Table 1 and Table 2 were found in this way. The size of certiﬁcates grows rapidly with increasing α. Table 3 presents data giving the maximal value of α for which a certiﬁcate exists in which all trees have a critical path containing at most l ones, for

- 1 ≤ l &lt; 29, as well as a (not necessarily maximal) value of α for which a certiﬁcate exists for l = 29.


- Theorem 4.1. A lower bound certiﬁcate C exists for ones-ratio α = 1429 ≈ 0.4827.


Proof. The certiﬁcate was found by computer search, of size indicated in Table 3. The computer search required examining trees to depth 60, with some paths having 29 ones, although the path with the largest ones ratio occured in a tree of depth 58, having 28 ones. It is an interesting feature of this certiﬁcate that the “worst” tree is not one of maximal depth in the search.

ones-ratio α size |C| max-weight l max-depth k

- 1/4 = 0.250 6 1 4

- 2/7 ≈ 0.286 8 2 7

- 3/10 = 0.300 10 3 10


- 1/3 ≈ 0.333 12 4 12

- 5/14 ≈ 0.357 34 5 14

- 5/14 ≈ 0.357 34 6 14


- 7/19 ≈ 0.368 68 7 19

- 8/21 ≈ 0.381 120 8 21

- 9/23 ≈ 0.391 268 9 23


- 2/5 = 0.400 276 10 25

- 11/27 ≈ 0.408 704 11 27

- 12/29 ≈ 0.414 1522 12 29

- 13/31 ≈ 0.419 2404 13 31

- 14/33 ≈ 0.424 4758 14 33

3/7 ≈ 0.429 4782 15 35 16/37 ≈ 0.432 10646 16 37

- 15/34 ≈ 0.441 42336 17 38


- 4/9 ≈ 0.444 48718 18 40

19/42 ≈ 0.452 282326 19 42

- 5/11 ≈ 0.455 285098 20 44


21/46 ≈ 0.457 519802 21 46 11/24 ≈ 0.458 829044 22 48 23/50 = 0.460 1413986 23 50

- 7/15 ≈ 0.467 4303530 24 51

- 8/17 ≈ 0.471 8035246 25 53

26/55 ≈ 0.473 16669294 26 55

- 9/19 ≈ 0.474 16671812 27 57


28/59 ≈ 0.475 26948336 28 59

≥ 14/29 ≈ 0.483 350688758 29 60 Table 3. Size and depth of certiﬁcates

Proof of Theorem 1.1. Since a = 1 is in a cycle, we cannot apply Theorem 3.1(i) directly. Instead we consider n = 41 and note that ρ(n) &gt; 10055 and γ(n) &gt; 20. Now we apply Theorem 3.1(i) to n = 41 using α = 2914 and the certiﬁcate of Theorem 4.1. Then the elements n → 41 produced in Theorem 3.1(i) have n → 41 → 1 hence

14 29

,

ρ(n) ≥ min[ρ(n;41),ρ(41)] ≥

- as required. The corresponding results for strong certiﬁcates are given in Table 4, giving


the maximal value of α for which a strong certiﬁcate exists having trees with all critical paths having at most l ones. This table is slightly less extensive because

ones-ratio α size |C| max-weight l max-depth k 1/6 ≈ 0.167 6 1 6 1/4 = 0.250 14 2 8

- 3/10 = 0.300 26 3 10

- 4/13 ≈ 0.308 34 4 13


- 1/3 ≈ 0.333 36 5 15

- 6/17 ≈ 0.353 98 6 17

- 7/19 ≈ 0.368 204 7 19

- 8/21 ≈ 0.381 390 8 21

- 9/23 ≈ 0.391 848 9 23


- 2/5 = 0.400 914 10 25

- 11/27 ≈ 0.407 2242 11 27

- 12/29 ≈ 0.414 4720 12 29

- 13/31 ≈ 0.419 8020 13 31

- 14/33 ≈ 0.424 16044 14 33


- 3/7 ≈ 0.429 16182 15 35

- 16/37 ≈ 0.432 34264 16 37

- 17/39 ≈ 0.436 64960 17 39

- 18/41 ≈ 0.439 91170 18 41


- 4/9 ≈ 0.444 158182 19 42

- 5/11 ≈ 0.455 838262 20 44

21/46 ≈ 0.457 1475962 21 46 11/24 ≈ 0.458 2374052 22 48 23/50 = 0.460 4114846 23 50

- 6/13 ≈ 0.462 4114922 24 52


23/49 ≈ 0.469 25328092 25 53 26/55 ≈ 0.473 47636512 26 55

9/19 ≈ 0.474 47658126 27 57

28/59 ≈ 0.475 72183824 28 59 Table 4. Size and depth of strong certiﬁcates

larger searches were required. The breakpoint values of α are not the same as for certiﬁcates. In many cases they do not involve a larger depth for the largest tree, but sometimes do.

Let πα(x) count the number of n with 1 &lt; n ≤ x which have ﬁnite total stopping time and ones-ratio ρ(n) ≥ α.

- Theorem 4.2. A strong certiﬁcate C exists for ones-ratio α = 5928 ≈ 0.4745. Furthermore there is a positive constant c such that


πα(x) &gt; cx1/59.

Proof. The proof is similar to that for Theorem 4.1. The bound for the exponent x1/59 comes from (13).

We remark on the size of the certiﬁcates versus the computation needed to ﬁnd

- them. Although the certiﬁcates are large, they can be veriﬁed without computing

the entire tree T ∗

[l](c); one simply backtracks along the given test path(s). However to ﬁnd a minimal depth certiﬁcate, it appears necessary to calculate much of the tree T ∗

[l](c). Thus a much larger computation seems needed to ﬁnd the certiﬁcate

- then to check it afterwards. Note that Lagarias and Weiss [9, Theorem 3.1] showed that the expected number of leaves in a “pruned” 3x + 1 tree of depth d is 43 d.


We now brieﬂy describe the search method to ﬁnd the maximal value of α for a given level l, the largest number of ones allowed in a critical path in a certiﬁcate. We initialize the search with α taken to be the maximal value at level l − 1, and with the given certiﬁcate. Given a current test value of α, a rational number, we proceed with the algorithm above, looking for a certiﬁcate at level l. If one exists, we determine the critical path in the certiﬁcate having the largest ones-ratio, which gave a value α′, which is our current champion. Then we take as a new test value α = α′ + 100001 and search it to level l for a certiﬁcate. If we get a new certiﬁcate by level l, we continue. Otherwise, if some tree remains unclosed at level l, we halt the computation, and the current value of α′ is maximal at level l. This search procedure works because the maximal value α must be a rational number with denominator no larger than the maximal depth k ≤ αl , which in our search is always less than 100. All such values fall inside the Farey sequence of order 100, and the members of this Farey sequence diﬀer by more than 100001 .

The straightforward method of computation to determine the critical path for a given 3x + 1 tree is to compute the entire tree. If the maximal level l to be searched is known in advance (as it is in the incremental search algorithm above) then we can get a speedup by pruning all branches of the tree at the point where they cannot contribute any critical path, i.e. even if extended to the full allowed depth k = ⌊αl ⌋ with all edge labels 1 they never have ones-ratio exceeding α.

To conclude the computational results, we give statistics on the structure of the certiﬁcates found, as described by the number of open vectors remaining at a given level l′ ≤ l of the certiﬁcate search; this value counts the number of preﬁxes in the certiﬁcate having length at least l′. We present data on these values for diﬀerent values of α. This data is plotted on a logarithmic scale in Figure 3. When

number C of open preﬁxes

108 107 106 105 104 103 102 101 100

en .50

.48

.47

.46

.45

.44

.43

.42

.41 α = .40

2 4 6 8 10 12 14 16 18 20 22 24 26 28

level l

Figure 3. Number of open vectors in C by depth, for various values of α

extrapolated, this data makes some indication of what depth of tree one is likely

- to have to search to get a certiﬁcate for larger values of α than we obtained. The rate of increase of α must slow down as l increases, so we view this extrapolation as indicating a lower bound on the depth to which one will have to search. We note, however, that the data in Figure 3 exhibits some irregular jumps the value of α, including a strange non-increase in the value of α from level l = 5 to l = 6.


5. Discussion

(1) How large a lower bound can the method of this paper produce? The stochastic models for 3x + 1 trees (branching random walk models) studied

in Lagarias and Weiss [9] predict that with probability one a random tree grown

to a large depth k → ∞ will contain a path P having γ(P) &gt; γBP − ǫ, for any ﬁxed ǫ &gt; 0. However the method of proof given above requires the lower bound γ0 to be achieved for all trees at some given depth 3, and not just for “almost all” trees of that depth. In terms of the stochastic models of [9] and [3], we are sampling an exponential number of trees (namely independently drawing 3k trees

- at depth k) out of the double-exponential number of possible trees in the branching random walk model at this depth, and demanding that they all have γ(P) ≥ γ0. In our deterministic situation, if this event ever occurs at some level k , it yields a rigorous proof of the lower bound. In the analogous stochastic model, we should expect this cutoﬀ event to occur at some ﬁnite level k with probability one whenever the set of “exceptional trees” with γ &lt; γ0 has an exponentially small probability, less than 3−k, for all suﬃciently large k. In [9] a large deviations analysis based on exactly this idea produced the constant γBP. We conclude that the stochastic model supports the heuristic that this proof method should be expected to work for any γ0 &lt; γBP, provided that we can search trees to a suﬃcient depth, depending on γ0.


To gain more conﬁdence in this heuristic, it would be interesting to make the stochastic model analysis of [9] more precise, and to obtain a prediction for each γ0, of what depth k one should expect to have to go to before an independently generated sample of 3k trees of that depth k for the branching random walk, contains

- no maximal path with γ(P) &lt; γ0 with probability at least 21.


(2) Can a lower bound on the ones-ratio of 21 be attained? It remains surprising (to us) that a search to depth 60 of all trees was insuﬃcient

to produce a rigorous proof of the bound

2 log 4/3

γ0 ≥

≈ 6.95212,

a bound which is believed to apply to the vast majority of initial values n. The statistical evidence provided by the cutoﬀ values for increasing values of the ones ratio from 0.41 through 0.48, when extrapolated, seem to indicate that a search to

3 We actually require only that each such tree contain some subtree containing the root vertex, of possibly smaller depth, having a path which achieves the given bound γ ≥ γ0

max-weight l of at least 38, which corresponds to trees of depth 76, will be needed. We experimented on growing a few trees starting from the certiﬁcate with onesratio 0.48 to see how deep they had to become before a path with ones ratio of 0.50 or greater appeared; these seemed to require depth around 68. If this represents the “knee” of the curve for 0.50 in Figure 3, then perhaps the depth necessary for a certiﬁcate might be smaller, say 72. In any case this would require a very large computation.

With regard to extending the computations further, we note that the certiﬁcate search algorithm of §4 is well suited to parallel and distributed computation, since each open vector can be analyzed separately. Thus it should be possible to search to considerably greater depth using a network of machines. We leave a rigorous proof of the lower bound 12 as a challenge to future researchers.

References

- [1] D. Applegate and J. C. Lagarias, Density bounds for the 3x+1 problem I. Tree-search method, Math. Comp. 64 (1995), 411–426.
- [2] , Density bounds for the 3x + 1 problem II. Krasikov inequalities, Math. Comp. 64

(1995), 427–438.

- [3] , On the distribution of 3x + 1 trees, Experimental Math. 4 (1995), 101–117.

- [4] K. B. Athreiya and P. E. Ney, Branching processes, Springer-Verlag, New York, 1972.
- [5] P. Billingsley, Probability and measure, John Wiley &amp; Sons, New York, 1979.
- [6] K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model, preprint, 1993.
- [7] R. E. Crandall, On the “3x + 1” problem, Math. Comp. 32 (1978), 1281–1292.
- [8] J. C. Lagarias, The 3x+1 problem and its generalizations, Amer. Math. Monthly 92 (1985), 3–21.
- [9] J. C. Lagarias and A. Weiss, The 3x+1 problem: Two stochastic models, Ann. Applied Prob. 2 (1992), 229–261.
- [10] H. Mu¨ller, Das ‘3n +1’ Problem, Mitteilungen der Math. Ges. Hamburg 12 (1991), 231–251.
- [11] T. Oliveira e Silva, Maximum excursion and stopping time record-holders for the 3x + 1 problem: computational results, Math. Comp. 68, No. 1 (1999), 371–384.
- [12] D. W. Rawsthorne, Imitation of an iteration, Math. Mag. 58 (1985), 172–176.
- [13] V. Vyssotsky, personal communication, 1997.
- [14] S. Wagon, The Collatz problem, Math. Intelligencer 7 (1985), 72–76.


- [15] G. J. Wirsching, The dynamical system on the natural numbers generated by the 3n + 1 function, Lecture Notes in Math. No. 1681, Springer-Verlag: Berlin 1998.


AT&amp;T Laboratories, Florham Park, NJ 07932-0971 E-mail address, D. Applegate: david@research.att.com E-mail address, J. C. Lagarias: jcl@research.att.com

