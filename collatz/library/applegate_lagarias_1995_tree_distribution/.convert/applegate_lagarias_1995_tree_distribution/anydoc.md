# The Distribution of 3x+ 1 Trees

## David Applegate and Jeffrey C. Lagarias

### CONTENTS

Backwards iteration of the 3x + 1 function starting from a fixed

**1. Introduction** integer a produces a tree of preimages of a. Let Tk (a) denote
**2.** 3x+ 1 **Trees** this tree grown to depth k, and let Tk (a) denote the pruned
**3. Branching Process Models for** 3x+ 1 **Trees** tree resulting from the removal of all nodes n 0 mod 3.
**4. Tail Probabilities for Leaf Count Distributions** We previously computed the maximal and minimal number of
leaves in Tk (a) for all a 6 0 mod 3 and all k 30. Here

**5. Application to** 3x+ 1 **Branching Process Models**
#we compare these data with predictions made using branching

**6. Average Leaf Counts and Conjecture C**
process models designed to imitate the growth of 3x + 1 trees, **Acknowledgement** developed in [Lagarias and Weiss 1992]. We derive rigorous **References** results for the branching process models. The range of variation exhibited by the 3x + 1 trees appears significantly narrower than that of the branching process models. We also study the variation in expected leaf-counts associated to the congruence class of a mod 3j. This variation, when properly normalized, converges almost everywhere as j! 1 to a limit function on the invertible 3-adic integers.

**1. INTRODUCTION** The well-known 3 x +1 problem concerns the behav- ior under iteration of the 3 x + 1 function T : Z 7! Z given by
( <u>1</u> n if n 0 mod 2, 2 T (n) = <u>1</u> (3n + 1) if n 1 mod 2. 2

The 3x + 1 Conjecture asserts that, for each n 1,

(k)
some iterate T (n) equals 1; it has now been ver- ied for all n < 5:6 1013 [Leavens and Vermeulen 1992]. For each n we call the minimal k such that

(k)
T (n) = 1 the total stopping time of n and de- note it 1 (n), letting 1 (n) = 1 if it is otherwise undened. The 3x + 1 function is a deterministic process that apparently exhibits pseudorandom behavior. It has been extensively studied; see the surveys [La- garias 1985; Muller 1991]. One approach to quan- tify its apparent pseudorandomness is to consider

c A K Peters, Ltd. 1058-6458/96 $0.50 p er page

**194** Experimental Mathematics, Vol. 4 (1995), No. 3

probabilistic models for its behavior on a \random" input, and then to compare model predictions with empirical data. Any systematic discrepancies or similarities uncovered may prove helpful in even- tually establishing rigorous results. We now review several probabilistic models for the 3 x +1 iteration. Consider taking input values n drawn from the uniform distribution U2k on [1; 2k], and examine the induced probability distribution on T

(j)
(n), for 1 j [k], for a xed positive.
One can rigorously prove that, when 0 < 1, the successive iterates [k] T (n) T (n) log; :::; log n n behave exactly like the trajectory of a random walk that takes i.i.d. (independent, identically distrib- <u>3 1</u> uted) steps of size log 2 or log 2 with equal prob- ability [Lagarias 1985, x 2]. This suggests that the evolution of 3x + 1 function iterates can be mod- elled by a multiplicative random walk, in which from an initial point X0 one multiplies by suc- cessive i.i.d. random variables Xi taking the val- ues 3 2 and 2 1 with probability 1 2 each, to obtain Yj := X0 X1 :::Xj. Such a model was rst considered in [Crandall 1978], and in more detail in [Rawsthorne 1985; Wagon 1985]. The analogue in this model of the stopping time 1 (X0) is the statistic 1 (X0;!) that for a random walk! starting from X0 gives the smallest value of J such that YJ < 1. For this model the expected value is

E [ 1 (X0;!)] = ( 2 <u>1</u> log <u>4</u> 3 ) 1 log X0 :

Recently Borovkov and Pfeifer [1993] gave a re- ned analysis showing that 1 (X0;!) obeys a cen- tral limit theorem, that is, the scaled variables

(X0;!) c1 log X0 1 ^ 1 (X0;!) := 1=2; (1.1) c2 (log X0)

in which c1 = ( 1 2 log 3 4 ) 1 and c2 = c1 3=2 ( 2 1 log 3), have distribution converging to the unit normal distribution N (0; 1) as X0! 1. Although this model with n0 drawn from U2k is rigorously proved

to approximate the distribution of T

(k) (n0) only
for 1, empirically it is found that the ap- proximation seems good all the way up to = <u>1 4</u> 1 : ( 2 log 3

) = 6:95212. Furthermore the agreement
with the central limit approximation (1.1) is also reasonably good. Thus this random walk model appears to accurately describe \average" trajecto- ries of 3x + 1 iterates. Lagarias and Weiss [1992] have introduced two types of probabilistic models intended to simulate \extreme" trajectories of 3x + 1 iterates, that is, those attaining the largest value of the quantity

(n)=log n for all n 2 [1; 2
k]. The rst of these 1 models is (the additive counterpart of ) a repeated k multiplicative random walk, which takes 2 en- tirely independent multiplicative random walks as above, with the n-th such walk! starting from n X = n. An analogous model statistic to con- 0 k sider is the maximum value of (n;!)=log n over 1 n 1 n 2k. For this model, the authors showed that with probability one the values tend to a k limit as k! 1; in symbols, RW

lim sup 1 (n;!n) = n!1 RW log n

with probability one, where = : 41:677647 is the RW solution of a certain transcendental equation. This model has the deciency that it assumes indepen- dence of trajectories for dierent starting values n and n. This is not true of 3x + 1 trajectories: 0 1 they must coalesce, since (empirically) all trajec- tories reach 1. The second type of stochastic model of [Lagarias and Weiss 1992] is a branching process model that mimics backwards iteration of the 3x + 1 function, and that explicitly includes dependencies among trajectories. Backwards iteration of the 3x + 1 map is multiple-valued; given an initial value a, it pro- duces a tree T (a) of preimages of a. The branching process models construct \random" trees whose structures imitate the structure of a 3x + 1 tree grown from a \random" starting point a. Lagarias and Weiss presented an innite family B[3j], for j = 0; 1; 2;:::, of increasingly rened branching

Applegate and Lagarias: The Distribution of 3x+ 1 Trees **195**

process models, and proved that for these mod-nodes and study a \pruned" tree Tk (a) consisting els an analogue of the asymptotically largest value of nodes n 6 0 mod 3. Figure 1 presents some of 1 (n)=log n as n! 1 is almost surely a con-examples of Tk (a) and Tk (a). stant BP, which coincides with the RW of the pre-We say that two pruned 3x + 1 trees Tk (a) and ceding paragraph. Finally they observed that the Tk (b) have the same structure if they are isomor- existing empirical data for extremal trajectories of phic as rooted trees by an isomorphism that pre- the 3x + 1 function, computed up to 5:6 1013 in serves node labels modulo 2. Since the node label [Leavens and Vermeulen 1992], is consistent with n mod 2 is determined by whether the lower-level the predictions made by these two types of mod-node T (n) that it comes from is 2 <u>1</u> n or 2 <u>1</u> (3n + 1), els. the congruence classes n mod 3 and T (n) mod 9 This paper studies extremal properties of ensem-suce to determine n mod 2. From this, it easily bles of 3 x +1 trees of depth k. A 3 x +1 tree Tk (a) is follows that the structure of Tk (a) is completely de- a rooted, labeled tree of depth k, representing the termined by a mod 3k +1. Consequently there are inverse iterates T j

(a) for 0 j k. The inverse at most 2 3k distinct pruned tree structures Tk (a).
map T 1

(n) is multivalued: The actual number R (k) of distinct tree structures ( is smaller but still grows exponentially.
1 f2ng if n 0 or 1 mod 3, We study the extreme (maximum and minimum) T (n) = <u>1</u> + f2n; 3 (2n 1)g if n 2 mod 3. leaf counts N (k) and N (k) for the ensemble of all such trees of depth k. In Section 2 we present The root node a is at depth 0, and a node labeled empirical data for all k 30, which appeared in n at level l of the tree is connected by an edge [Applegate and Lagarias 1995a]. These data sug- to a node labeled T (n) at level l 1 of the tree. gest two conjectures concerning the asymptotic be- (We adopt a convention of \unrolling" any cycles havior of the extreme leaf counts as k! 1, which under T, so that the same node label may appear we call Conjecture C and the (stronger) Conjec- at dierent levels of the tree if a cycle is present, as ture C#. in Figure 1.) The formula above for T 1

(n) reveals We next ask: How well do repeated trials of the
that the nodes labeled n 0 mod 3 give rise only branching process models of [Lagarias and Weiss to a linear chain of nodes labeled n0 0 mod 3 at 1992] reproduce these empirical 3x + 1 data? We higher levels. It is convenient to remove all such note that only the models B[3j] for j 2 can be

16 ss 5 4 ss 1 64 s 20 s s 6 64 s 20 s

8 s s 2 32 s 10 s s 3 32 s 10 s

4 s s 1 16 s i s 5 16 s s i 5

2 s 8 s 8 s

1 s 4 s 4 s

(i) T5 (1) (ii) T5 (4) (iii) T5 (4)
**FIGURE 1.** 3x + 1 trees Tk (a) and \pruned" 3x + 1 tree Tk (a). Nodes n 5 mod 9 are circled to indicate that

they have a preimage T 1

(n) mod 3, and nodes n mod are indicated with a square.

reasonable models. The models B[1] and B[3] were already shown in [Lagarias and Weiss 1992, x 6] to fail to assign the correct distribution of residue classes mod 3 to the node labels. Besides this, and more importantly, B[1] and B[3] do not possess the following \strict branching" property of pruned 3x +1 trees: every pruned 3 x +1 tree branches after at most four steps from any node. B[1] and B[3] can produce trees having arbitrarily long chains of nodes with no branching. As far as one can tell, all the branching process models B[3j] for j 2 provide reasonable imita- tions of the 3x + 1 trees. Therefore in Section 3 we study the simplest of these models, which is B[9]. We present data for k 30 on the expected value of extreme leaf counts for a \repeated branching process" model that takes R (k) independent tri- als using the branching process B[9]. (Recall that R (k) is the number of distinct tree structures of depth k.) These expected values for k 30 appear consistent with Conjecture C, but exhibit larger variability than that empirically observed for the 3x + 1 data up to k 30. In Sections 4 and 5 we present theoretical re- sults about branching process models. First, in Section 4 we prove a result establishing for a large class of branching processes that there is a double- exponential dropo of tail probabilities for values of log N (k), where N (k) is the number of leaves at depth k of the process. Such results are \folk- lore", and we are indebted to Robin Pemantle for suggesting the method used to prove Theorem 4.1. Then, in Section 5 we prove that the analogue of Conjecture C is true for a repeated branching pro- cess model using B[9]. We nally prove that the # analogue of Conjecture C is false for this repeated branching process model. Thus we have uncovered a dierence between the 3x + 1 empirical data and the branching process model: the extreme leaf count statistics for the actual 3 x +1 problem appear to have a signicantly narrower range than that given by the branching process models. This seems to be the rst evidence found indicating that the 3x + 1 function iterates

do not behave as randomly as possible subject to \obvious" constraints. Section 6 returns to the study of extremal leaf counts. We study the average number of leaves in pruned trees Tk (a), under the restriction a l mod 3j, with l 6 0 mod 3. This amounts to specifying the branching structure of the rst j levels of the tree Tk (a). We prove that this ex- pected value is asymptotic to W [l mod 3j]( 3 <u>4</u> )k as k! 1, where W [l mod 3j] is an explicitly com- putable value (Theorem 6.1). The variation in W [l mod 3j] appears to account for nearly all of the variation in leaf sizes, and we conjecture that

<u>4</u> k + lim sup 3 N (k) = sup W [l mod 3j]; k!1 l;j <u>4</u> k lim inf 3 N (k) = inf W [l mod 3j]: k!1 l;j

We show (Theorem 6.3) that W [l mod 3j] inter- polates to a function W (l) dened almost every- 1 where on the invertible 3-adic integers

Z = fl 2 Z 3 : l 1 or 2 mod 3g: 3

We conjecture that W1 (l) is well-dened on all of Z 3 and is continuous and nonzero. Numerical evidence concerning W [l mod 3j] seems to support Conjecture C#. We remark that G. Wirsching [1994; 1995] has recently introduced other functions on Z 3 associ- ated to backwards iteration of the 3x + 1 mapping. We do not know if there is any relation between these functions and the function W1.

**2.** 3x+ 1 **TREES** In studying 3x + 1 trees we follow [Applegate and Lagarias 1995a]. Assign to each a 6 0 mod 3 the pruned tree Tk (a) of depth k whose root node is labeled a and whose other vertices at depth j for 1 j k correspond to labels in the set fn : n 6 0 mod 3 and T
(j)
(n) = ag. Each node labeled n at
level j is connected to that labeled T (n) at level j 1: see Figure 2. The branching structure of the

1 Trees **197**

s s 74224 23

s s 112 37

s 56

s 28

s h 14

s 7

(i) T5 (7) attains N (5) = 2
**FIGURE 2.** Pruned 3x + 1 trees. The nodes that have labels n 5 mod 9 are circled; such nodes have a

preimage n0 = 3 <u>1</u> (2n 1) 0 mod 3 in the corresponding

pruned tree Tk (a) is completely determined by the +1 value a mod 3k. Let Nk (a) denote the number of leaves at depth k of Tk (a), and set k +1 N (k) := min fNk (a) : a mod 3; a 6 0 mod 3 g;

N +

(k) := max fNk (a) : a mod 3
k +1; a 6 0 mod 3 g:

Theorem 3.1 of [Lagarias and Weiss 1992] showed that the expected size of Nk (a) averaged over all a mod 3k +1 with a 6 0 mod 3 is

<u>4</u> k E [Nk (a)] = 3 : (2.1)

In [Applegate and Lagarias 1995a] we proposed the following conjecture:

**Conjecture C.** Both N +

(k) and N (k) behave as
( 3 <u>4</u> )k (1+o(1)) as k! 1.

To test such a conjecture it is natural to examine the normalized densities + <u>4</u> k + D (k) := 3 N (k); <u>4</u> k D (k) := 3 N (k);

which must necessarily satisfy 0 < D (k) 1 D +

(k) by (2.1). Table 1 gives empirical data for
k 30 using the data from [Applegate and La- garias 1995a, x 2]. These data support Conjec- ture C, and also appear to support the following stronger conjecture.

Applegate and Lagarias: The Distribution of 3x+

s h s ss s s h s s 7 @ @ 35 @s s h s s h s s 11 @ @ 53 @s s s s 17 @ @ 80 @s s 26

40 s s 13

20 s

(ii) T5 (20) attains N +

(5) = 8
unpruned tree.

k R (k) N (k) N +

(k) <u>4</u> k D (k) 3
1 4 1 2 1:33 0:750 2 8 1 3 1:78 0:562 3 14 1 4 2:37 0:422 4 24 2 6 3:16 0:633 5 42 2 8 4:21 0:475 6 76 3 10 5:62 0:534 7 138 4 14 7:49 0:534 8 254 5 18 9:99 0:501 9 470 6 24 13:32 0:451 10 876 9 32 17:76 0:507 11 1638 11 42 23:68 0:465 12 3070 16 55 31:57 0:507 13 5766 20 74 42:09 0:475 14 10850 27 100 56:12 0:481 15 20436 36 134 74:83 0:481 16 38550 48 178 99:77 0:481 17 72806 64 237 133:03 0:481 18 137670 87 311 177:38 0:490 19 260612 114 413 236:50 0:482 20 493824 154 548 315:34 0:488 21 936690 206 736 420:45 0:490 22 1778360 274 988 560:60 0:489 23 3379372 363 1314 747:47 0:486 24 6427190 484 1744 996:62 0:486 25 12232928 649 2309 1328:83 0:488 26 23300652 868 3084 1771:77 0:490 27 44414366 1159 4130 2362:36 0:491 28 84713872 1549 5500 3149:81 0:492 29 161686324 2052 7336 4199:75 0:489 30 308780220 2747 9788 5599:67 0:491

**TABLE 1.** Normalized extreme values for

trees of depth k.

D +

(k)
1:500 1:688 1:688 1:898 1:898 1:780 1:869 1:802 1:802 1:802 1:774 1:742 1:758 1:782 1:791 1:784 1:782 1:753 1:746 1:738 1:751 1:762 1:758 1:750 1:738 1:741 1:748 1:746 1:747 1:748

3x + 1

### Conjecture C

# **.** There are positive constants C + and C such that

C D (k) < 1 < D +

(k) < C +
for al l suciently large k.

It even seems conceivable that D (k) and D +

(k)
have limiting values as k! 1. In Section 6 we give further evidence that seems to support Con- jecture C# and the existence of limiting densities as k! 1.

**3. BRANCHING PROCESS MODELS FOR** 3x+ 1 **TREES** We consider the question: To what extent do the branching process models B[3j] for j 2 presented in [Lagarias and Weiss 1992] accurately imitate the behavior of 3x + 1 trees? These models are multi- type Galton{Watson processes [Athreiya and Ney 1972; Harris 1963]. Recall that such a process de- scribes the evolution of a population of individuals of several types over generations, where each indi- vidual lives one generation. Each individual inde- pendently gives rise to progeny in the next genera- tion of several types according to a specied prob- ability distribution. The branching process tree describes the descendents of a single individual at generation 0, and level l of the tree includes all indi- viduals in generation l. Edges connect individuals to their progeny in the next generation. Such a process is completely described by the probability distribution of individuals of each type.
(prob. 2 1, s s s s A A 0 0 A A A s s A s 1 4 7 2

**FIGURE 3.** Transitions of the branching process B[9].

mod 9.

The multitype Galton{Watson branching pro- cess B[9] has individuals of six types, one for each congruence classes mod 9 that is nonzero mod 3. They evolve as pictured in Figure 3. Individuals labeled 1, 4, 5 and 7 evolve deterministically, hav- ing one child of specied type, while individuals of type 2 or 8 always have two children, one of speci- ed type, while the other's type can be one of three, with equal probability. Figure 3 also has edge la- bels reecting whether T 1

(n) is 2n or
<u>1</u> (2n 1), 3 that is, whether T 1

(n) is even or odd. The edge
labels are completely determined by the types of the individuals at the two ends of the edge, hence are determined by the Galton{Watson process. The model B[9] permits an unambiguous assign- ment of node labels to all nodes of a branching pro- cess tree, provided that a root node label is given. If n is a node label at level l and n0 is a node it is connected to at level l + 1, we assign n0 = 2n or <u>2</u> 3 n according to whether the edge connecting n to n0 is labeled even or odd. The Galton{Watson pro- cess with the node labels added and interpreted as locations of the individuals on the line R becomes a branching random walk; this is the term used for these models in [Lagarias and Weiss 1992]. The node labels are needed in that reference in order that the branching process can be viewed as imi- tating the growth of 3x + 1 iterates, but they play no role in this paper. Now let Xk be a random variable equal to the number of leaves at depth k of a sample tree drawn from the branching process B[9], starting from a

<u>1</u> 3 each) (prob. 3 <u>1</u> each) 4 or 7 71458 2, 5 or 8 s s s s A A A A 1 A A 100 A A A A ss A As 5 8

The parent (bottom) always yields a child by the map 3

<u>1</u> n 7! 2n (edge label 0), and it yields a child by the multivalued map n 7! (2n 1) (edge label 1) if n = 2 or 8

single individual of type drawn uniformly from the set f1; 2; 4; 5; 7; 8g. We are going to consider ex- <u>4</u> k treme value statistics for the quantity ( 3 ) Xk for a specied number of repeated independent draws of such trees at depth k. How many independent draws should one allow in such a \repeated branching process" model? A nave model is to take 2 3k draws, which corre- sponds to allowing all residue classes a mod 3k +1 with a 6 0 mod 3. An alternative is to take in- stead the smaller number R (k) of possible distinct 3x + 1 tree structures T (a) of depth k. The quan- tities R (k) still grow exponentially in k, and based on the data for k 30, Applegate and Lagarias [1993] estimated (empirically) that

1:87 < lim inf R (k)1=k < 1:92: k!1 How do the data in Table 1 compare with the predictions from the branching process model B[9]? To obtain as exact a numerical comparison with

Table 1 as possible, we computed, for k 30, the

quantities

E [N ~ (k)] := E [min fXk : take R (k) i.i.d. drawsg]; ~ + E [N (k)] := E [max fXk : take R (k) i.i.d. drawsg];

using the values of R (k) from Table 1, drawing the root node uniformly from f1; 2; 4; 5; 7; 8g. The results appear in Table 2. In this table, both D ~ +

(k) = ( 3 <u>4</u> )
k E [N ~ +

(k)] and
D ~ (k) = ( 3 <u>4</u> ) k E [N ~ (k)] exhibit some initial uc- tuations, and then D ~ (k) appears to steadily de- ~ + crease with k, while D (k) appears to steadily increase with k. This contrasts with the analo- gous quantities in Table 1, which appear to be roughly constant. If we computed these expected values E [N ~ (k)] and E [N ~ +

(k)] using 2 3k draws
instead of R (k) draws, the disagreement with Ta- ble 1 would be even greater. In Section 5 we prove theoretical results concern- ing the analogues of Conjectures C and C# for the branching process model B[9]. We prove that the analogue of Conjecture C holds for these statistics, using a result on tail probabilities for leaf count

k E [N ~ (k)] E [N ~ +

(k)] <u>4</u> k
D ~ (k) D ~ + (k) 3 1 1:00 2:00 1:33 0:750 1:500 2 1:00 2:77 1:78 0:562 1:557 3 1:00 3:96 2:37 0:422 1:669 4 2:00 5:46 3:16 0:633 1:728 5 2:00 7:55 4:21 0:475 1:792 6 3:00 9:99 5:62 0:534 1:778 7 3:07 14:31 7:49 0:409 1:911 8 4:00 19:20 9:99 0:401 1:923 9 5:00 26:45 13:32 0:375 1:986 10 7:00 35:97 17:76 0:394 2:026 11 8:32 48:63 23:68 0:352 2:054 12 10:81 65:53 31:57 0:342 2:076 13 12:92 89:17 42:09 0:307 2:118 14 17:12 119:58 56:12 0:305 2:131 15 22:49 162:12 74:83 0:300 2:166 16 30:16 218:52 99:77 0:302 2:190 17 38:42 294:11 133:03 0:289 2:211 18 49:91 395:94 177:38 0:281 2:232 19 64:49 533:21 236:50 0:273 2:255 20 85:41 715:96 315:34 0:271 2:270 21 112:45 963:62 420:45 0:268 2:292 22 148:38 1294:74 560:60 0:265 2:310 23 193:77 1739:01 747:47 0:259 2:327 24 254:38 2335:64 996:62 0:255 2:344 25 334:18 3135:96 1328:83 0:252 2:360 26 441:25 4207:62 1771:77 0:249 2:375 27 581:63 5647:11 2362:36 0:246 2:390 28 766:94 7575:10 3149:81 0:243 2:405 29 1009:74 10159:40 4199:75 0:240 2:419 30 1331:40 13623:43 5599:67 0:238 2:433

**TABLE 2.** Expected values of the branching pro-

cess. The quantites E [N ~ (k)] are dened in the opposite column, and calculated as explained in the sidebar on the next page. The last two columns ~ <u>4</u> k ~ are dened by D (k) = ( 3 ) E [N (k)].

distributions for a general class of branching pro- cesses, proved in Section 4. We prove that the analogue of Conjecture C# doesn't hold, and that D ~ (k)! 0 and D ~ + (k)! 1 as k! 1.

### 4. TAIL PROBABILITIES FOR LEAF COUNT DISTRIBUTIONS

We consider multitype Galton{Watson processes G having n types of individuals. In such a process an

individual of type i lives for exactly one time pe-branching if there is an upper bound L on the num- riod t and gives rise to a set of progeny of various ber of progeny that an individual (of any type) can types at time t + 1. We assume that G has a-have in one time period. It is strictly branching if nite mean matrix M = [M i;j]1 i;j n, where M i;j an individual always has at least two progeny in gives the expected number of progeny of type j each time period. produced by an individual of type i. We assume **Theorem 4.1.** Let G be a multitype Galton{Watson that G is positively regular, which means that some k process with n types that is positively regular, has power M has all entries strictly positive. Under nite mean matrix M with maximal real eigen- the positive regularity assumption the mean matrix value, and is supercritical (> 1). M has a maximal real eigenvalue of multiplicity one, which we call the growth rate of G. Let Ni (k)(i) If G is bounded ly branching, there exist for any denote the total number of individuals at time k of r > positive constants and, depending on a process starting from a single individual of type i r, such that at time 0. We say that G has nite second moments k k ProbfNi (k) > r g exp( (1 +)) if E [Ni (1)2] < 1 for 1 i n. We prove below a result showing that the upper for 1 i n and al l k 1. and lower tails of the logarithm of the leaf count (ii) If G is strictly branching and has nite second distributions Ni (k) of multitype Galton{Watson moments, there exist for any r < positive con- processes have double-exponential decay in k as stants and, depending on r, such that k! 1, provided that the processes satisfy some k k ProbfNi (k) < r g exp( (1 +)) mild extra conditions, which we now introduce. A multitype Galton{Watson process is bounded ly for 1 i n and al l k 1.

### REMARKS ON TABLE 2

Although a branching process of the type we are considering has a double-exponential number of possible trees at depth k, the E [N ~ (k)] entries in Table 2 were computed in single-exponential time as follows: Let Xk i, for i mod 9, be a random variable counting the number of leaves at depth k of a sample tree drawn from the branching process B[9], starting from a single individual of type i. Let P [Xk i = x] := ProbfXk i = xg. Then the distributions of Xk i and Xk were computed from the recursion

P [X0 i = 1] = 1; P [Xk i = x] = P [Xk 2i 1 = x] if i = 1; 4; 5; 7; X 1 P [Xk 1 1 = y] + P [Xk 4 1 = y] + P [Xk 7 1 = y] P [Xk 2 = x] = P [Xk 2i 1 = x y]; y =0 3

X 1 P [Xk 2 1 = y] + P [Xk 5 1 = y] + P [Xk 8 1 = y] P [Xk 8 = x] = P [Xk 2i 1 = x y]; y =0 3 X P [Xk = x] = 6 <u>1</u> P [Xk i = x]: i mo d 9 The cumulative distribution function fk (t) of the number of leaves was then computed. Finally the cumulative distributions of the minimum and maximum of R (k) draws were computed using 1 (1 fk (t))R

(k) and fk (t)R
(k),
respectively. The entire computation took about 15 minutes on a 150 MHz MIPS R4400 processor.

Before giving the proof, we note that the conclu- sion of either part of the theorem certainly re- quire some extra restriction on the Galton{Watson process G beyond being positively regular and su- percritical. Concerning (i), suppose a single-type Galton{Watson process G has the probability pm of m ospring satisfying pm = cm 4 for large m (so G has a nite second moment). Then

k k ProbfN1 (k) > r g ProbfN1 (1) > r g pr k

cr 4k;

for suciently large r, which violates the conclu- sion in (i). Concerning (ii), if G is not strictly branching, and p1 > 0, then

k ProbfN1 (k) < r g (p1)k;

which violates the conclusion in (ii).

*Proof.* (i) Suppose that r > is given. By hypothe- sis there is a nite bound L for the maximum num- ber of progeny that a single individual can have in one time period. The argument we give does not depend on the type of the individual at time 0, so we omit explicit reference to it. Let N

(i)
(k) denote the number of individuals of
type i at time k, and dene the type vector v (k) at period k by

v (k) := (N

(1)
(k);N
(2)
(k);:::;N
(n)
(k)):
(i;j) Also let N (k;k + 1) denote the number of indi- viduals of type j at period k + 1 that are progeny of an individual of type i at period k. k Suppose that N (k) > r. We claim that there is a constant k0 depending on r and a constant > 0 such that, for all k k0, there is some intermediate time l with 0 l k 1 and a pair (i;j) of types with M i;j 6= 0, such that

N

(i)
(l) (1 +)k (4.1)
and

N (i;j) (l;l + 1) (1 +)M i;j N

(i)
(l): (4.2)
We argue by contradiction, and suppose there were no such time l. Set e = (1; 1;:::; 1) and observe that all the type vectors satisfy coordinatewise the inequality

k v (l + 1) (1 +)v (l)M + (1 +) Le;

because the rst term on the right bounds the con- tribution to v (l + 1) of individuals of type j at time l + 1 that are progeny of those types i at time l for which (4.2) doesn't hold, while the second term on the right bounds the contribution from types i for which (4.1) doesn't hold. Iterating this inequality for 0 l k 1 starting with v (0) e, we have

v (k) L(1 +)k e (I + (1 +)M + (1 +) 2 M 2 + + (1 +) k M k )

(where I is the identity). By Perron{Frobenius theory the matrix M has spectral radius, and by the positive regularity hypothesis its set of eigen- values on the circle jz j = consists of a single simple eigenvalue at z =. Therefore there is a constant c0 with

eM k c0 k e:

Thus the preceding inequality for v (k) yields

v (k) c0 (k + 1) L(1 +)2k k e;

hence

N (k) = v (k)e T c0 n(k + 1) L(1 +) 2k k : p If we therefore choose so that 1 < 1 + < r=, k this bound contradicts N (k) > r provided that k k0, proving the claim. k To bound ProbfN (k) > r g it thus suces to bound the probability of the event (4.1) and (4.2) occurring over all triples (i;j;l). Now the random (i;j) (i) variable N (l; l + 1) is a sum of N (l) inde- pendent draws from an integer-valued probability distribution fpm g, where pm is the probability that an individual of type i on G has exactly m progeny of type j. By denition the distribution fpm g has expected value E [p] = M i;j, and we also know

that pm = 0 for all m L. Now we can ap- ply Cherno 's theorem (as quoted in [Lagarias and Weiss 1992, p. 234]) with N

(i)
(l) draws to obtain
the bound (i;j) (i) ProbfN (l; l + 1) (1 +)E [p]N (l)g exp( N

(i)
(l)); (4.3)
where = g ((1 +)E [p]) with

n X L o g (a) := sup a log pm em : 2R m=0

We check that > 0. Certainly g (a) 0, by taking = 0 above, and the strict convexity of

X L log pm em m=0

allows one to check that for a > E [p] the minimizer on the right side is not at = 0, hence > 0. Now combining (4.1), (4.2) and (4.3) we get k ProbfN (k) > r g n2 k exp( (1 +)k);

valid for k k0. Decreasing and towards 0 as necessary, we obtain the conclusion of part (i). (ii) Suppose that r < is given. The assumption that the process is strictly branching guarantees that Ni (t) 2t for all t 1 and 1 i n. Now view a tree of depth k as consisting of a rooted tree of depth t that has N (t) subtrees, each of depth l := k t, growing from each of its leaves. All of these subtrees grow independently, and each of k them can have at most r leaves, because the whole tree has r k leaves by hypothesis. Using the fact that Ni (t) 2t for all t 1, we obtain the bound

ProbfNi (k) < r k g

(Probfdepth-l subtree has < r k leavesg)Ni

(t)
k t ( max fProbfNj (l) < r gg)2 : (4.4) 1 j n

We choose t = k for a small and wish to bound the probability that a tree of depth l =

(1)k has no more than r
k leaves. Since M is positively regular and second moments exist, the

Kesten{Stigum theorem [Kesten and Stigum 1966, Theorem 1] applies to give positive constants ui such that

l E [Ni (l)] = (ui + o(1)) as l! 1: (4.5)

Furthermore, by the nite second moment assump- tion, there is a nite upper bound on the second moment of Ni (l)=l valid for all l 1 [Harris 1963, Theorem 9.2]. Hence by Chebyshev's inequality there is a constant < 1 such that

ProbfNi (l) < E [Ni (l)]g

for all l 1 and 1 i n. To apply this in (4.4), it k suces to arrange that E [Ni (l)] > r. Now (4.5) implies that there is a positive constant c such that for 1 i n,

E [Ni (l)] c l

for all l 1. Write r = c with 0 < c < 1 and choose l = ck log 2 (c);

the point being that with this choice we have

E [Nj (l)] c l r k

for 1 j n, the last inequality depending on the fact that 2. Thus, for 1 j n, we get k ProbfNj (l) < r g] ProbfNj (l) < E [Nj (l)]g

for all l 1. Setting = exp(), we get from (4.4) that

ProbfN (k) < r k g exp( 2 k l )

= exp( c c(1

i)k )
exp( (1 +)k)

with > 0 and > 0.

**5. APPLICATION TO** 3x+ 1 **BRANCHING PROCESS** **MODELS** We consider now a \repeated branching process" model in which the model B[9] is grown to depth k, making S (k) independent trials. The statistics that we are interested in are the minimum and

maximum of the number of leaves over these S (k) trials. We are interested in the case that S (k) grows exponentially in k, so we consider S (k) = b k c, where > 1 is a xed constant. The relevant random variables are k N ~ (k) = min fXk : take b c i.i.d. draws from B[9] g;

N ~ + (k) = max fXk : take b k c i.i.d. draws from B[9]g:

The scaled random variables ( <u>4</u> 3 )k (N ~ (k)) 1 and ( 3 <u>4</u> ) k N ~ + (k) are analogous to ( D (k)) 1 and D + (k) in Table 1. We rst prove that an analogue of Conjecture C holds for this \repeated branching process" model using B[9].

**Theorem 5.1.** For any xed > 1, with probability one, the branching process B[9] has

lim (N ~ (k))1=k = lim (N ~ +

(k))1=k = 3 <u>4</u>
: k!1 k!1 *Proof.* The process has mean matrix

Type @ @ 4 7 2 51 8 Type @ 1 0 0 0 1 0 0

4 0 0 0 0 0 1

M := 7 0 0 0 0 1 0(5.1) 1 4 1 2 3 3 3 0 0 0

5 1 0 0 0 0 0 1 1 1 8 0 0 1 3 3 3

4 with left-eigenvector v = (1; 1; 1; 1; 1; 1), and M has positive entries so B[9] is positively regular: compare [Lagarias and Weiss 1992, Theorem 3.2]. It is certainly bounded ly branching, so part (i) of Theorem 4.1 applies to give, for r > <u>4</u> 3,

~ + k k ProbfN (k) r g exp( (1 +)k): P1 k Since k =1 exp( (1 +)k) converges, we con- clude that, with probability one,

~ + <u>4</u> lim sup (N (k))1=k = (5.2) k!1

The key point of the proof concerns the strict branching property. Although B[9] is not strictly branching, repeated application of it for four time periods is. This is easy to check using the branch- ing data in Figure 3. The repeated branching pro- cess G = B[9] ( 4) has mean matrix M 4, which has growth rate 4, and it has nite second moments since it is boundedly branching. Now part (ii) of Theorem 4.1 applies to G, to show that

~ k k k ProbfN (4k) < r g exp( (1 +))

for any r < ( <u>4</u>

)4. As in the argument above, we
3 conclude that, with probability one,

~ <u>4</u> 4 lim inf (N (4k))1=k 3 : k!1 i Since N (k) N (k + i) 2 N (k) for 0 i 3, we conclude that, with probability one,

lim inf (N ~ (k)) 1=k = <u>4</u> : k!1 3

Combining this with (5.2) and using the fact that N ~ (k) N ~ + (k) in any sampling of trees, we con- ~ + 1=k ~ 1=k clude that lim ( N (k)) and lim ( N (k)) both k!1 k!1 exist and equal <u>4</u> with probability one. 3 **Remark.** This proof applies to all the branching pro- cess models B[3 j] with j 2, because all the pro- cesses B[3j](

4) have the strict branching property
for j 2. It does not apply to the branching pro- cesses B[1] and B[3], because they have no iterate possessing the strict branching property. In fact the lower bound (5.2) is false for B[1] and B[3] <u>4</u> whenever >. 3 We now show that the analogue of Conjecture C # is false for the \repeated branching process" model using B[9].

**Theorem 5.2.** For any xed > 1, the branching process B[9] has

k lim <u>4</u> N ~ (k) = 0; k!1 3 lim <u>4</u> k N ~ + (k) = +1: 3 k!1

*Proof.* Let Wk m, for m mod 9, enumerate the num- ber of leaves of type m of a random tree of depth k drawn from B[9], with root node drawn uniformly from f1; 2; 4; 5; 7; 8g. Set

W k := (Wk 1 ;Wk 2 ;Wk 4 ;Wk 5 ;Wk 7 ;Wk 8 );

so that Xk = Wk 1 + Wk 2 + Wk 4 + Wk 5 + Wk 7 + Wk 8. Let w k denote the probability distribution of the <u>4</u> k random vector ( 3 ) W k. Now E [X1 log X1] < 1, hence the Kesten{Stigum theorem applies to show that the distributions w k converge weakly to a lim- iting distribution w 1, which is of the form

w 1 = w v;

where v is a constant vector and w is a one-dimen- sional positive random variable that is absolutely continuous, except for a possible jump at the ori- gin. (The jump at the origin represents the proba- bility of extinction.) Furthermore v is the (unique) left eigenvector corresponding to the maximal real eigenvalue of the mean matrix M of the Galton{ Watson process; in our case M is given in (5.1), and v = e = (1; 1;:::; 1). The conditional distribution

wi := fw j initial type ig

has expectation

E [w j initial type i] = ui;

where u is a right eigenvector of M, and the jump qi at the origin depends on the type i. The qi are just probabilities of extinction, so in the case of B[9] there are no jumps (all qi = 0), and each conditional distribution wi is strictly positive on + R, by [Athreiya and Ney 1972, x V.6, Theorem 2(iv)]. (A detailed proof of the positivity of w for the single-type Galton{Watson process appears in [Athreiya and Ney 1972, x II.5, Theorem 2]. See also [Kesten and Stigum 1966, Lemma 7].) Now the random variables

( <u>4</u> ) k N ~ (k) and ( <u>4</u>) k N ~ + (k)

sample values in the tails of the distributions w k, that is, values that lie outside any xed region ("; 1 ") in the cumulative distribution for large enough k. Since the w k converge weakly to w 1, it follows from the strict positivity of w on R + that, as k! 1, we have

<u>4</u> k ~ 3 N (k)! 0; <u>4</u> k ~ + 3 N (k)! 1:

Theorem 5.2 follows.

### 6. AVERAGE LEAF COUNTS AND CONJECTURE C

#

We return to the study of 3x + 1 trees, and study uctuations in the leaf counts of such trees caused by the branching pattern at the base of the tree, in its rst j levels. That is, we estimate the expected size of pruned 3x + 1 trees T (a) whose root node k lies in a xed congruence clase l mod 3j. This expected value is X E [l mod 3j] := 3j (k +1) N (a) k k a mo d 3k +1 a l mo d 3j for j 1.

**Theorem 6.1.** For each j 1 and l 6 0 mod 3 there is a positive constant W [l mod 3 j] such that

<u>4</u> k Ek [l mod 3j] = (W [l mod 3j] + o(1)) 3 (6.1)

as k! 1.

*Proof.* We will use the formula (corresponding to j = 0)

1 X k N (a) = <u>4</u>; (6.2) 2 3 k k 3 a mo d 3k +1 a60 mo d 3

which is proved in [Lagarias and Weiss 1992, The- orem 3.1]. We rst establish recursions for the quantities Ek [l mod 3j]. The recursions are based on the bot-

tom branching of the 3x + 1 tree, which depends on l mod 9, and is as follows:

<u>1</u> 1 2l mod 3j 2l mod 3j 3 (2l 1) mod 3j r r r A A A A r Ar l mod 3j l mod 3j

l 1; 4; 5; 7 mod 9 l 2; 8 mod 9

This gives the recursion

<u>1</u> Nk (a) = Nk 1 (2a) + (a mod 9)Nk 1 3 (2a 1);

in which

0 if l 1; 4; 5; 7 mod 9 (l mod 9) := 1 if l 2; 8 mod 9

is an indicator function for the presence of a branch of the tree with edge label 1. Summing this recur- sion over all a mod 3k +1 we get, for k j 2,

Ek [l mod 3j] = Ek 1 [2l mod 3j] <u>1</u> 1 + (l mod 9)Ek 1 [ 3 (2l 1) mod 3j]: (6.3)

If j 2 but 1 k < j then

Ek [l mod 3j] = Ek [l mod 3k]:

The case j = 1 must be treated separately. The recursions become

Ek [1 mod 3] = Ek 1 [2 mod 3]; <u>2 4</u> k 1 Ek [2 mod 3] = Ek 1 [1 mod 3] + 3 3;

where (6.2) was used to obtain the last equation. We have E1 [1 mod 3] = 1 = 4 <u>3</u> 3 <u>4</u> and E1 [2 mod 3] = 3 <u>5</u> = <u>5</u> 4 3 <u>4</u>, from which we deduce

<u>4</u> k Ek [l mod 3] = wl (k) 3

for l = 1; 2, in which w1 (k) and w2 (k) obey the recurrences

w1 (k) = <u>3</u> 4 w2 (k 1);

w2 (k) = 3 w1 (k 1) + 1 :

This yields w2 (k) = 16 <u>9</u> w2 (k 2) + <u>1</u> 2, from which one easily deduces

w1 (k) = <u>6</u> + O <u>3</u> k; 7 4 <u>8 3</u> k (6.4) w2 (k) = 7 + O 4 :

Now (6.1) follows for j = 1 with

<u>6 8</u> W [1 mod 3] = 7 and W [2 mod 3] = 7 : (6.5)

For j 2, let W [l mod 3j] be dened recursively in j as the unique solution to the system of linear equations

W [l mod 3j] = <u>3</u> 4 W [2l mod 3j] + (l mod 9)W [ 3 <u>1</u> (2l 1) mod 3j 1] : (6.6)

The quantities W [ 3 <u>1</u> (2l 1) mod 3j 1] are known, <u>3</u> and this linear system has matrix I 4 P, where P is a certain permutation matrix, which is clearly invertible since ( I 3

P) 1 = I +
3 P + 3 P 2 +. 4 4 4 Next, dene the quantities [l mod 3 j] by k j j j <u>4</u> k Ek [l mod 3] = W [l mod 3] + k [l mod 3] 3;

and set

[3 j] := max [l mod 3 j] : k k l 60 mo d 3

We claim that there are positive constants cj such that [3 j] cj <u>7</u> k : (6.7) k 8

If so, then (6.1) follows. For j = 1 this holds for all k 1 by (6.4), choos- ing a suitable value for c1. We prove (6.7) for j 2 by induction on j, where for each j we verify it for all k by induction on k 1. The constants cj are dened recursively by

j <u>8</u> k cj = max 6cj 1; max k [3] 7 : 1 k j

Assume (6.7) is true for j 1 and all k. For j and 1 k < j, (6.7) holds by the denition of cj. For j k, the recursions (6.3) give

k [l mod 3j] = <u>3</u> 4 k 1 [2l mod 3j] + (l mod 9)k [ 1 (2l 1) mod 3j 1] :

<u>4</u> k **Corollary 6.2.** Let D (k) = N (k). For each 3 j 1, we have

+ + lim sup D

(k) Wj
:= max W [l mod 3j]; k!1 l 60 mo d 3 lim inf D (k) Wj := min W [l mod 3j]: k!1 l 60 mo d 3

*Proof.* Extreme values on leaf counts satisfy obvious inequalities in relation to mean values.

The limit j! 1 in Corollary 6.2 yields

+ + + lim sup D

(k) W1
:= lim sup Wj; k!1 j!1 lim inf D (k) W1 := lim inf Wj : j!1 k!1

# + In order for Conjecture C to hold, W and W 1 1 must satisfy

+ 0 < W 1 < 1 < W 1 < 1: (6.10)

This is unproved, but would follow from the Limit Function Conjecture stated below.

Table 3 presents data on the extreme values Wj

+ and Wj, as well as on the quantities

+ j 0 j max W [l mod 3] W [l mod 3] j := l l 0 mo d 3j 1

In particular the recursions yield the inequality

[3 j] <u>3</u> [3 j] + <u>3</u> [3 j 1]: k 4 k 1 4 k 1

This gives, by the induction hypothesis,

k 1 k 1 k [3 j] 3 cj 7 + 3 cj 7 cj 7; k 4 8 4 1 8 8

since cj 6cj 1, completing the induction step. (One can prove that k [3j] is O ( 4 <u>3</u>

)(1+")k for any
" > 0, by a similar argument.)

The densities W [l mod 3j] are determined recur- sively by solving the linear system (6.6). For j = 2, we obtain

<u>3456 4608</u> 9 W [1 mod 9] = 3367; W [2 mod 9] = 3367; > = W [4 mod 9] = 3367 <u>3258</u>; W [8 mod 9] = <u>4344</u> 3367; (6.8) >; W [7 mod 9] = 3367 <u>1944</u>; W [5 mod 9] = <u>2592</u> 3367 :

We now show, for later use, that the quantities W [l mod 3j] satisfy, for all j 1, the mean value formula

1 X j 1 W [l mod 3] = 1: (6.9) 2 3j j l mo d 3 l 60 mo d 3

This holds for j = 1 by (6.5). For j 2, summing up (6.6) over all l mod 3j we get

X X <u>1</u> W [l mod 3j] = <u>3</u> W [l 0 mod 3j 1]: 4 4 l mo d 3j l 0 mo d 3j 1 l 60 mo d 3 l 0 60 mo d 3

Now (6.9) follows by induction on j, because its left-hand side equals, by the equation just given,

1 X 0 j 1 2 W [l mod 3] = 1: 2 3j 0 j 1 l mo d 3 l 0 60 mo d 3

Using the quantities W [l mod 3j] we can obtain asymptotic bounds on the number of leaves in ex- tremal trees.

which bound how fast W and W + are changing j j as j! 1. It also gives the quantities l mod 3j attaining Wj + and Wj, with l expressed in base 3, j 1 + as well as l mod 3 attaining j. On comparing the values in Table 3 with the ex- + treme densities D (k) and D (k) in Table 1, we see that by k = 9 the values W + and W seem to be accounting for nearly all of the observed variation in D +

(k) and D (k). (Note that W8 < D (8);
this is not contradictory because W8 is an asymp- totic limit as k! 1. However we must have 8 <u>3</u> 8 D (8) minl E8 [l mod 3]( 4 ).) The data in Table 3 suggest that the quantities W [l mod 3j] may explain all the extremal varia- tion in leaf count sizes in an asymptotic sense. We therefore propose the following conjecture.

j min l (mod 3j) Wj max l (mod 3 j ) Wj + max l (mod 3j 1 ) j +

1 13 0:857 23 1:143 { 0:286 2 213 0:577 023 1:369 23 0:599 3 2213 0:528 2023 1:493 223 0:407 4 22213 0:517 02023 1:561 2223 0:302 5 022213 0:504 121223 1:611 22223 0:209 6 2022213 0:503 2121223 1:649 222223 0:166 7 10022213 0:498 12121223 1:672 2222223 0:116 8 210022213 0:497 212121223 1:690 22222223 0:085 9 2210022213 0:494 2020202023 1:704 222222223 0:062 10 12210022213 0:493 02020202023 1:714 2222222223 0:045 11 212210022213 0:491 202020202023 1:721 22222222223 0:033

**TABLE 3.** Extreme densities W [l mod 3j].

**Extremal Limit Conjecture.** D +

(k) and D (k) satisfy martingale property is that, for each residue class
lim sup D +

(k) = W1 +
and lim inf D (k) = W1. mod 3j, k!1 k!1 E [Wj () j mod 3 j] = Wj (); We observe that the recursion for W [l mod 3j] +1 has a regular structure. These quantities interpo- late to a function dened almost everywhere on the which is equivalent to

invertible 3-adic integers 2 X <u>1</u> W [ + k 3j mod 3j +1] = W [ mod 3j]: 3 Z 3 = f 2 Z 3 : 1 or 2 mod 3g; k =0 (6.12) as we now show. We view Z 3 as a measure space To establish (6.12), we dene with the 3-adic measure with (Z 3) = 1, so that <u>2</u> X [l mod 3 j] := W [l mod 3 j] W [l mod 3 j 1]: (Z 3) = 3. P1 j **Theorem 6.3.** For-almost al l = j =0 aj 3j 2 Z 3, The recursion (6.6) for l mod 3, subtracted from that for l mod 3 j +1, gives the limit

X [l mod 3j +1] = <u>3</u> 4 X [2l mod 3j +1] W1 () := lim W [ mod 3j] (6.11) <u>1</u> j j!1 + (l mod 9)X [ (2l 1) mod 3] : (6.13) 3 exists. We now prove by induction on j 1 that <u>3</u> X 2 *Proof.* Let = 2, so that (Z 3) = 1 is a prob-j +1 j j +1 A[l mod 3] := X [l + k 3 mod 3] = 0 ability measure. Dene for j 1 the functions k =0(6.14) Wj : Z 3! R by for all l mod 3j +1. The base case j = 1 is veried by Wj () := W [ mod 3j]; direct computation, using (6.8). For the induction step, (6.13) summed over l, l + 3j, and l + 2 3j and view fWj : j 1g as random variables on Z 3 gives with respect to. We claim that fWj : j 1g j +1 j +1 A[l mod 3] = <u>3</u> A[2l mod 3] is a martingale with respect to the-elds fFj : 4 j 1g with Fj = fresidue classes mod 3j g. The + (l mod 9)A[ <u>1</u> (2l 1) mod 3j] :

The last term A[ 3 <u>1</u> (2l 1) mod 3j] vanishes by the induction hypothesis, so the equation becomes the invertible linear system

(I 4 <u>3</u>

P) A[l mod 3j
+1] = 0:

This gives (6.14). Substituting the denition of X [l mod 3j +1] in (6.14) gives (6.12); hence fWj : j 1g is a martingale. The mean value formula (6.9) gives Z E jWj j = E [Wj] = Wj ()d () = 1 Z3

for j 1. Now the Martingale Convergence The- orem [Billingsley 1979, Theorem 35.4] applies to fWj : j 1g, so the theorem follows.

We may dene the limit function W1 () for all 2 Z 3 by

W1 () = lim sup W [ mod 3j]: j!1

Here W1 () 0 and the value +1 is allowed. The Martingale Convergence Theorem also gives Z E [W1] = W1 () d () Z3 = E jW1 j = E jW1 j = 1: (6.15)

The data in Table 3 suggest that j + tends to 0 P1 + rapidly enough that j =0 j < 1, in which case W [ mod 3j] would converge uniformly to W1 () for all 2 Z 3. Therefore we propose:

**Limit Function Conjecture.** The function W1 : Z 3! R is continuous and nonzero, and

W1 () = lim W [ mod 3j] j!1

for al l 2 Z 3.

If this conjecture is true, then taking the limit as j! 1 in (6.6) shows that W1 () satises the functional equation

<u>3 1</u> W1 () = 4 W1 (2)+ ( mod 9)W1 ( 3 (2 1)) : (6.16)

Since Z 3 is compact, this conjecture also implies that W1 + = sup W1 () < 1 2Z3 and W1 = inf W1 () > 0: 2Z3

Since (6.15) and (6.16) imply that W1 () cannot be the constant function 1, we must have W1 < + 1 < W 1, and (6.10) follows. Thus the Limit Func- tion Conjecture and the Extremal Limit Conjec- # ture together imply Conjecture C. Finally, we note some resemblance of the recur- sion (6.6) to the Krasikov inequalities studied in [Applegate and Lagarias 1995b].

### ACKNOWLEDGEMENT

We are indebted to R. Pemantle for suggesting the method used to prove Theorem 4.1. We thank J.

A. Reeds and the referee for helpful comments.
### REFERENCES

[Applegate and Lagarias 1995a] D. Applegate and J. C. Lagarias, \Density bounds for the 3x + 1 problem, I: Tree-search method", Math. Comp. 64 (1995), 411{

426.
[Applegate and Lagarias 1995b] D. Applegate and J. C. Lagarias, \Density bounds for the 3 x + 1 problem, II: Krasikov inequalities", Math. Comp. 64 (1995), 427{

438.
[Athreiya and Ney 1972] K. B. Athreiya and P. E. Ney, Branching Processes, Springer, New York, 1972.

[Billingsley 1979] P. Billingsley, Probability and Mea- sure, Wiley, New York, 1979.

[Borovkov and Pfeifer 1993] K. Borovkov and D. Pfeifer, \Estimates for the Syracuse problem via a probabilis- tic model", preprint, 1993.

[Crandall 1978] R. E. Crandall, \On the `3x + 1' problem", Math. Comp. 32 (1978), 1281{1292.

[Harris 1963] T. E. Harris, The Theory of Branch- ing Processes, Springer, Berlin, 1963. Reprinted by Dover, New York, 1988.

[Kesten and Stigum 1966] H. Kesten and B. P. Stigum, [Muller 1991] H. Muller, \Das `3n + 1' Problem", \A limit theorem for multidimensional Galton{ Mitteilungen Math. Ges. Hamburg 12 (1991), 231{ Watson processes", Ann. Math. Stat. 37 (1966), 251. 1211{1223. [Rawsthorne 1985] D. W. Rawsthorne, \Imitation of [Lagarias 1985] J. C. Lagarias, \The 3x + 1 problem an iteration", Math. Mag. 58 (1985), 172{176. and its generalizations", Amer. Math. Monthly 92 [Wagon 1985] S. Wagon, \The Collatz problem", Math. (1985), 3{21. Intel ligencer 7 (1985), 72{76. [Lagarias and Weiss 1992] J. C. Lagarias and A. Weiss, [Wirsching 1994] G. J. Wirsching, \On a Markov chain \The 3x + 1 problem: Two stochastic models", Ann. underlying the backwards Syracuse algorithm", Rev. Applied Prob. 2 (1992), 229{261. Roum. Math. Pure Appl. 39 (1994), 915{926.

[Leavens and Vermeulen 1992] G. Leavens and M. Ver-[Wirsching 1995] G. J. Wirsching, \The dynamical meulen, \3x + 1 search programs", Computers and system on the natural numbers generated by the Mathematics, with Applications 24 (1992), no. 11, 3n + 1 function", Habilitationsschrift, Katholische 79{99. Universitat Eichstatt, 1995.

David Applegate, AT&T Bell Laboratories, 600 Mountain Avenue, Murray Hill, NJ 07974 (david@research.att.com)

Jerey C. Lagarias, AT&T Bell Laboratories, 600 Mountain Avenue, Murray Hill, NJ 07974 (jcl@research.att.com)

Received June 20, 1994; accepted in revised form July 9, 1995
