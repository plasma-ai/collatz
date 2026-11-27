RESEARCH ARTICLEJournal of the London  
Mathematical Society

# Additive and geometric transversality of fractal sets in the integers

Daniel Glasscock<sup>1</sup> | Joel Moreira<sup>2</sup> | Florian K. Richter<sup>3</sup>

<sup>1</sup>Dept. of Mathematics and Statistics,  
University of Massachusetts Lowell,  
Lowell, Massachusetts, USA

<sup>2</sup>Mathematics Institute, University of  
Warwick, Coventry, UK

<sup>3</sup>École Polytechnique Fédérale de  
Lausanne (EPFL), Lausanne, Switzerland

## Correspondence

Joel Moreira, Mathematics Institute,  
University of Warwick, Zeeman Building,  
Coventry CV4 7AL, UK.

Email: [joel.moreira@warwick.ac.uk](mailto:joel.moreira@warwick.ac.uk)

## Funding information

Swiss National Science Foundation,  
Grant/Award Number: TMSGI2-211214

## Abstract

By juxtaposing ideas from fractal geometry and dynamical systems, Furstenberg proposed a series of conjectures in the late 1960's that explore the relationship between digit expansions with respect to multiplicatively independent bases. In this work, we introduce and study — in the discrete context of the integers — analogs of some of the notions and results surrounding Furstenberg's work. In particular, we define a new class of fractal sets of integers that parallels the notion of  $\times r$ -invariant sets on the 1-torus and investigate the additive and geometric independence between two such fractal sets when they are structured with respect to multiplicatively independent bases. Our main results in this direction parallel the works of Furstenberg, Hochman–Shmerkin, Shmerkin, Wu, and Lindenstrauss–Meiri–Peres and include:

- • a classification of all subsets of the positive integers that are simultaneously  $\times r$ - and  $\times s$ -invariant;
- • integer analogs of two of Furstenberg's transversality conjectures pertaining to the dimensions of the intersection  $A \cap B$  and the sumset  $A + B$  of  $\times r$ - and  $\times s$ -invariant sets  $A$  and  $B$  when  $r$  and  $s$  are multiplicatively independent; and
- • a description of the dimension of iterated sumsets  $A + A + \dots + A$  for any  $\times r$ -invariant set  $A$ .

We achieve these results by combining ideas from fractal geometry and ergodic theory to build a bridge between the continuous and discrete regimes. For the transversality results, we rely heavily on quantitative bounds on the  $L^q$ -dimensions of projections of restricted digit Cantor measures obtained recently by Shmerkin. We end by outlining a number of open questions and directions regarding fractal subsets of the integers.

MSC 2020

11A63, 28A80 (primary), 11K55, 37C45 (secondary)

## Contents

| 1. INTRODUCTION . . . . .                                                                    | 3  |
|----------------------------------------------------------------------------------------------|----|
| 1.1. Preview of the main results . . . . .                                                   | 4  |
| 1.2. History and context . . . . .                                                           | 6  |
| 1.3. Main results. . . . .                                                                   | 9  |
| 1.4. Overview of the paper . . . . .                                                         | 12 |
| 2. SUMS AND INTERSECTIONS OF MULTIPLICATIVELY INVARIANT SUBSETS OF THE REALS . . . . .       | 13 |
| 2.1. Fractal geometry of sets and measures in Euclidean space . . . . .                      | 13 |
| 2.2. Multiplicatively invariant sets and restricted digit Cantor sets . . . . .              | 17 |
| 2.3. A uniform Frostman exponent projection theorem. . . . .                                 | 19 |
| 2.4. Geometric transversality in the reals . . . . .                                         | 22 |
| 2.5. Additive transversality of sumsets in the reals . . . . .                               | 24 |
| 3. DISCRETE FRACTAL GEOMETRY AND MULTIPLICATIVELY INVARIANT SUBSETS OF THE INTEGERS. . . . . | 26 |
| 3.1. Notions of dimension for subsets of integers . . . . .                                  | 27 |
| 3.2. Dimension regularity of multiplicatively invariant sets. . . . .                        | 30 |
| 3.3. Connections to symbolic dynamics. . . . .                                               | 32 |
| 3.4. Connections to fractal geometry of the reals . . . . .                                  | 36 |
| 4. TRANSVERSALITY BETWEEN MULTIPLICATIVELY INVARIANT SUBSETS OF THE INTEGERS. . . . .        | 38 |
| 4.1. Sets that are simultaneously multiplicatively invariant. . . . .                        | 38 |
| 4.2. Intersections of multiplicatively independent invariant sets . . . . .                  | 40 |
| 4.3. Sums of multiplicatively independent invariant sets . . . . .                           | 41 |
| 4.4. An example that shows $\Re$ -invariance does not suffice . . . . .                      | 45 |
| 4.5. Iterated sums of a multiplicatively invariant set . . . . .                             | 48 |
| 5. OPEN DIRECTIONS. . . . .                                                                  | 49 |
| 5.1. Positive density for sumsets of full dimension . . . . .                                | 49 |
| 5.2. Small intersections . . . . .                                                           | 50 |
| 5.3. Difference sets . . . . .                                                               | 50 |

| 5.4. Analogous results for other notions of discrete dimension . . . . .                            | 51 |
|-----------------------------------------------------------------------------------------------------|----|
| 5.5. Polynomial functions of multiplicatively invariant sets . . . . .                              | 51 |
| 5.6. Multiplicatively invariant sets in relation to other arithmetic sets in the integers . . . . . | 52 |
| 5.7. Transversality of multiplicatively invariant sets in the $rs$ -adics . . . . .                 | 53 |
| REFERENCES . . . . .                                                                                | 53 |

# 1 | INTRODUCTION

Number theorists in the first half of the 20th century were among the first to consider the degree to which base 2 and base 3 representations of real numbers are independent. An open conjecture attributed to Mahler [35] postulates, for example, that if  $(a_n)_{n=1}^\infty \subseteq \{0, 1\}$  is not eventually periodic, then at least one of the numbers  $\sum_{n=1}^\infty a_n 2^{-n}$  and  $\sum_{n=1}^\infty a_n 3^{-n}$  is transcendental. In a different vein, Cassels [8] and Schmidt [39], answering a question of Steinhaus about Cantor’s middle thirds set  $C$ , proved that almost every number in  $C/2$  (with respect to the  $\log 2/\log 3$ -dimensional Hausdorff measure) is normal to every base which is not a power of 3. More general questions along these lines — which is almost every real number with respect to any continuous  $\times 3$ -invariant measure on  $[0,1]$  normal to every base that is not a power of 3 — remain open, despite considerable partial progress [21, 22, 30].

Studying the independence between different representations of real numbers remains an active area of research that brings together results and techniques from number theory, ergodic theory, and geometric measure theory. Parallel investigations concerning representations of integers appear to be less developed but are no less natural or interesting. It is the purpose of this paper to advance those investigations by demonstrating various forms of independence between different base representations in the non-negative integers. One of the basic principles that underpin our results in this direction states the following:

If  $r$  and  $s$  are multiplicatively independent positive integers (meaning that the quantity  $\log(r)/\log(s)$  is irrational) and  $A$  and  $B$  are subsets of the non-negative integers that are structured with respect to base- $r$  and base- $s$  representations, respectively, then  $A$  and  $B$  lie in general position.

The following unresolved conjecture of Erdős [11] exemplifies this heuristic: *for all  $n \geq 9$ , it is impossible to the express the number  $2^n$  in base 3 using only the digits 0 and 1; see [10, 27]* for some recent progress. Today, Erdős’ conjecture is understood as merely a special case of a much broader conjecture that asserts that any infinite set of natural numbers that has a “simple” description in base  $r$  must have a “complex” description in base  $s$  (see Question 5.2 in Section 5.2 for more details). A related folklore conjecture in number theory [38] posits that  $\{0, 1, 82\,000\}$  is exactly the set of nonnegative integers that can be written in bases 2, 3, 4, and 5 using only the digits 0 and 1. A partial answer to this was given recently by Burrell and Yu [7], who proved that the set  $A$  of nonnegative integers that can be written in bases 4 and 5 using only the digits 0 and 1 satisfies  $|A \cap [0, N]| \leq C_\varepsilon N^\varepsilon$  for all  $\varepsilon > 0$ .

In this paper, we aim to (1) introduce a family of multiplicatively structured “fractal” subsets of the nonnegative integers that naturally arise from digit restrictions, and (2) investigate the *transversality*, or independence, between members of that family that are structured with respect to multiplicatively independent bases. Our investigation is strongly motivated by the heuristic and conjectures mentioned above and by the recent resolutions of a pair of Furstenberg’s conjectures concerning notions of geometric and additive transversality of fractal subsets of the reals. Our results give integer parallels of those advancements in the reals, generalize the aforementioned result of Burrell and Yu, and make progress toward Erdős’ conjecture.

Before recounting the relevant history and stating our main results in full generality, we focus our attention on the special case of restricted digit Cantor sets in the nonnegative integers. Although restricted digit Cantor sets comprise only a small subclass of the sets that we consider, most of our results are already novel and interesting for this class. In this sense, the following section serves as a preview of our main results.

## 1.1 | Preview of the main results

Let  $\mathbb{N} = \{1, 2, 3, \dots\}$  and  $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ . An *integer base- $r$  restricted digit Cantor set* is a set of non-negative integers whose base- $r$  expansion includes only digits from a fixed set  $D \subseteq \{0, 1, \dots, r-1\}$ , that is,

$$\left\{ \sum_{i=0}^n a_i r^i \mid n \in \mathbb{N}_0, a_0, \dots, a_n \in D \right\}. \quad (1.1)$$

The *(mass) dimension* of such a set  $A$  is  $\dim A := \log |D| / \log r$ , in the sense that  $|A \cap [0, N)| = N^{\dim A + o(1)}$ . We discuss notions of dimension for more general subsets of the nonnegative integers in the next section and define them precisely in (1.12) and Definition 3.1. While a number of arithmetic properties of integer restricted digit Cantor sets are well studied — divisibility [3], distribution in arithmetic progressions [12, 26], number of prime factors [25], and character sums [2] — much less appears to be known about the relationship between such sets when they are structured with respect to different bases.

Let  $r$  and  $s$  be *multiplicatively independent* positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be base- $r$  and base- $s$  restricted digit Cantor sets, respectively. Under these assumptions, our results demonstrate that the sets  $A$  and  $B$  are transverse both in a geometric/probabilistic sense and in an additive combinatorial sense. More precisely, the sets  $A$  and  $B$  are

- • geometrically/probabilistically in general position, in the sense that neither  $A$  nor  $B$  contains the other and in the sense that the size of  $A \cap B$  is at most what is expected if  $A$  and  $B$  were independent random sets;
- • additive combinatorially disjoint, in the sense that the cardinality of the sumset  $A + B$  is nearly as large as possible, and hence, there are only very few coincidences amongst the sums  $a + b$  for  $a \in A$  and  $b \in B$ .

Our main Theorems **A** and **B** address the first point, while Theorem **C** addresses the second. We move now to formulate corollaries of those theorems that clearly demonstrate these notions of independence.

To describe all of the elements of a nontrivial base-5 restricted digit Cantor set in base 17, all 17 digits are required. The following corollary of Theorem **A** generalizes this observation by showing that restricted digit Cantor structures with respect to multiplicatively independent bases are mutually incompatible. It also provides an integer analogue of a well-known theorem of Furstenberg; see Theorem 1.1 below.

**Corollary of Theorem A.** *Under the assumptions on the sets  $A$  and  $B$  above, if  $A \subseteq B$ , then either  $A = \{0\}$  or  $B = \mathbb{N}_0$ .*

The finer question about the size of the intersection  $A \cap B$  is addressed in Theorem B. For  $N \in \mathbb{N}$ , define  $A_N = A \cap [0, N)$  and  $B_N = B \cap [0, N)$ . The sets  $A_N$  and  $B_N$  would be probabilistically independent if  $|A_N \cap B_N|/N = |A_N||B_N|/N^2$ . Examples show that the sets  $A$  and  $B$  can be disjoint, even in the case that both  $A$  and  $B$  have a large set of allowed digits, so the inequality

$$\frac{|A_N \cap B_N|}{N} \ll \frac{|A_N|}{N} \cdot \frac{|B_N|}{N} \quad (1.2)$$

for all  $N$  large can be understood to demonstrate a type of asymptotic probabilistic transversality between the sets  $A$  and  $B$ . (As explained in the next section, such an inequality can also be interpreted as  $A_N$  and  $B_N$  being geometrically in general position.) Theorem B shows that (1.2) holds up to a factor of  $N^\varepsilon$ ; the precise extent to which (1.2) holds remains open and is addressed briefly in Section 5.2.

**Corollary of Theorem B.** *Under the assumptions on the sets  $A$  and  $B$  above, for all  $\varepsilon > 0$  and all sufficiently large  $N$ ,*

- • if  $\dim A + \dim B \geq 1$ , then

$$\frac{|A_N \cap B_N|}{N} \leq N^\varepsilon \cdot \frac{|A_N|}{N} \cdot \frac{|B_N|}{N};$$

- • if  $\dim A + \dim B < 1$ , then

$$|A_N \cap B_N| \leq N^\varepsilon.$$

As an example application, let  $C_{4,\{0,1\}}$  and  $C_{5,\{0,1\}}$  be the sets of nonnegative integers that have only digits 0 and 1 in their base 4 and 5 expansions, respectively. Since  $\log 2/\log 4 + \log 2/\log 5 < 1$ , it follows that  $|C_{4,\{0,1\}} \cap C_{5,\{0,1\}}| = o(N^\varepsilon)$ , which recovers the theorem of Burrell and Yu's mentioned in the previous section.

If  $X$  and  $Y$  are finite sets of real numbers, then it is easy to check that

$$|X| + |Y| - 1 \leq |X + Y| \leq |X||Y|.$$

Equality holds on the left if and only if  $X$  and  $Y$  are arithmetic progressions of the same step size. When  $|X + Y|$  is near this lower bound, inverse theorems in combinatorial number theory (e.g., [41, Ch. 5]) provide additive structural information on the sets  $X$  and  $Y$ . At the other end of the spectrum, equality holds on the right if and only if none of the sums  $x + y$ , with  $x \in X$  and  $y \in Y$ , coincide. In this case, the sets  $X$  and  $Y$  lie in general position from an additive combinatorial point of view.

In this context, the inequality

$$|A_N + B_N| \gg \min(N, |A_N| \cdot |B_N|) \quad (1.3)$$

can be understood as demonstrating additive combinatorial transversality between the sets  $A_N$  and  $B_N$ . Theorem C shows that (1.3) holds up to a factor of  $N^\varepsilon$ ; the extent to which (1.3) holds is unknown and is discussed briefly in Section 5.1.

**Corollary of Theorem C.** *Under the assumptions on the sets  $A$  and  $B$  above, for all  $\varepsilon > 0$  and all sufficiently large  $N$ ,*

$$|A_N + B_N| \geq \min(N, |A_N| \cdot |B_N|)/N^\varepsilon.$$

Theorems A–C are more general than the corollaries above might suggest. Indeed, each result applies not only to restricted digit Cantor sets, but to a wider class of integer fractal sets called *multiplicatively invariant* sets. Moreover, each set can be replaced by a rounded image of itself under any affine transformation of  $\mathbb{R}$ . Finally, in Theorem C, the sets  $A$  and  $B$  can be replaced by arbitrary subsets of  $A$  and  $B$ , and set cardinality can be replaced with a notion of discrete Hausdorff content. We will introduce multiplicatively invariant sets in Section 1.3 and state our main results precisely there, after providing some historical context and motivation for them in the next section.

## 1.2 | History and context

In the language of fractal geometry and dynamical systems, Furstenberg [14, 15] established a number of conjectures and results that explore the relationship between multiplicative structures with respect to different bases in the real numbers. The notion of structure particularly relevant to this work is that of multiplicative invariance: a set  $X \subseteq [0, 1]$  is  $\times r$ -invariant if it is closed and  $T_r X \subseteq X$ , where  $T_r : [0, 1] \rightarrow [0, 1]$  denotes the map

$$T_r : x \mapsto rx \bmod 1.$$

We call a set  $X \subseteq [0, 1]$  *multiplicatively invariant* if it is  $\times r$ -invariant for some  $r \geq 2$ .

One of Furstenberg’s first and most well-known results concerning multiplicatively invariant sets is the following theorem, the measure-theoretic analog of which is the  $\times 2, \times 3$  conjecture, a central open problem in ergodic theory.

**Theorem 1.1** [14, Theorem 4.2]. *If  $X \subseteq [0, 1]$  is simultaneously  $\times 2$ - and  $\times 3$ -invariant, then either  $X$  is finite or  $X = [0, 1]$ .*

The numbers 2 and 3 in Theorem 1.1 can be replaced by any pair of multiplicatively independent positive integers  $r$  and  $s$ . Following Theorem 1.1, Furstenberg conjectured that if  $X, Y \subseteq [0, 1]$  are  $\times r$ - and  $\times s$ -invariant, respectively, then  $X$  and  $Y$  are *transverse* in more than one sense, some of which are made precise below. While some of Furstenberg’s “transversality conjectures” remain open, two of them were resolved recently by Hochman and Shmerkin [20], Shmerkin [40], and, independently, Wu [43]. Both of these conjectures are particularly relevant to this work, so we will expound on them further now.

In Euclidean geometry, linear subspaces  $U, V \subseteq \mathbb{R}^d$  are said to be *in general position* (or *transverse*) if

$$\dim(U \cap V) = \max(0, \dim U + \dim V - d), \text{ and}$$

$$\dim(U + V) = \min(\dim U + \dim V, d).$$

By analogy, Furstenberg conjectured<sup>†</sup> that if  $r$  and  $s$  are multiplicatively independent and  $X$  and  $Y$  are  $\times r$ - and  $\times s$ -invariant subsets of  $[0,1]$ , then

$$\dim_H(X \cap Y) \leq \max(0, \dim_H X + \dim_H Y - 1), \text{ and} \quad (1.4)$$

$$\dim_H(X + Y) = \min(\dim_H X + \dim_H Y, 1), \quad (1.5)$$

where  $\dim_H$  denotes the Hausdorff dimension.

With no assumptions on the sets  $X, Y \subseteq [0,1]$ , it is not difficult to find examples for which neither (1.4) nor (1.5) hold. Nevertheless, it is a consequence of Marstrand's projection and slicing theorems<sup>‡</sup> that for all Borel sets  $X$  and  $Y$ , the typical dilated sets  $\lambda X$  and  $\eta Y$  are transverse in the sense of (1.4) and (1.5).

**Theorem 1.2** [32, Theorems II and III]. *Let  $X$  and  $Y$  be Borel subsets of  $[0,1]$ . For Lebesgue-a.e.  $\lambda, \eta, \sigma \in \mathbb{R}$ ,*

$$\dim_H(\lambda X \cap (\eta Y + \sigma)) \leq \max(0, \dim_H(X \times Y) - 1), \text{ and} \quad (1.6)$$

$$\dim_H(\lambda X + \eta Y) = \min(\dim_H(X \times Y), 1). \quad (1.7)$$

In this context, Furstenberg's conjectures in (1.4) and (1.5) say that the multiplicative invariance of the sets  $X$  and  $Y$  can be leveraged to change the result in Marstrand's theorem from concerning the typical sets  $\lambda X \cap (\eta Y + \sigma)$  and  $\lambda X + \eta Y$  to concerning the specific ones  $X \cap Y$  and  $X + Y$ . In fact, Furstenberg conjectured that for  $\times r$ - and  $\times s$ -invariant sets  $X$  and  $Y$ , the inequality in (1.6) and equality in (1.7) hold for all nonzero  $\lambda$  and  $\eta$  and all  $\sigma$ . Hochman and Shmerkin resolved the sumset conjecture by proving a stronger result for multiplicatively invariant measures, and several years later Shmerkin [40] and Wu [43] independently resolved the intersection conjecture. (These works resolved both conjectures for classes of attractors of iterated function systems, too.) Several more recent works offer new proofs of (1.4) and (1.5); see, for example, [1, 18, 24, 47].

**Theorem 1.3** [40, 43] and [20]. *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $X, Y \subseteq [0,1]$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. For all  $\lambda, \eta \in \mathbb{R} \setminus \{0\}$  and all  $\sigma \in \mathbb{R}$ ,*

$$\overline{\dim}_M(\lambda X \cap (\eta Y + \sigma)) \leq \max(0, \dim_H X + \dim_H Y - 1), \text{ and} \quad (1.8)$$

$$\dim_H(\lambda X + \eta Y) = \min(\dim_H X + \dim_H Y, 1), \quad (1.9)$$

where  $\overline{\dim}_M$  denotes the upper Minkowski dimension.

<sup>†</sup> The intersection conjecture (1.4) is one of several conjectures stated in [15]. The sumset conjecture (1.5) does not, as far as we are aware, appear by Furstenberg in print, but it was known to have originated with him.

<sup>‡</sup> Marstrand's slicing and projection theorems originally concern orthogonal projections of subsets of the plane and intersections with lines. Images of the Cartesian product  $X \times Y$  under orthogonal projections are, up to affine transformations which preserve dimension, sumsets of the form  $\lambda X + \eta Y$ , while intersections of  $X \times Y$  with lines are affinely equivalent to sets of the form  $\lambda X \cap (\eta Y + \sigma)$ . Also note that for sufficiently regular sets  $X$  and  $Y$ ,  $\dim_H(X \times Y) = \dim_H X + \dim_H Y$ ; see, for example, [33, Corollary 8.11].

The upper bound on the dimension of fibers in (1.8) suffices to give the lower bound on the dimension of sumsets necessary for (1.9), as was observed in [16]; for elaboration on the connection between the two, see the discussion following [20, Conjecture 1.2]. Shmerkin’s main result in [40], which concerns the decay of  $L^q$  norms of certain self-similar measures of dynamical origin, proves (1.8) by controlling the Frostman exponent of images of regular measures under projections. We derive a number of our main theorems from Shmerkin’s work, which we elaborate on further in Section 2.3.

In an effort to better understand the role that the multiplicative independence between the bases plays in the sumset theorem, it is natural to ask about the sum of sets that are all structured with respect to the same base  $r$ . Taking  $X \subseteq [0, 1]$  to be those numbers that can be written in decimal with only the digits 0, 1, and 2, we see that the equality in (1.5) need not hold:

$$\frac{\log 5}{\log 10} = \dim_H(X + X) < 2 \dim_H X = \frac{2 \log 3}{\log 10}.$$

Nevertheless, it is a consequence of the following theorem of Lindenstrauss, Meiri, and Peres that the dimension of the iterated sumset  $X + \dots + X$  approaches 1 as the number of summands increases.

**Theorem 1.4** [31, Corollary 1.2]. *Let  $(X_i)_{i=1}^\infty$  be a sequence of  $\times r$ -invariant subsets of  $[0, 1]$ . If  $\sum_{i=1}^\infty \dim_H X_i / |\log \dim_H X_i|$  diverges, then*

$$\lim_{n \rightarrow \infty} \dim_H (X_1 + \dots + X_n) = 1.$$

This theorem demonstrates that the structure captured by multiplicative invariance sits transversely to the additive structure captured by additive closure: because the sumset  $X_1 + \dots + X_n$  fills out the entire space (with respect to the Hausdorff dimension), the sets  $X_i$  are not contained in an additively closed set of dimension less than 1. Dimension growth of iterated sumsets under weaker regularity conditions was studied recently in [13].

While there is a strong historical precedent for the study of  $\times r$ -invariant subsets of the unit interval, less seems to be known in the integer and  $p$ -adic settings, despite the fact that many of the same objects and questions can be naturally formulated there.

Furstenberg [15], assuming a positive answer to one of his yet-unresolved transversality conjectures in the reals, drew a connection between the real and integer regimes by showing that given any finite word from the alphabet  $\{0, \dots, 9\}$ , the decimal expansion of the number  $2^n$  contains that word provided that  $n$  is sufficiently large. This (conditionally) solves an analog of Erdős’ conjecture mentioned earlier.

The folklore conjecture mentioned in the second paragraph in Section 1 is profitably understood in terms of intersections of restricted digit Cantor sets and, as such, evokes the real transversality conjecture of Furstenberg in (1.4). Burrell and Yu’s [7] results toward a resolution of this conjecture rely heavily on Yu’s work in [47] on improvements to Shmerkin and Wu’s resolution of Furstenberg’s intersection conjecture. Drawing on results in [47], Yu [44] also shows that there are few solutions to the equation  $x + y = z$  in which the variables come from different integer restricted digit Cantor sets. Using projection theorems and Newhouse’s gap lemma, Yu [46] furthermore proves that there are infinitely many sums of powers of five that can be written as sums of powers of three and four.

The first author proved in [17, Theorem 1.4] a discrete analog of Marstrand’s projection theorem, building on the work of Lima and Moreira in [28]: for all  $A, B \subseteq \mathbb{Z}$  satisfying a necessary dimension condition<sup>†</sup> and for Lebesgue-a.e.  $(\lambda, \eta) \in \mathbb{R}^2$ ,

$$\overline{\dim}_M([\lambda A + \eta B]) = \min \left( \overline{\dim}_M(A \times B), 1 \right), \quad (1.10)$$

where the upper mass dimension,  $\overline{\dim}_M$ , is defined in (1.12) below,  $[\cdot]$  denotes the floor function, and  $[\lambda A + \eta B] := \{[\lambda a + \eta b] \mid a \in A, b \in B\}$ . It is reasonable to conjecture by analogy that if  $A$  and  $B$  are restricted digit Cantor sets with respect to multiplicatively independent bases, then (1.10) would hold for all nonzero  $\lambda, \eta \in \mathbb{R}$ . We show that this is indeed the case in Theorem C and its generalizations.

### 1.3 | Main results

Our primary goals for this article are to introduce the study of multiplicatively invariant subsets of the nonnegative integers and to bring transversality results in the integers more in line with those in the reals by giving full-fledged analogs of Theorems 1.1, 1.3, and 1.4. To that end, we begin by introducing an analog of a  $\times r$ -invariant set for the integers.

Let  $r \in \mathbb{N}, r \geq 2$ . Define  $\mathfrak{R}_r : \mathbb{N}_0 \rightarrow \mathbb{N}_0$  and  $\mathfrak{L}_r : \mathbb{N}_0 \rightarrow \mathbb{N}_0$  by

$$\mathfrak{R}_r : n \mapsto \lfloor n/r \rfloor \quad \text{and} \quad \mathfrak{L}_r : n \mapsto n - r^k \lfloor n/r^k \rfloor,$$

where  $k = \lfloor \log n / \log r \rfloor$  when  $n \geq 1$ . The maps  $\mathfrak{R}_r$  and  $\mathfrak{L}_r$  are best understood using the base- $r$  representations of nonnegative integers: if  $n = a_k r^k + \dots + a_1 r + a_0$ ,  $a_k \neq 0$ , is the base- $r$  representation of  $n$ , then

$$\mathfrak{R}_r(n) = a_k r^{k-1} + \dots + a_2 r + a_1 \quad \text{and} \quad \mathfrak{L}_r(n) = a_{k-1} r^{k-1} + \dots + a_1 r + a_0.$$

In other words, the map  $\mathfrak{R}_r$  “forgets” the least significant digit (the right-most digit, hence the letter  $\mathfrak{R}$ ), whereas the map  $\mathfrak{L}_r$  “forgets” the most significant digit (the left-most digit, hence the letter  $\mathfrak{L}$ ) in base  $r$ . For example, in base  $r = 10$ , we have  $\mathfrak{R}_{10}(71\ 393) = 7139$  and  $\mathfrak{L}_{10}(71\ 393) = 1393$ .

**Definition 1.5.** A set  $A \subseteq \mathbb{N}_0$  is  $\times r$ -invariant if  $\mathfrak{R}_r(A) \subseteq A$  and  $\mathfrak{L}_r(A) \subseteq A$ . We call  $A \subseteq \mathbb{N}_0$  multiplicatively invariant if it is  $\times r$ -invariant for some  $r \geq 2$ .

It may be helpful to note that a  $\times r$ -invariant set  $A$  need not satisfy  $rA \subseteq A$  and that there are examples, showing that the condition  $rA \subseteq A$  does not yield a natural integer analog of the notion of  $\times r$ -invariance on the unit interval; see Section 4.4.

There are many natural examples of  $\times r$ -invariant subsets of  $\mathbb{N}_0$ . Integer base- $r$  restricted digit Cantor sets, defined in (1.1), are clearly  $\times r$ -invariant. More general examples arise from symbolic subshifts of  $\{0, 1, \dots, r - 1\}^{\mathbb{N}_0}$ . For any closed and left-shift-invariant set  $\Sigma \subseteq \{0, 1, \dots, r - 1\}^{\mathbb{N}_0}$ , the

<sup>†</sup>The condition is that the upper mass dimension of  $A \times B$  is equal to the upper counting dimension of  $A \times B$ . The upper mass dimension is defined in (1.12), while the upper counting dimension of  $A \times B$  is equal to  $\limsup_{N \rightarrow \infty} \max_{z \in \mathbb{Z}^2} \log |(A \times B) \cap (z + \{-N, \dots, N\}^2)| / \log N$ .

corresponding *language set* is defined by

$$\mathcal{L}(\Sigma) = \{w_0 w_1 \cdots w_k \mid w_0 w_1 \cdots \in \Sigma, k \in \mathbb{N}_0\}.$$

Any language set naturally embeds in two ways into the nonnegative integers as

$$\begin{aligned} & \{w_0 r^k + \cdots + w_{k-1} r + w_k \mid w_0 w_1 \cdots w_k \in \mathcal{L}(\Sigma)\}, \\ & \{w_k r^k + \cdots + w_1 r + w_0 \mid w_0 w_1 \cdots w_k \in \mathcal{L}(\Sigma)\}, \end{aligned}$$

yielding sets that are  $\times r$ -invariant. For more details, see Definition 3.9 and Proposition 3.10, and for more such examples, see Examples 3.12. As yet another source of  $\times r$ -invariant subsets of the nonnegative integers, we note that if  $X$  is a  $\times r$ -invariant subset of  $[0,1]$ , then the set

$$\bigcup_{k \in \mathbb{N}_0} \{\lfloor r^k x \rfloor \mid x \in X\}$$

can be shown to be  $\times r$ -invariant; see Section 3.4 for more details.

Our first result in the integer setting is an analog of Theorem 1.1 that demonstrates that there are no nontrivial examples of sets that exhibit structure simultaneously with respect to multiplicatively independent bases. Theorem A is proved in Section 4.1 by expanding on the well-known argument that all nonzero decimal digits appear as the most significant digit of  $2^n$ . We define  $[X]_\delta := \{z \in \mathbb{R} \mid \exists x \in X \text{ with } |z - x| \leq \delta\}$  to be the  $\delta$ -neighborhood of the set  $X$ .

**Theorem A.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. If  $\lambda, \eta > 0$ ,  $\sigma, \tau \in \mathbb{R}$  and  $\delta > 0$  are such that*

$$\lambda A + \tau \subseteq [\eta B + \sigma]_\delta, \tag{1.11}$$

then either  $A$  is finite or  $B = \mathbb{N}_0$ .

To measure the size of multiplicatively invariant subsets of  $\mathbb{N}_0$  and their sumsets and Cartesian products, we make use of two notions of dimension in the integers that parallel the classical Minkowski and Hausdorff dimensions from geometric measure theory. The discrete analog of the lower and upper Minkowski dimension are the *lower and upper mass dimensions*, defined for  $A \subseteq \mathbb{N}_0^d$  as

$$\begin{aligned} \underline{\dim}_M A &= \liminf_{N \rightarrow \infty} \frac{\log |A \cap [0, N)^d|}{\log N} = \sup \left\{ \gamma \geq 0 \mid \liminf_{N \rightarrow \infty} \frac{|A \cap [0, N)^d|}{N^\gamma} > 0 \right\}, \\ \overline{\dim}_M A &= \limsup_{N \rightarrow \infty} \frac{\log |A \cap [0, N)^d|}{\log N} = \sup \left\{ \gamma \geq 0 \mid \limsup_{N \rightarrow \infty} \frac{|A \cap [0, N)^d|}{N^\gamma} > 0 \right\}. \end{aligned} \tag{1.12}$$

Whenever  $\underline{\dim}_M A = \overline{\dim}_M A$ , we say that the mass dimension of  $A$  exists and denote it by  $\dim_M A$ . In analogy to the way in which the classical Hausdorff dimension can be defined in terms of the unlimited Hausdorff content (see Section 2.1), the *lower and upper discrete Hausdorff dimensions* of  $A$  are defined to be

$$\underline{\dim}_H A = \sup \left\{ \gamma \geq 0 \mid \liminf_{N \rightarrow \infty} \frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)^d)}{N^\gamma} > 0 \right\},$$

$$\overline{\dim}_H A = \sup \left\{ \gamma \geq 0 \mid \limsup_{N \rightarrow \infty} \frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)^d)}{N^\gamma} > 0 \right\},$$

where the *discrete  $\gamma$ -Hausdorff content*,  $\mathcal{H}_{\geq 1}^\gamma$ , is defined in Definition 2.2. If these two quantities agree then we say that the *discrete Hausdorff dimension* of  $A$ ,  $\dim_H A$ , exists and is equal to this quantity.

The mass dimension and the upper discrete Hausdorff dimension are systematically studied along with a host of other discrete dimensions in [5]. We discuss these notions of dimension and the interplay between them at greater length in Section 3.1. For the current discussion, it is helpful to know that

$$\underline{\dim}_H \leq \underline{\dim}_M \leq \overline{\dim}_M \quad \text{and} \quad \overline{\dim}_H \leq \overline{\dim}_H \leq \overline{\dim}_M,$$

and that for any  $\times r$ -invariant set  $A \subseteq \mathbb{N}_0$ , both the mass dimension  $\dim_M A$  and the discrete Hausdorff dimension  $\dim_H A$  exist and coincide; see Proposition 3.6.

Our next main results in the integer setting demonstrate geometric and additive combinatorial transversality between  $\times r$ - and  $\times s$ -invariant subsets of integers. Thus, these results parallel the results of Hochman and Shmerkin, Shmerkin, and Wu by verifying analogs of Furstenberg's intersection and sumset conjectures.

Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Define  $\bar{\gamma} = \max(0, \dim_H A + \dim_H B - 1)$ . (In what follows, recall the use of the floor notation  $\lfloor \cdot \rfloor$  described just after (1.10) above.)

**Theorem B.** For all  $\varepsilon, \lambda, \eta > 0$ ,  $\sigma, \tau \in \mathbb{R}$ , and sufficiently large  $N \in \mathbb{N}$ ,

$$|\lfloor \lambda(A \cap [0, N)) + \tau \rfloor \cap \lfloor \eta(B \cap [0, N)) + \sigma \rfloor| \leq N^{\bar{\gamma}+\varepsilon}.$$

In particular, for all  $\lambda, \eta > 0$  and  $\sigma, \tau \in \mathbb{R}$ ,

$$\overline{\dim}_M(\lfloor \lambda A + \tau \rfloor \cap \lfloor \eta B + \sigma \rfloor) \leq \max(0, \dim_H A + \dim_H B - 1).$$

The upper bound on the dimension of the set  $\lfloor \lambda A + \tau \rfloor \cap \lfloor \eta B + \sigma \rfloor$  in Theorem B provides an analog in the integers to the result of Shmerkin and Wu in (1.8) in the reals. Theorem B will be derived as a corollary of Theorem 4.3, a stronger result proved in Section 4.2 in which we demonstrate that the upper bound on  $|\lfloor \lambda(A \cap [0, N)) + \tau \rfloor \cap \lfloor \eta(B \cap [0, N)) + \sigma \rfloor|$  is uniform over a compact set of scaling parameters.

Our next theorem gives an integer analog of the result of Hochman and Shmerkin in (1.9). We bound both the cardinality and the discrete Hausdorff content of the set  $\lfloor \lambda A' + \eta B' \rfloor$  from below in terms of the cardinality and the discrete Hausdorff content of the product set  $A' \times B'$ , where  $A'$  and  $B'$  are arbitrary subsets of  $A$  and  $B$ . Note that  $\dim_H(A \times B) = \dim_H A + \dim_H B$  holds because  $A$  and  $B$  are multiplicatively invariant (see Corollary 3.8), but this equality need not hold for arbitrary subsets  $A' \subseteq A$  and  $B' \subseteq B$ . Hence, the role played by  $\dim_H A + \dim_H B$  in Theorem B is now played by  $\dim_H(A' \times B')$  in this next result.

**Theorem C.** For all  $\varepsilon, \lambda, \eta > 0, \gamma \in [0, 1]$ , sufficiently large  $N$  and nonempty  $A' \subseteq A \cap [0, N), B' \subseteq B \cap [0, N)$ ,

$$\begin{aligned} ||\lambda A' + \eta B'|| &\geq \frac{|A' \times B'|}{N^{\bar{\gamma}+\varepsilon}}, \text{ and} \\ \frac{\mathcal{H}'_{\geq 1}(|\lambda A' + \eta B'|)}{N^\gamma} &\gg_{\varepsilon, \lambda, \eta, \gamma} \frac{\mathcal{H}'_{\geq 1}^{\gamma+\bar{\gamma}+\varepsilon}(A' \times B')}{N^{\gamma+\bar{\gamma}+\varepsilon}}. \end{aligned}$$

In particular, for all  $\dim \in \{\overline{\dim}_M, \overline{\dim}_M, \overline{\dim}_H, \overline{\dim}_H\}$ ,

$$\dim(|\lambda A + \eta B|) = \min(1, \dim(A \times B)),$$

and, if  $\dim_H A + \dim_H B \leq 1$ , then for all  $A' \subseteq A, B' \subseteq B$ ,

$$\dim(|\lambda A' + \eta B'|) = \dim(A' \times B').$$

Just as with Theorem B, we derive Theorem C from a more general result, Theorem 4.6 proved in Section 4.3, which demonstrates that the inequalities in Theorem C hold uniformly over the scaling parameters  $\lambda$  and  $\eta$ . Both Theorem B and Theorem C are proved by combining the uniformity in Shmerkin's main theorem in [40] with tools from ergodic theory in an appropriate symbolic dynamic setting. It remains an interesting question whether there is a direct way of deriving Theorem C from Theorem B, in analogy to the continuous setting where it is known that upper bounds on the dimension of fibers imply lower bounds on the dimension of sumsets.

Our final main result in the integer setting is an analog of Theorem 1.4 concerning the dimension of iterated sumsets of  $\times r$ -invariant sets. Our deduction of Theorem D from Theorem 1.4 highlights the flexibility of the machinery developed in this paper to transfer results from the reals to the integers.

**Theorem D.** Let  $(A_i)_{i=1}^\infty$  be a sequence of  $\times r$ -invariant subsets of  $\mathbb{N}_0$ . If  $\sum_{i=1}^\infty \dim_H A_i / |\log \dim_H A_i|$  diverges, then

$$\lim_{n \rightarrow \infty} \overline{\dim}_H(A_1 + \cdots + A_n) = 1.$$

In the same way as in the continuous regime, this theorem demonstrates that the structure captured by  $\times r$ -invariance in  $\mathbb{N}_0$  sits transversely to the additive structure captured by additive closure. It also demonstrates the connection between  $\times r$ -invariant subsets of the integers and  $\times r$ -invariant subsets of  $[0, 1]$ , and it will serve to emphasize the role multiplicative independence plays in the other results in this section.

## 1.4 | Overview of the paper

The paper is organized as follows. In Section 2, we derive the intersection and sumset transversality results for multiplicatively invariant subsets of  $[0, 1]$  from the main result in [40]. We begin Section 3 with the basic facts and results we need from discrete fractal geometry in Section 3.1 and continue by connecting  $\times r$ -invariant subsets of  $\mathbb{N}_0$  to symbolic dynamics and multiplicatively invariant subsets of the reals. Section 3 lays the groundwork for Section 4, where we prove our main results: Theorems A–D. We construct an example in Section 4.4 that demonstrates that Theorem C is not expected to hold under weaker assumptions. Finally, we conclude the paper with Section 5 by outlining a number of open problems and directions.

## 2 | SUMS AND INTERSECTIONS OF MULTIPLICATIVELY INVARIANT SUBSETS OF THE REALS

In this section, we prove that subsets of  $[0,1]$  that are multiplicatively invariant with respect to multiplicatively independent bases are both geometrically and additive combinatorially transverse. Our theorems are derived from the main result of Shmerkin [40], but we give particular care on emphasizing the “uniformity” in the parameters. While most of the results in this section are already implicit in the literature, we spell out the full details to have the precise statements we need, and we provide complete proofs for the benefit of nonexperts.

This is the only section in the paper in which we draw on classical fractal geometry, so we begin by establishing the basic terminology and results.

The set of real numbers,  $\mathbb{R}$ , is equipped with the usual Euclidean metric, and, for convenience, all product spaces in the work are endowed with the  $L^1$  (taxicab) metric. The distance between  $x, y \in \mathbb{R}^d$  is denoted by  $|x - y|$ , and the open ball centered at  $x$  with radius  $\delta$  is denoted by  $B(x, \delta)$ . Throughout the paper, a *measure* refers to a nonnegative-valued Radon measure on  $\mathbb{R}^d$ . The total mass of a measure  $\mu$  is  $\|\mu\| := \mu(\mathbb{R}^d)$ , and its support is denoted as  $\text{supp } \mu$ . The push-forward of  $\mu$  under a map  $\varphi$  is denoted as  $\varphi\mu$ , so that  $\varphi\mu(B) = \mu(\varphi^{-1}B)$  for all measurable sets  $B$ .

Finally, given two positive-valued functions  $f$  and  $g$ , we write  $f \ll_{a_1, \dots, a_k} g$  if there exists a constant  $c > 0$  depending only on the quantities  $a_1, \dots, a_k$  for which  $f(x) \leq cg(x)$  for all  $x$  in the domain common to both  $f$  and  $g$ . We write  $f \succ_{a_1, \dots, a_k} g$  if both  $f \ll_{a_1, \dots, a_k} g$  and  $f \gg_{a_1, \dots, a_k} g$ .

### 2.1 | Fractal geometry of sets and measures in Euclidean space

In this subsection, we give a terse summary of the necessary notation, terminology, and basic results from traditional fractal geometry. The reader interested in learning more will find most of this material in Mattila [33, Ch. 4]. Throughout this subsection,  $\rho$  and  $\gamma$  are positive real numbers and  $X \subseteq \mathbb{R}^d$  is nonempty.

#### Definition 2.1.

- • The set  $X$  is  $\rho$ -separated if for all distinct  $x_1, x_2 \in X$ ,  $|x_1 - x_2| \geq \rho$ .
- • The *packing number* of  $X$  (sometimes also called the metric entropy of  $X$ ) at scale  $\rho$  is

$$\mathcal{N}(X, \rho) = \sup \{ |X_0| \mid X_0 \subseteq X \text{ is } \rho\text{-separated} \}.$$

- • The *upper Minkowski dimension* of  $X$  is

$$\overline{\dim}_M X = \limsup_{\rho \rightarrow 0^+} \frac{\log \mathcal{N}(X, \rho)}{\log \rho^{-1}}.$$

The *lower Minkowski dimension*,  $\underline{\dim}_M X$ , is defined analogously with a limit infimum in place of the limit supremum. If the lower and upper Minkowski dimensions agree, then that value is the *Minkowski dimension* of  $X$ ,  $\dim_M X$ . It is easy to check that for all  $\rho < 1$ ,  $\overline{\dim_M X} = \limsup_{N \rightarrow \infty} \log \mathcal{N}(X, \rho^{-N}) / \log \rho^N$  and similarly for  $\underline{\dim_M X}$ .

**Definition 2.2.**

- • The discrete Hausdorff content of  $X$  at scale  $\rho$  and dimension  $\gamma$  is

$$\mathcal{H}_{\geq \rho}^\gamma(X) = \inf \left\{ \sum_{i \in I} \delta_i^\gamma \mid X \subseteq \bigcup_{i \in I} B_i, B_i \text{ open ball of diameter } \delta_i \geq \rho \right\}.$$

- • The unlimited Hausdorff content at dimension  $\gamma$  of  $X$  is

$$\mathcal{H}_{> 0}^\gamma(X) = \inf \left\{ \sum_{i \in I} \delta_i^\gamma \mid X \subseteq \bigcup_{i \in I} B_i, B_i \text{ open ball of diameter } \delta_i > 0 \right\}.$$

- • The Hausdorff dimension of  $X$  is

$$\dim_H X = \sup \{ \gamma \in \mathbb{R} \mid \mathcal{H}_{> 0}^\gamma(X) > 0 \} = \inf \{ \gamma \in \mathbb{R} \mid \mathcal{H}_{> 0}^\gamma(X) = 0 \}.$$

Note that if  $X$  is compact, the index set  $I$  in the definitions of  $\mathcal{H}_{\geq \rho}^\gamma(X)$  and  $\mathcal{H}_{> 0}^\gamma(X)$  may be taken to be finite.

*Remark 2.3.* The discrete Hausdorff content tends to the unlimited Hausdorff content in the limit as the scale tends to zero. More precisely, for  $X \subseteq \mathbb{R}^d$  compact and  $\gamma \geq 0$ ,

$$\lim_{\rho \rightarrow 0^+} \mathcal{H}_{\geq \rho}^\gamma(X) = \mathcal{H}_{> 0}^\gamma(X).$$

It follows that if  $\lim_{\rho \rightarrow 0} \mathcal{H}_{\geq \rho}^\gamma(X) > 0$ , then  $\dim_H X \geq \gamma$ . The proof is straightforward; see [18, Lemma 2.4].

Recall the notation  $[X]_\delta$  for the  $\delta$ -neighborhood of  $X$ :

$$[X]_\delta := \{ z \in \mathbb{R}^d \mid \exists x \in X \text{ with } |z - x| \leq \delta \}.$$

The Hausdorff distance between two nonempty, compact sets  $X, Y \subseteq \mathbb{R}^d$  is

$$d_H(X, Y) := \inf \{ \delta > 0 \mid X \subseteq [Y]_\delta \text{ and } Y \subseteq [X]_\delta \}.$$

By the Blaschke selection theorem, the set of all nonempty, compact subsets of  $\mathbb{R}^d$  equipped with the Hausdorff distance is a complete metric space.

**Lemma 2.4.** Suppose  $X, Y \subseteq \mathbb{R}^d$  are nonempty, compact and  $X \subseteq [Y]_\delta$ . For all nonempty, compact  $X' \subseteq X$ , there exists a nonempty, compact  $Y' \subseteq Y$  such that  $d_H(X', Y') \leq \delta$ .

*Proof.* Define  $Y' = Y \cap [X']_\delta$ . By definition, the set  $Y'$  is compact and  $Y' \subseteq [X']_\delta$ . Since  $X' \subseteq [Y]_\delta$ , the set  $Y'$  is nonempty. To see that  $X' \subseteq [Y']_\delta$ , let  $x \in X'$ . Since  $X \subseteq [Y]_\delta$ , there exists  $y \in Y$  such that  $|x - y| \leq \delta$ . This implies that  $y \in Y \cap [X']_\delta$ , which shows that  $x \in [Y \cap [X']_\delta]_\delta = [Y']_\delta$ , as was to be shown.  $\square$ 

We proceed with a number of straightforward lemmas that describe how the packing number and discrete Hausdorff content behave as functions of the set and the scale. We include full proofs for completeness.

**Lemma 2.5.** *For all  $a, \rho > 0$ , all nonempty, compact sets  $X, Y \subseteq \mathbb{R}^d$  satisfying  $X \subseteq [Y]_{a\rho}$ , and all  $\gamma \in [0, d]$ ,*

$$\mathcal{N}(X, \rho) \ll_{a,d} \mathcal{N}(Y, \rho), \quad (2.1)$$

$$\mathcal{H}_{\geq \rho}^\gamma(X) \ll_{a,d} \mathcal{H}_{\geq \rho}^\gamma(Y). \quad (2.2)$$

*Proof.* Let  $X' \subseteq X$  be a maximal  $\rho$ -separated subset of  $X$ . Define a map  $\pi : X' \rightarrow Y$  by choosing for each point  $x \in X'$  a point  $\pi x \in Y$  such that  $|x - \pi x| \leq a\rho$ . Define  $Y' = \pi X'$ . Since  $X'$  is  $\rho$ -separated, there are at most  $C = C(a, d) > 0$  many points of  $X'$  in any closed ball of radius  $(a + 1)\rho$ . It follows that the map  $\pi$  is at most  $C$ -to-1, and hence, that  $|Y'| \gg_{a,d} |X'|$ . It also follows that there are at most  $C$  many points of  $Y'$  in any closed ball of radius  $\rho$ . Therefore, the set  $Y'$  can be thinned to a set  $Y'' \subseteq Y'$  that is  $\rho$ -separated and that satisfies  $|Y''| \gg_{a,d} |Y'|$ . Combining these observations,

$$\mathcal{N}(X, \rho) = |X'| \ll_{a,d} |Y'| \ll_{a,d} |Y''| \leq \mathcal{N}(Y, \rho),$$

which verifies (2.1).

To show (2.2), let  $\{B_i\}_{i \in I}$  be a collection of open balls that covers  $Y$  and where  $B_i$  has diameter  $r_i \geq \rho$  and  $\sum_{i \in I} r_i^\gamma < 2\mathcal{H}_{\geq \rho}^\gamma(Y)$ . It follows that  $X \subseteq \bigcup_{i \in I} [B_i]_{a\rho}$  and  $[B_i]_{a\rho}$  is a ball of diameter  $r_i + 2a\rho \leq (2a + 1)r_i$ . Therefore,  $\mathcal{H}_{\geq \rho}^\gamma(X) \leq \sum_{i \in I} ((2a + 1)r_i)^\gamma \leq 2(2a + 1)^d \mathcal{H}_{\geq \rho}^\gamma(Y)$ .  $\square$ 

**Lemma 2.6.** *For all  $a, \rho > 0$ , all nonempty, compact  $X \subseteq \mathbb{R}^d$ , and all  $\gamma \in [0, d]$ ,*

$$\mathcal{N}(X, \rho) \asymp_{a,d} \mathcal{N}(X, a\rho),$$

$$\mathcal{H}_{\geq \rho}^\gamma(X) \asymp_{a,d} \mathcal{H}_{\geq a\rho}^\gamma(X).$$

*Proof.* Replacing  $\rho$  with  $a\rho$ , we may assume without loss of generality in both statements that  $0 < a \leq 1$ .

Since  $0 < a \leq 1$ , we have that  $\mathcal{N}(X, \rho) \leq \mathcal{N}(X, a\rho)$ . To see the reverse inequality, let  $X' \subseteq X$  be a maximal  $(a\rho)$ -separated subset of  $X$ . Since the set  $X'$  intersects any ball of diameter  $\rho$  in at most  $\ll_{a,d} 1$  many points, it may be thinned to an  $\rho$ -separated subset  $X''$  of  $X'$  with cardinality  $|X''| \gg_{a,d} |X'|$ . Therefore,  $\mathcal{N}(X, a\rho) = |X'| \ll_{a,d} |X''| \leq \mathcal{N}(X, \rho)$ .

Since  $0 < a \leq 1$ , we have that  $\mathcal{H}_{\geq a\rho}^\gamma(X) \leq \mathcal{H}_{\geq \rho}^\gamma(X)$ . To see the reverse inequality, let  $X \subseteq \cup_i B_i$  be an open cover of  $X$  by balls  $B_i$  with  $\text{diam } B_i \geq a\rho$  and  $\sum_i (\text{diam } B_i)^\gamma \leq 2\mathcal{H}_{\geq a\rho}^\gamma(X)$ . Replace  $B_i$  with an open ball  $C_i$  with the same center and with diameter  $\text{diam } B_i/a$ . Since  $B_i \subseteq C_i$ , we have that  $X \subseteq \cup_i C_i$  is an open cover of  $X$  by balls  $C_i$  with  $\text{diam } C_i \geq \rho$ . Therefore,

$$\mathcal{H}_{\geq \rho}^\gamma(X) \leq \sum_i (\text{diam } C_i)^\gamma = a^{-\gamma} \sum_i (\text{diam } B_i)^\gamma \leq 2a^{-\gamma} \mathcal{H}_{\geq a\rho}^\gamma(X),$$

**Lemma 2.7.** For all  $\rho > 0$ , all nonempty, compact  $X \subseteq \mathbb{R}^d$ , all Lipschitz  $\varphi : \mathbb{R}^d \rightarrow \mathbb{R}^k$  with Lipschitz constant  $a > 0$ , and all  $\gamma \in [0, d]$ ,

$$\begin{aligned}\mathcal{N}(\varphi(X), \rho) &\ll_{a,d} \mathcal{N}(X, \rho), \\ \mathcal{H}_{\geq \rho}^\gamma(\varphi(X)) &\ll_{a,d} \mathcal{H}_{\geq \rho}^\gamma(X).\end{aligned}$$

*Proof.* Let  $X' \subseteq X$  be such that  $\varphi(X')$  is a maximal  $\rho$ -separated subset of  $\varphi(X)$ . Since  $\varphi$  has Lipschitz constant  $a$ , the points of  $X'$  are  $\rho/a$ -separated. Thus, by Lemma 2.6,

$$\mathcal{N}(\varphi(X), \rho) = |X'| \leq \mathcal{N}(X, \rho/a) \ll_{a,d} \mathcal{N}(X, \rho).$$

verifying the first inequality.

To see the second inequality, note that if  $B$  is an open ball in  $\mathbb{R}^d$ , then the diameter of  $\varphi(B)$  is bounded from above by  $a \cdot \text{diam } B$ . Hence, there exists an open ball  $C \subseteq \mathbb{R}^k$  with  $\text{diam } B \leq \text{diam } C \leq \max(a, 1) \text{diam } B$  and such that  $\varphi(B) \subseteq C$ .

If  $\cup_i B_i$  is a cover of  $X$  by open balls  $B_i$  with  $\text{diam } B_i \geq \rho$ , then, finding for each  $B_i$  a ball  $C_i$  as described above, we obtain a cover  $\cup_i C_i$  of the image set  $\varphi(X)$  by open balls  $C_i \subseteq \mathbb{R}^k$  with  $\rho \leq \text{diam } C_i \leq \max(a, 1) \text{diam } B_i$ . It follows that

$$\mathcal{H}_{\geq \rho}^\gamma(\varphi(X)) \leq \max(a, 1)^\gamma \mathcal{H}_{\geq \rho}^\gamma(X),$$

as was to be shown. □

**Definition 2.8.** The real number  $\gamma$  is a Frostman exponent for a measure  $\mu$  if there exists a constant  $c > 0$  such that for all balls  $B \subseteq \mathbb{R}^d$ ,

$$\mu(B) \leq c(\text{diam } B)^\gamma. \tag{2.3}$$

If (2.3) holds only for balls  $B$  of diameter greater than/less than  $\rho$ , then  $\gamma$  is a Frostman exponent at scales larger than/smaller than  $\rho$ , respectively.

The following lemmas are discrete versions of the well-known mass distribution principle and Frostman's lemma. This pair of results describes a close relationship between the discrete Hausdorff content of a set and the Frostman exponents of measures supported on that set.

**Lemma 2.9** (cf. [6, Lemma 1.2.8]). Let  $c, \rho > 0$  and  $\mu$  be a measure on  $\mathbb{R}^d$ . If for all balls  $B \subseteq \mathbb{R}^d$  of diameter at least  $\rho$  we have  $\mu(B) \leq c(\text{diam } B)^\gamma$ , then  $\mathcal{H}_{\geq \rho}^\gamma(\text{supp } \mu) \geq \|\mu\|/c$ .

*Proof.* Let  $\varepsilon > 0$ , and let  $\{B_i\}_{i \in I}$  be a cover of  $\text{supp } \mu$  with balls  $B_i$  of diameter  $\delta_i \geq \rho$  and with  $\sum_{i \in I} \delta_i^\gamma \leq (1 + \varepsilon)\mathcal{H}_{\geq \rho}^\gamma(\text{supp } \mu)$ . Then,

$$\|\mu\| \leq \mu \left( \bigcup_i B_i \right) \leq \sum_i c \delta_i^\gamma \leq c(1 + \varepsilon)\mathcal{H}_{\geq \rho}^\gamma(\text{supp } \mu).$$

The conclusion follows because  $\varepsilon > 0$  was arbitrary. □

**Lemma 2.10.** There exists a constant  $c > 0$ , depending only on the dimension  $d \in \mathbb{N}$ , for which the following holds. For all nonempty, compact  $X \subseteq [0, 1]^d$  and all  $\rho, \gamma > 0$ , there exists a measure  $\mu$ supported on  $X$  with  $\|\mu\| \geq \mathcal{H}_{\geq \rho}^\gamma(X)$  and with the property that for all balls  $B$  of diameter at least  $\rho$ ,  $\mu(B) \leq c(\text{diam } B)^\gamma$ .

*Proof.* This requires only a small modification to the proof of Frostman's Lemma found in [6, Lemma 3.1.1]. By adjusting the constant  $c$ , it suffices to prove the lemma for  $\rho$  of the form  $2^{-k}$ . Construct the 2-adic tree corresponding to the set  $X$  down to level  $k$ . More precisely, the vertices of the tree at level  $\ell$  are the closed, 2-adic cubes of the form

$$\left[ \frac{i_1}{2^\ell}, \frac{i_1 + 1}{2^\ell} \right] \times \dots \times \left[ \frac{i_d}{2^\ell}, \frac{i_d + 1}{2^\ell} \right] \text{ for some } i_1, \dots, i_d \in \{0, \dots, 2^\ell - 1\},$$

which have nonempty intersection with the set  $X$ . Two vertices are adjacent in the tree if one of the corresponding cubes contains the other. Associate to each leaf  $v$  (i.e., a vertex at level  $k$ ) of the tree an arbitrary point  $x_v$  in  $X$  that belongs to the corresponding 2-adic cube.

Instead of defining a measure  $\mu$  on the space of infinite paths through the tree as is done in [6], we define  $\mu$  to be an atomic measure supported on the finite set  $S = \{x_v \mid v \text{ is a leaf}\}$  that are associated to leaves of the tree.

Let  $E$  be the set of edges in the tree. We define an edge conductance (or capacity) function  $c : E \rightarrow [0, 1]$  as follows: an edge  $e$  connecting vertices on levels  $\ell - 1$  and  $\ell$  is given an edge conductance of  $c(e) = 2^{-\ell\gamma}$ . Fix a maximal flow  $f : E \rightarrow [0, 1]$  from the root of the tree to the leaves. This means that for every vertex  $v$  of the tree that is neither the root nor one of the leafs, the sum of  $f(e)$  over all edges connecting  $v$  to a vertex at a higher level equals the value of  $f$  on the (unique) edge connecting  $v$  to a vertex of a lower level. Moreover,  $f$  is restricted by the conductance (so that  $f(e) \leq c(e)$  for all  $e \in E$ ) and attains the highest possible value (among all such flows  $f$ ) of the sum over all edges connecting to a leaf. Define the  $\mu$ -mass of each point  $x_v \in S$  to be equal to the value of  $f$  on the (unique) edge adjacent to the leaf  $v$ .

Every 2-adic cube  $B$  with  $2^{-k} \leq \text{diam } B \leq 2^{-1}$  and with nonempty intersection with  $X$  corresponds to an edge in the tree. By the choice of edge conductance and the fact that the maximal flow is a legal flow,  $\mu(B) \leq (\text{diam } B)^\gamma$ . (Note that this inequality also holds for  $B = [0, 1]^d$ .) A 2-adic grid cover of  $X$  with cells of diameter at least  $2^{-k}$  corresponds to a cut-set of the tree. By the MaxFlow-MinCut theorem, the measure  $\mu$  has total mass equal to the minimum cut, which is necessarily greater than  $\mathcal{H}_{\geq 2^{-k}}^\gamma(X)$ , concluding the proof of the lemma.  $\square$ 

## 2.2 | Multiplicatively invariant sets and restricted digit Cantor sets

In this short subsection, we record some basic facts about multiplicatively invariant subsets of  $[0, 1]$  and the subclass of restricted digit Cantor sets.

**Definition 2.11.** Let  $r \in \mathbb{N}$ ,  $r \geq 2$ , and  $X \subseteq [0, 1]$ .

- • The map  $T_r : [0, 1] \rightarrow [0, 1]$  is defined by  $T_r x = \{rx\}$ , the fractional part of the real number  $rx$ .
- • The set  $X$  is  $\times r$ -invariant if it is closed and  $T_r X \subseteq X$ .
- • The set  $X$  is *multiplicatively invariant* if it is  $\times r$ -invariant for some  $r \geq 2$ .

Multiplicatively invariant sets behave well in regards to dimension: their Hausdorff and Minkowski dimensions agree, and so by [33, Theorem 8.10], the dimension of a Cartesian products of such sets is the sum of the dimensions of the factors.

**Lemma 2.12.** *If  $X, Y \subseteq [0, 1]$  are multiplicatively invariant, then  $\dim_H X = \dim_M X$  and  $\dim_H(X \times Y) = \dim_M(X \times Y) = \dim_H X + \dim_H Y$ .*

*Proof.* The first fact is proven in [14, Proposition III.1]. The second follows immediately from [33, Corollary 8.11] and the fact that  $\dim_H X = \dim_M X$ .  $\square$ 

Restricted digit Cantor sets are important examples of multiplicatively invariant sets, and the natural Bernoulli measures they support will play an important role in the theorems in this section.

### Definition 2.13.

- • The *base- $r$  restricted digit Cantor set with digits from  $D \subseteq \{0, \dots, r-1\}$  is*

$$C_{r,D} = \left\{ \sum_{i=1}^{\infty} \frac{d_i}{r^i} \mid (d_i)_{i \in \mathbb{N}} \subseteq D \right\},$$

the set of those real numbers in  $[0,1]$  expressible in base- $r$  using only digits from  $D$ .

- • The *base- $r$  restricted digit Cantor measure with digits from  $D \subseteq \{0, \dots, r-1\}$ , denoted as  $\mu_{r,D}$ , is the  $(1/|D|)$ -Bernoulli measure on  $C_{r,D}$ , defined as*

$$\mu_{r,D}\left(\left[\frac{j}{r^i}, \frac{j+1}{r^i}\right)\right) = \begin{cases} |D|^{-i} & \text{if } \left[\frac{j}{r^i}, \frac{j+1}{r^i}\right) \cap C_{r,D} \neq \emptyset \\ 0 & \text{otherwise} \end{cases}.$$

- • The *dimension*<sup>†</sup> of the measure  $\mu_{r,D}$  is  $\dim \mu_{r,D} := \log |D| / \log r$ . We also define the dimension of a product of such measures to be the sum of the dimensions of the factors.

The dimensions of a product of restricted digit Cantor sets  $C_{r,D_r} \times C_{s,D_s}$  and of its associated product measure  $\mu := \mu_{r,D_r} \times \mu_{s,D_s}$  coincide and are equal to  $\log r / \log |D_r| + \log s / \log |D_s|$ . In fact, such a measure  $\mu$  is highly regular, in the sense that for all balls  $B \subseteq \mathbb{R}^2$  of diameter  $0 < \delta < 1$  centered at a point in the support of  $\mu$ ,

$$\mu(B) \asymp \delta^{\dim \mu}, \tag{2.4}$$

where the asymptotic constants are independent of  $\delta$ . This follows from the fact that such an estimate holds for single restricted digit Cantor measures, an easy exercise left to the reader.

While multiplicatively invariant sets can be vastly more complicated than restricted digit Cantor sets, the following lemma shows that the former can be approximated from above (with respect to dimension) by the latter. The result is well known; for a proof, see [43, Prop. 9.3].

<sup>†</sup> There are many natural and useful ways to define the dimension of a measure. In this paper, we will need only to consider the dimension of products of restricted digit Cantor measures, a class of measures for which most notions of dimension coincide. Thus, we define “dim  $\mu$ ” for such measures  $\mu$  in a highly specialized way instead of giving a general definition of the symbol.

**Lemma 2.14.** *Let  $X \subseteq [0, 1]$  be multiplicatively invariant. For all  $\varepsilon > 0$ , there exists a restricted digit Cantor set  $X'$  containing  $X$  such that  $\dim_H X' < \dim_H X + \varepsilon$ .*

### 2.3 | A uniform Frostman exponent projection theorem

For  $t \in \mathbb{R}$ , denote by  $\Pi_t : \mathbb{R}^2 \rightarrow \mathbb{R}$  the oblique projection  $\Pi_t(x, y) = x + ty$ . The goal in this subsection is to prove Theorem 2.15 below, which is a result about Frostman exponents for oblique projections of products of restricted digit Cantor measures. This theorem follows implicitly from the results in [40], but since the exact statement does not appear in the literature, we provide a complete proof. We stress the uniformity over the projection parameter  $t$ , which will be crucial to our applications later.

**Theorem 2.15.** *Let  $\mu$  be the product of two restricted digit Cantor measures whose bases are multiplicatively independent. For all compact  $I \subseteq \mathbb{R} \setminus \{0\}$  and all  $0 < \gamma < \min(\dim \mu, 1)$ , there exists  $c > 0$  such that for all  $\rho \in [0, 1]$ ,*

$$\sup_{t \in I, x \in \mathbb{R}} \Pi_t \mu(B(x, \rho)) \leq c\rho^\gamma.$$

Let  $2 \leq r < s$  be multiplicatively independent integers,  $D_r \subseteq \{0, \dots, r-1\}$  and  $D_s \subseteq \{0, \dots, s-1\}$  sets of digits, and  $C_{r, D_r} \subseteq [0, 1]$  and  $C_{s, D_s} \subseteq [0, 1]$  the base- $r$  and base- $s$  restricted digit Cantor sets with allowed digits  $D_r$  and  $D_s$ , respectively. Let  $\mu_{r, D_r}$  and  $\mu_{s, D_s}$  the restricted digit Cantor measures on  $C_{r, D_r}$  and  $C_{s, D_s}$ , respectively, and let  $\mu = \mu_{r, D_r} \times \mu_{s, D_s}$ .

We will prove Theorem 2.15 for the measure  $\mu$  by first proving the following theorem, which we derive from a careful application of Shermkin's recent  $L^q$ -dimension projection theorem [40, Theorem 1.11]. Denote by  $\mathcal{P}_m$  the dyadic partition of  $\mathbb{R}$  into intervals of length  $2^{-m}$ , and denote by  $\log$  the base-2 logarithm.

**Theorem 2.16.** *For all  $q \in (1, \infty)$  and all compact  $I \subseteq \mathbb{R} \setminus \{0\}$ ,*

$$\lim_{m \rightarrow \infty} \sup_{t \in I} \left| \frac{\log \sum_{Q \in \mathcal{P}_m} \Pi_t \mu(Q)^q}{(q-1)m} - \min(\dim \mu, 1) \right| = 0.$$

*Proof.* It suffices to prove Theorem 2.16 for intervals  $I \subseteq (0, \infty)$ . Indeed, note that the set  $1 - C_{s, D_s} = C_{s, \tilde{D}_s}$  is a base- $s$  restricted digit Cantor set with digits from  $\tilde{D}_s = s-1 - D_s$  whose associated restricted digit Cantor measure  $\mu_{s, \tilde{D}_s}$  is the image of the measure  $\mu_{s, D_s}$  under  $x \mapsto 1-x$ . It follows that for  $t < 0$ ,  $\Pi_t \mu$  is a translate of  $\Pi_{-t}(\mu_{r, D_r} \otimes \mu_{s, \tilde{D}_s})$ , a measure that satisfies the conclusion of the theorem. To prove the theorem for  $I \subseteq (0, \infty)$ , it suffices to prove it for every interval  $I$  of the form  $I = [\xi, \xi s)$ , where  $\xi > 0$ , since every compact subset of  $(0, \infty)$  is contained in a finite union of intervals of this form.

Let  $\xi > 0$  and  $\lambda = 1/r$ . Let  $T : [0, 1) \rightarrow [0, 1)$  be the irrational rotation by  $\beta = \log r / \log s$ ,  $Tx = x + \beta \bmod 1$ . For  $t > 0$ , let  $S_t : \mathbb{R} \rightarrow \mathbb{R}$  denote the multiplication by  $t$ . Let  $\Delta_r$  and  $\Delta_s$  be the normalized counting measures on  $D_r$  and  $D_s$ , respectively, and for  $x \in [0, 1)$ , define

$$\Delta(x) = \begin{cases} \Delta_r & \text{if } x \geq \beta \\ \Delta_r * S_{\xi s^x} \Delta_s & \text{if } x < \beta \end{cases}.$$

Given  $x \in [0, 1)$  and  $n \in \mathbb{N}$ , define  $\mu_{x,0} = \delta_0$  and  $\mu_{x,n} = \mu_{x,n-1} * S_{\lambda^n} \Delta(T^n x)$ , where we denote by  $S_{\lambda} \nu$  the pushforward of the measure  $\nu$  under  $S_{\lambda}$ . To each  $x \in X$ , we associate the measure

$$\mu_x = \underset{n=1}{*} S_{\lambda^n} \Delta(T^n x) = \lim_{n \rightarrow \infty} \mu_{x,n}.$$

The tuple  $([0, 1), T, \Delta, \lambda)$  is an example of what Shmerkin calls a “pleasant model” ([40, Definition 1.9]). As such, it follows from [40, Theorem 1.11] that for all  $q \in (1, \infty)$ ,

$$\lim_{m \rightarrow \infty} \sup_{x \in [0, 1)} \left| -\frac{\log \sum_{Q \in \mathcal{P}_m} \mu_x(Q)^q}{(q-1)m} - \min(\alpha, 1) \right| = 0, \quad (2.5)$$

where

$$\alpha = \alpha(q) = \frac{1}{(q-1) \log \lambda} \int_0^1 \log \|\Delta(x)\|_q^q dx$$

and  $\|\nu\|_q^q = \sum_{y \in \mathbb{R}} \nu(\{y\})^q$ . To finish the proof of Theorem 2.16, we will show that for all  $x \in [0, 1)$  and all  $q > 1$ ,  $\mu_x = \Pi_{\xi_{s^x}} \mu$  and  $\alpha = \dim \mu$ .

To see that for each  $x \in [0, 1)$  the measure  $\mu_x$  is equal to  $\Pi_{\xi_{s^x}} \mu$ , observe first that

$$\begin{aligned} \mu_{x,n} &= \mu_{x,n-1} * S_{\lambda^n} \Delta(T^n x) \\ &= \begin{cases} \mu_{x,n-1} * S_{r^{-n}} \Delta_r & \text{if } \{x + n\beta\} \geq \beta \\ \mu_{x,n-1} * S_{r^{-n}} (\Delta_r * S_{\xi_s^{\{x+n\beta\}}} \Delta_s) & \text{if } \{x + n\beta\} < \beta \end{cases}. \end{aligned} \quad (2.6)$$

Note that

$$r^{-n} S^{\{x+n\beta\}} = s^{-n\beta} S^{\{x+n\beta\}} = s^x s^{-[x+n\beta]}.$$

Borrowing notation from Shmerkin, let  $n'(x) := \lfloor x + n\beta \rfloor$ ; it is a function of both  $x$  and  $n$ . Note that  $n'(x)$  can equivalently be described as the cardinality of the set  $\{i \in \{1, \dots, n\} \mid \{x + i\beta\} < \beta\}$ . Now (2.6) becomes

$$\mu_{x,n} = \begin{cases} \mu_{x,n-1} * S_{r^{-n}} \Delta_r & \text{if } \{x + n\beta\} \geq \beta \\ \mu_{x,n-1} * S_{r^{-n}} \Delta_r * S_{s^{-n'(x)} \xi_{s^x}} \Delta_s & \text{if } \{x + n\beta\} < \beta \end{cases}. \quad (2.7)$$

Since convolution is commutative, the fact that the orbit  $\{Tx, \dots, T^n x\}$  visits  $[0, \beta)$  exactly  $n'(x)$  times and (2.7) imply that

$$\mu_{x,n} = \left( \underset{i=1}{*} r^{-i} \Delta_r \right) * S_{\xi_{s^x}} \left( \underset{i=1}{*} S_{s^{-i}} \Delta_s \right).$$

Now for all  $x \in [0, 1)$ ,

$$\lim_{n \rightarrow \infty} \underset{i=1}{*} S_{r^{-i}} \Delta_r = \mu_{r, D_r} \quad \text{and} \quad \lim_{n \rightarrow \infty} \underset{i=1}{*} S_{s^{-i}} \Delta_s = \mu_{s, D_s},$$

which proves that for every  $x \in [0, 1)$ ,  $\mu_x = \lim_{n \rightarrow \infty} \mu_{x,n} = \mu_{r, D_r} * S_{\xi_{s^x}} \mu_{s, D_s} = \Pi_{\xi_{s^x}} \mu$ , as claimed.

To finish the proof, it remains to show that the value  $\alpha$  in (2.5) equals the dimension of  $\mu$ , which is  $\dim \mu = \dim \mu_{r,D_r} + \dim \mu_{s,D_s} = \frac{\log |D_r|}{\log r} + \frac{\log |D_s|}{\log s}$ . Note that for almost every  $x < \beta$ ,  $\|\Delta(x)\|_q^q = \sum_{i \in D_r} \sum_{j \in D_s} \left(\frac{1}{|D_r||D_s|}\right)^q = |D_r|^{1-q} |D_s|^{1-q}$ , and for all  $x \geq \beta$ ,  $\|\Delta(x)\|_q^q = \sum_{i \in D_r} \left(\frac{1}{|D_r|}\right)^q = |D_r|^{1-q}$ . Therefore, by the definition of  $\alpha$ ,

$$\begin{aligned} \alpha &= \frac{1}{(q-1)\log \lambda} \int_0^1 \log \|\Delta(x)\|_q^q dx \\ &= \frac{1}{(1-q)\log r} \left( \int_0^\beta \log \|\Delta(x)\|_q^q dx + \int_\beta^1 \log \|\Delta(x)\|_q^q dx \right) \\ &= \frac{1}{\log r} (\beta(\log |D_r| + \log |D_s|) + (1-\beta)\log |D_r|) \\ &= \frac{\log |D_r|}{\log r} + \frac{\log |D_s|}{\log s}, \end{aligned}$$

as was to be shown.  $\square$ 

Though we have not developed the terminology for it, the conclusion in Theorem 2.16 concerns the  $L^q$ -dimension of the images of  $\mu$  under oblique projections. The following lemma allows us to derive from Theorem 2.16 a statement concerning Frostman exponents of the projected measures.

**Lemma 2.17** (cf. [40, Lemma 1.7]). *Let  $\mu$  be a probability measure on  $\mathbb{R}$ ,  $q > 1$ , and  $\gamma > 0$ . If for all  $m \geq M$ ,*

$$\frac{-\log \sum_{Q \in \mathcal{P}_m} \mu(Q)^q}{(q-1)m} \geq \gamma, \quad (2.8)$$

then for all  $x \in \mathbb{R}$  and all  $\rho < 2^{-M}$ ,  $\mu(B(x, \rho)) \leq 2\rho^{(1-1/q)\gamma}$ .

*Proof.* Note that the inequality in (2.8) rearranges to

$$\sum_{Q \in \mathcal{P}_m} \mu(Q)^q \leq 2^{-m(q-1)\gamma}.$$

Thus, for all  $Q \in \mathcal{P}_m$ ,

$$\mu(Q)^q \leq \sum_{Q \in \mathcal{P}_m} \mu(Q)^q \leq 2^{-m(q-1)\gamma}.$$

This gives the desired inequality for those intervals that are elements of the partition  $\mathcal{P}_m$  for  $m \geq M$ . Any interval of length  $2^{-(m+1)} \leq \rho < 2^{-m}$  is covered by at most two elements of the partition  $\mathcal{P}_{m+1}$ , giving the result.  $\square$ 

We are now in a position to deduce Theorem 2.15 from Theorem 2.16 and Lemma 2.17.

*Proof of Theorem 2.15.* Let  $I \subseteq \mathbb{R} \setminus \{0\}$  be compact and  $0 < \gamma < \gamma' < \min(\dim \mu, 1)$ . Let  $q > 1$  be large enough so that  $(1-1/q)\gamma' > \gamma$ . It follows from Theorem 2.16 that there exists  $M \in \mathbb{N}$  such that for all  $t \in I$  and all  $m \geq M$ ,

$$\frac{-\log \sum_{Q \in \mathcal{P}_m} \Pi_t \mu(Q)^q}{(q-1)m} \geq \gamma'.$$

Let  $0 < \rho_0 < 2^{-M}$  be small enough so that  $2\rho_0^{(1-1/q)\gamma'} < \rho_0^\gamma$ . It follows from Lemma 2.17 that for all  $\rho < \rho_0$ , all  $t \in I$ , and all  $x \in \mathbb{R}$ ,

$$\Pi_t \mu(B(x, \rho)) \leq 2\rho^{(1-1/q)\gamma'}.$$

Since the  $\Pi_t \mu$  mass of any ball is at most 1, by setting  $c = \rho_0^{-\gamma}$ , the conclusion of Theorem 2.15 holds for all  $\rho \in [0, 1]$ .  $\square$ 

## 2.4 | Geometric transversality in the reals

Here, we employ Theorem 2.15 to deduce upper bounds on the packing number of intersections of multiplicatively invariant sets. The idea in the proof below is borrowed from [40, Lemma 1.8].

**Theorem 2.18.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $X, Y \subseteq [0, 1]$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Define  $\bar{\gamma} = \max(0, \dim X + \dim Y - 1)$ . For all compact  $I \subseteq \mathbb{R} \setminus \{0\}$  and  $\varepsilon > 0$ ,*

$$\lim_{\rho \rightarrow 0^+} \sup_{t \in I} \frac{\mathcal{N}((X \times Y) \cap \Pi_t^{-1}(B(x, \rho)), \rho)}{\rho^{-(\bar{\gamma} + \varepsilon)}} = 0.$$

*Proof.* Let  $I \subseteq \mathbb{R} \setminus \{0\}$  be compact and  $\varepsilon > 0$ . According to Lemma 2.14, we can embed  $X$  and  $Y$  into restricted digit Cantor sets of slightly higher dimension. Thus, there exists a product of restricted digit Cantor measures  $\mu$  of dimension  $\dim \mu < \dim_H X + \dim_H Y + \varepsilon/4$  such that  $X \times Y \subseteq \text{supp } \mu$ .

From Theorem 2.15, we have that there exists  $\rho_0 > 0$  such that for all  $\rho < \rho_0$ , all  $t \in I$ , and all  $x \in \mathbb{R}$ ,

$$\Pi_t \mu(B(x, 2\rho)) \leq \rho^{\min(\dim \mu, 1) - \varepsilon/4}.$$

Let  $\rho < \rho_0$ ,  $t \in I$ , and  $x \in \mathbb{R}$ . By (2.4) and the fact that  $\rho_0$  is sufficiently small, every ball of radius  $\rho$  centered at a point of  $\text{supp } \mu$  has  $\mu$ -mass greater than  $\rho^{\dim \mu + \varepsilon/4}$ . Therefore,

$$\mathcal{N}((\text{supp } \mu) \cap \Pi_t^{-1}(B(x, \rho)), 2\rho) \cdot \rho^{\dim \mu + \varepsilon/4} \leq \mu(\Pi_t^{-1}(B(x, 2\rho))) \leq \rho^{\min(\dim \mu, 1) - \varepsilon/4}.$$

It follows now from the fact that  $X \times Y \subseteq \text{supp } \mu$  and Lemma 2.6 that

$$\begin{aligned} \mathcal{N}((X \times Y) \cap \Pi_t^{-1}(B(x, \rho)), \rho) &\leq \mathcal{N}((\text{supp } \mu) \cap \Pi_t^{-1}(B(x, \rho)), \rho) \\ &\ll \mathcal{N}((\text{supp } \mu) \cap \Pi_t^{-1}(B(x, \rho)), 2\rho) \\ &\leq \rho^{\min(\dim \mu, 1) - \dim \mu - \varepsilon/2} \end{aligned}$$

$$\begin{aligned} &= \rho^{-(\max(0, \dim \mu - 1) + \varepsilon/2)} \\ &\leq \rho^{-(\bar{\gamma} + 3\varepsilon/4)}. \end{aligned}$$

The limit in the conclusion of the theorem follows.  $\square$ 

The following corollary is formulated in a way that will make it convenient to apply in the integer setting.

**Corollary 2.19.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $X, Y \subseteq [0, 1]$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Define  $\bar{\gamma} = \max(0, \dim X + \dim Y - 1)$ . For all compact  $I \subseteq \mathbb{R} \setminus \{0\}$  and all  $\varepsilon > 0$ ,*

$$\lim_{\rho \rightarrow 0^+} \sup_{\substack{\lambda, \eta \in I \\ \sigma, \tau \in \mathbb{R}}} \frac{\mathcal{N}([\lambda X + \tau]_\rho \cap [\eta Y + \sigma]_\rho, \rho)}{\rho^{-(\bar{\gamma} + \varepsilon)}} = 0.$$

Note that, taking fixed  $\lambda, \eta, \sigma$  and  $\tau = 0$ , this corollary recovers the Shermkin–Wu theorem encapsulated in (1.8).

*Proof.* Let  $I \subseteq \mathbb{R} \setminus \{0\}$  be compact and  $\varepsilon > 0$ . Denote by  $\pi_1 : (x, y) \mapsto x$  the first coordinate projection. The following facts are straightforward to verify:

- •  $\lambda[X]_\rho = [\lambda X]_{|\lambda|\rho}$ ;
- •  $[X + \tau]_\rho = [X]_\rho + \tau$ ;
- •  $[X]_\rho \cap ([\eta Y]_\rho + \sigma) = \pi_1([X \times Y]_\rho \cap \Pi_{-\eta}^{-1}(\sigma))$ , using that  $X \times Y$  is equipped with the  $L^1$  metric;
- • if  $\varphi$  has Lipschitz constant  $L$ , then  $[X]_\rho \cap \varphi^{-1}(\sigma) \subseteq [X \cap \varphi^{-1}B(\sigma, L\rho)]_\rho$ .

Using these facts in order, we see that there exist  $c_1, c_2 > 1$  depending only on  $I$  such that

$$\begin{aligned} [\lambda X + \tau]_\rho \cap [\eta Y + \sigma]_\rho &\subseteq \lambda \left( [X]_{c_1\rho} \cap \left( \left[ \frac{\eta Y}{\lambda} \right]_{c_1\rho} + \frac{\sigma - \tau}{\lambda} \right) \right) + \tau \\ &= \lambda \pi_1 \left( [X \times Y]_{c_1\rho} \cap \Pi_{-\eta/\lambda}^{-1} \left( \frac{\sigma - \tau}{\lambda} \right) \right) + \tau \\ &\subseteq \lambda \pi_1 \left( \left[ (X \times Y) \cap \Pi_{-\eta/\lambda}^{-1} B \left( \frac{\sigma - \tau}{\lambda}, c_1 c_2 \rho \right) \right]_{c_1 c_2 \rho} \right) + \tau. \end{aligned} \tag{2.9}$$

We have need for four more easily verified facts:

- •  $\mathcal{N}(Z + \tau, \rho) = \mathcal{N}(Z, \rho)$ ;
- •  $\mathcal{N}(\lambda Z, \rho) = \mathcal{N}(Z, \rho/|\lambda|)$ ;
- •  $\mathcal{N}(\pi_1(Z), \rho) \leq \mathcal{N}(Z, \rho)$ ;
- •  $\mathcal{N}([Z]_\delta, \rho) \leq \delta/\rho \mathcal{N}(Z, \rho)$ .

Applying  $\mathcal{N}(\cdot, \rho)$  to both sides of (2.9) and using the preceding facts in order, we have that there exists  $c_3 > 1$  depending only on  $I$  such that

$$\mathcal{N}([\lambda X + \tau]_\rho \cap [\eta Y + \sigma]_\rho, \rho) \leq c_3 \mathcal{N}((X \times Y) \cap \Pi_{-\eta/\lambda}^{-1} B((\sigma - \tau)/\lambda, c_3 \rho), \rho/c_3).$$

## 2.5 | Additive transversality of sumsets in the reals

In this subsection, we use Theorem 2.18 to show that sets that are multiplicatively invariant with respect to multiplicatively independent bases are transverse in an additive combinatorial sense. The core ideas here appear in [40, Corollary 7.4], and we develop it in the context of the discrete Hausdorff dimension here.

The following lemma is a packing number analog of the useful fact that if the fibers of a map  $X \rightarrow Y$  between finite sets  $X$  and  $Y$  are uniformly bounded in cardinality, then the image of the map must be large.

**Lemma 2.20.** *Let  $\varphi : \mathbb{R}^d \rightarrow \mathbb{R}^k$ ,  $X \subseteq \mathbb{R}^d$  be bounded, and  $\rho > 0$ . If  $W > 0$  is such that for all  $x \in \mathbb{R}^k$ ,*

$$\mathcal{N}(X \cap \varphi^{-1}(B(x, 2\rho)), \rho) \leq W,$$

*then  $\mathcal{N}(\varphi(X), \rho) \geq \mathcal{N}(X, \rho) / W$ .*

*Proof.* Let  $X'$  be a  $\rho$ -separated subset of  $X$  of maximal cardinality so that  $|X'| = \mathcal{N}(X, \rho)$ . Since  $\varphi(X')$  is covered by  $\mathcal{N}(\varphi(X'), \rho)$ -many balls of radius  $2\rho$ , the set  $X'$  is covered by  $\mathcal{N}(\varphi(X'), \rho)$ -many preimages of balls of radius  $2\rho$  under  $\varphi$ . Thus, there exists  $x \in \mathbb{R}^k$  such that

$$\frac{|X'|}{\mathcal{N}(\varphi(X'), \rho)} \leq |X' \cap \varphi^{-1}(B(x, 2\rho))| \leq \mathcal{N}(X \cap \varphi^{-1}(B(x, 2\rho)), \rho) \leq W.$$

It follows that

$$\frac{\mathcal{N}(X, \rho)}{W} = \frac{|X'|}{W} \leq \mathcal{N}(\varphi(X'), \rho) \leq \mathcal{N}(\varphi(X), \rho),$$

as was to be shown.  $\square$ 

**Theorem 2.21.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $X, Y \subseteq [0, 1]$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Define  $\bar{\gamma} = \max(0, \dim_H X + \dim_H Y - 1)$ . For all compact  $I \subseteq \mathbb{R} \setminus \{0\}$ , all  $\varepsilon > 0$ , all  $0 \leq \gamma \leq 1$ , all sufficiently small  $\rho > 0$  (depending on  $X, Y, I, \varepsilon$ , and  $\gamma$ ), all compact, nonempty  $X' \subseteq X, Y' \subseteq Y$ , and all  $\lambda, \eta \in I$ ,*

$$\mathcal{N}(\lambda X' + \eta Y', \rho) \geq \frac{\mathcal{N}(X' \times Y', \rho)}{\rho^{-(\bar{\gamma}+\varepsilon)}}, \text{ and} \quad (2.10)$$

$$\mathcal{H}_{\geq \rho}^\gamma(\lambda X' + \eta Y') \gg_{I, \gamma, \varepsilon} \mathcal{H}_{\geq \rho}^{\gamma+\bar{\gamma}+\varepsilon}(X' \times Y'). \quad (2.11)$$

*Proof.* It suffices by dilating, appealing to Lemma 2.6, and absorbing asymptotic constants into the  $\rho^\varepsilon$  term to prove the following: for all compact  $I \subseteq \mathbb{R} \setminus \{0\}$ , all  $\varepsilon > 0$ , all  $0 \leq \gamma \leq 1$ , all sufficiently small  $\rho_0 > 0$  (depending on  $I, \varepsilon$ , and  $\gamma$ ), all compact, nonempty  $X' \subseteq X, Y' \subseteq Y$ , all  $t \in I$ , and all  $0 < \rho < \rho_0$ ,

$$\mathcal{N}(\Pi_t(X' \times Y'), \rho) \geq \frac{\mathcal{N}(X' \times Y', \rho)}{\rho^{-(\bar{\gamma}+\varepsilon)}}, \text{ and} \quad (2.12)$$

$$\mathcal{H}_{\geq \rho}^\gamma(\Pi_t(X' \times Y')) \gg \rho_0 \mathcal{H}_{\geq \rho}^{\gamma+\bar{\gamma}+\varepsilon}(X' \times Y'), \quad (2.13)$$

Let  $I \subseteq \mathbb{R} \setminus \{0\}$  be compact,  $\varepsilon > 0$ , and  $0 \leq \gamma \leq 1$ . It follows by Theorem 2.18 (with  $\varepsilon/2$  as  $\varepsilon$ ) that for all sufficiently small  $\rho > 0$ , all  $t \in I$ , and all  $x \in \mathbb{R}$ ,

$$\mathcal{N}((X \times Y) \cap \Pi_t^{-1}(B(x, 2\rho)), 2\rho) \leq (2\rho)^{-(\bar{\gamma}+\varepsilon/2)}.$$

Fix such a sufficiently small  $0 < \rho_0 < 1$ , and ensure also that it is small enough so that  $\rho_0^{-\varepsilon/2}$  is greater than the asymptotic constant appearing in Lemma 2.6 (with  $a = d = 2$ ). It follows that for all  $0 < \rho < \rho_0$ , all compact, nonempty  $X' \subseteq X$ ,  $Y' \subseteq Y$ , all  $t \in I$ , and all  $x \in \mathbb{R}$ ,

$$\mathcal{N}((X' \times Y') \cap \Pi_t^{-1}(B(x, 2\rho)), \rho) \leq \rho^{-(\bar{\gamma}+\varepsilon)}. \quad (2.14)$$

Now (2.12) follows immediately from Lemma 2.20 (with  $X' \times Y'$  as  $X$ ).

To show (2.13), let  $0 < \rho < \rho_0$  and  $X' \subseteq X$ ,  $Y' \subseteq Y$  be compact, nonempty. By Lemma 2.10, there exists a measure  $\nu$  supported on  $X' \times Y'$  with  $\|\nu\| \geq \mathcal{H}_{\geq \rho}^{\gamma+\bar{\gamma}+\varepsilon}(X' \times Y')$  and such that for all  $x \in \mathbb{R}^2$  and all  $\delta \geq \rho$ ,

$$\nu(B(x, \delta/2)) \leq c_1 \delta^{\gamma+\bar{\gamma}+\varepsilon}, \quad (2.15)$$

where  $c_1 > 1$  is an absolute constant. Using the fact that  $\text{supp } \nu \subseteq X' \times Y' \subseteq X \times Y$ , it follows from (2.14) that for all  $0 < \delta < \rho_0$ , all  $t \in I$ , and all  $x \in \mathbb{R}$ ,

$$\mathcal{N}(\text{supp } \nu \cap \Pi_t^{-1}(B(x, \delta/2)), \delta/4) \leq c_2 \delta^{-(\bar{\gamma}+\varepsilon)}, \quad (2.16)$$

where  $c_2 > 1$  is an absolute constant.

The inequality in (2.16) implies that as long as  $\delta < \rho_0$ , the part of the support of  $\nu$  contained in any tube  $\Pi_t^{-1}(B(x, \delta/2))$  can be covered by  $c_2 \delta^{-(\bar{\gamma}+\varepsilon)}$  many balls of diameter  $\delta$ . The inequality in (2.15) says that as long as  $\delta \geq \rho$ , each of those balls has  $\nu$ -measure at most  $c_1 \delta^{\gamma+\bar{\gamma}+\varepsilon}$ . Therefore, we have that for all  $\rho \leq \delta < \rho_0$ , all  $t \in I$ , and all  $x \in \mathbb{R}$ ,

$$\nu(\Pi_t^{-1}(B(x, \delta/2))) \leq c_1 \delta^{\gamma+\bar{\gamma}+\varepsilon} c_2 \delta^{-(\bar{\gamma}+\varepsilon)} = c_1 c_2 \delta^\gamma. \quad (2.17)$$

We aim now to deduce (2.13) from (2.17). Let  $0 < \rho < \rho_0$ , and let  $\cup_i B_i$  be a cover of  $\Pi_t(X' \times Y')$  by open balls of diameter at least  $\rho$ . If some ball  $B_i$  is such that  $\text{diam } B_i \geq \rho_0$ , then  $\sum_i (\text{diam } B_i)^\gamma \geq \rho_0^\gamma \geq \rho_0$ . Otherwise, all balls in the cover have diameter less than  $\rho_0$ , and it follows then from (2.17) that

$$c_1 c_2 \sum_i (\text{diam } B_i)^\gamma \geq \|\Pi_t \nu\| = \|\nu\| \geq \mathcal{H}_{\geq \rho}^{\gamma+\bar{\gamma}+\varepsilon}(X' \times Y').$$

In either case, we have that

$$\sum_i (\text{diam } B_i)^\gamma \geq \min \left( \rho_0, (c_1 c_2)^{-1} \mathcal{H}_{\geq \rho}^{\gamma+\bar{\gamma}+\varepsilon}(X' \times Y') \right) \geq \rho_0 (c_1 c_2)^{-1} \mathcal{H}_{\geq \rho}^{\gamma+\bar{\gamma}+\varepsilon}(X' \times Y'),$$

where the second inequality follows from the fact that both quantities in the minimum are at most 1. Since the cover was arbitrary, we conclude the inequality in (2.13).  $\square$ 

In the statement of the following corollary, it is useful to recall Lemma 2.12: all of the notions of dimension for  $X$ ,  $Y$ , and  $X \times Y$  coincide, and  $\text{dim}(X \times Y) = \dim X + \dim Y$ .

**Corollary 2.22.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $X, Y \subseteq [0, 1]$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. For all  $\dim \in \{\underline{\dim}_M, \overline{\dim}_M, \dim_H\}$ , for all compact subsets  $X' \subseteq X$  and  $Y' \subseteq Y$ , and for all  $\lambda, \eta \in \mathbb{R} \setminus \{0\}$ ,*

- • if  $\dim X + \dim Y \leq 1$ , then

$$\dim (\lambda X' + \eta Y') = \dim (X' \times Y'); \quad (2.18)$$

- • if  $\dim X + \dim Y > 1$ , then

$$\dim (\lambda X' + \eta Y') \geq \dim (X' \times Y') - \dim (X \times Y) + 1. \quad (2.19)$$

Note that Corollary 2.22 extends the theorem of Hochman and Shmerkin encapsulated by (1.9). Indeed, setting  $X' = X$  and  $Y' = Y$ , it follows from (2.18) and (2.19) that  $\dim (\lambda X + \eta Y) \geq \min(1, \dim(X \times Y))$ . Using the fact that  $(x, y) \mapsto \lambda x + \eta y$  is Lipschitz, the bounds in Lemma 2.7 immediately give the required upper bounds to yield equality in (1.9).

*Proof.* Define  $\bar{\gamma} = \max(0, \dim_H(X \times Y) - 1)$ , and let  $X' \subseteq X$  and  $Y' \subseteq Y$ . To show (2.18) and (2.19), it suffices to show

$$\dim (\lambda X' + \eta Y') \geq \dim (X' \times Y') - \bar{\gamma}. \quad (2.20)$$

Indeed, this is the lower bound in (2.19) and the upper bound derived from Lemma 2.7 combined with this lower bound gives the desired equality in (2.18).

Let  $\dim \in \{\underline{\dim}_M, \underline{\dim}_M, \dim_M, \dim_H\}$  and  $\lambda, \eta \in (0, \infty)$ . If  $\dim(X' \times Y') \leq \bar{\gamma}$ , the conclusion is immediate, so we can proceed under the assumption that  $\dim(X' \times Y') > \bar{\gamma}$ .

Let  $\varepsilon > 0$ , and let  $\gamma = \dim(X' \times Y') - \bar{\gamma} - 2\varepsilon$ . It follows from Theorem 2.21 that there exists a small  $\rho_0 > 0$  such that for all  $0 < \rho < \rho_0$ ,

$$\begin{aligned} \frac{\mathcal{N}(\lambda X' + \eta Y', \rho)}{\rho^{-\gamma}} &\geq \frac{\mathcal{N}(X' \times Y', \rho)}{\rho^{-(\gamma + \bar{\gamma} + \varepsilon)}}, \\ \mathcal{H}_{\geq \rho}^\gamma(\lambda X' + \eta Y') &\geq \rho_0 \mathcal{H}_{\geq \rho}^{\gamma + \bar{\gamma} + \varepsilon}(X' \times Y'). \end{aligned}$$

Consider the first inequality if  $\dim$  is the Minkowski dimension and the second inequality if  $\dim$  is the Hausdorff dimension. Because  $\gamma + \bar{\gamma} + \varepsilon = \dim(A' \times B') - \varepsilon$ , the limit infimum (if  $\dim$  is a lower dimension) or limit supremum (if  $\dim$  is an upper dimension) as  $N$  tends to infinity of the right hand side is positive. It follows that

$$\dim (\lambda X' + \eta Y') \geq \dim (X' \times Y') - \bar{\gamma} - \varepsilon.$$

The inequality in (2.20) now follows from the fact that  $\varepsilon > 0$  was arbitrary, concluding the proof.  $\square$ 

### 3 | DISCRETE FRACTAL GEOMETRY AND MULTIPLICATIVELY INVARIANT SUBSETS OF THE INTEGERS

In this section, we introduce the notation and terminology involved in the study of fractal geometry in the positive integers and develop the basic results concerning multiplicatively invariant subsets. To prove the results in this section and the transversality results in the next, we relate  $\times r$ -invariant subsets of the integers to symbolic subshifts on  $r$  symbols and to  $\times r$ -invariant subsets of  $[0,1]$ .

### 3.1 | Notions of dimension for subsets of integers

To measure the size of subsets of  $\mathbb{N}_0$ , we will make use of the (upper and lower) mass dimension and the (upper and lower) discrete Hausdorff dimension, which were introduced in Section 1.3, but which we recall for a more detailed discussion in this section. The upper and lower mass dimensions and the upper Hausdorff dimension are also treated systematically in [5]; we will state the properties we require from these quantities with the aim of making this presentation self-contained. These dimensions join a bevy of other natural notions of dimension for subsets of the integers, integer lattices, and more general discrete sets; see [4, 23, 28, 36, 37].

**Definition 3.1.** Let  $A \subseteq \mathbb{N}_0^d$  be nonempty.

- • The lower mass dimension of  $A$  is

$$\underline{\dim}_M A = \liminf_{N \rightarrow \infty} \frac{\log |A \cap [0, N)^d|}{\log N}.$$

The *upper mass dimension*,  $\overline{\dim}_M A$ , is defined analogously with a limit supremum in place of the limit infimum. If  $\underline{\dim}_M A = \overline{\dim}_M A$ , then this value is the *mass dimension* of  $A$ ,  $\dim_M A$ .

- • The lower discrete Hausdorff dimension of  $A$  is

$$\underline{\dim}_H A = \sup \left\{ \gamma \geq 0 \mid \liminf_{N \rightarrow \infty} \frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)^d)}{N^\gamma} > 0 \right\}.$$

The *upper discrete Hausdorff dimension*,  $\overline{\dim}_H A$ , is defined analogously with a limit supremum in place of the limit infimum. If  $\underline{\dim}_H A = \overline{\dim}_H A$ , then this value is the *discrete Hausdorff dimension* of  $A$ ,  $\dim_H A$ .

As the notation suggests, the mass and discrete Hausdorff dimensions are defined in analogy to the Minkowski and Hausdorff dimensions, respectively. The analogy becomes clearer on noting that

$$|A \cap [0, N)^d| = \mathcal{N} \left( \frac{A \cap [0, N)^d}{N}, N^{-1} \right), \quad (3.1)$$

$$\frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)^d)}{N^\gamma} = \mathcal{H}_{\geq N^{-1}}^\gamma \left( \frac{A \cap [0, N)^d}{N} \right), \quad (3.2)$$

so that the mass and discrete Hausdorff dimensions are capturing, in some sense, the Minkowski and Hausdorff dimensions of the sequence of sets  $N \mapsto A/N$  in the unit cube.

As a word of caution, note that our terminology does not match exactly with the terminology used in [5]. What we call the upper discrete Hausdorff dimension is called  $\dim_L$  in [5] (see Lemma 2.3 in that paper), while the discrete Hausdorff dimension defined in that work does not appear in our work. Our choice of terminology is motivated by the connections drawn in our work between the discrete and continuous notions of dimension.

1. (I) For all  $\dim \in \{\underline{\dim}_M, \overline{\dim}_M, \overline{\dim}_H, \overline{\dim}_H\}$ ,  $\dim A \in [0, d]$ .

(II) For all  $\dim \in \{\overline{\dim}_M, \overline{\dim}_M, \overline{\dim}_H, \overline{\dim}_H\}$ ,  $\dim A = \dim([\lambda A + \sigma])$ , where  $[\lambda A + \sigma] = \{[\lambda n + \sigma] \mid n \in A\}$ .  
 (III) For all  $\dim \in \{\overline{\dim}_M, \overline{\dim}_H\}$ ,  $\dim(A \cup B) = \max(\dim A, \dim B)$ .  
 (IV) For all  $r \in \mathbb{N}$ ,  $r \geq 2$ ,

$$\overline{\dim}_M A = \liminf_{N \rightarrow \infty} \frac{\log |A \cap [0, r^N)^d|}{N \log r},$$

and the analogous statement with  $\overline{\dim}_M$  in place of  $\overline{\dim}_M$  and limit supremum in place of limit infimum holds.

(V) For all  $r \in \mathbb{N}$ ,  $r \geq 2$ ,

$$\overline{\dim}_H A = \sup \left\{ \gamma \geq 0 \mid \liminf_{N \rightarrow \infty} \frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, r^N)^d)}{r^{\gamma N}} > 0 \right\},$$

and the analogous statement with  $\overline{\dim}_H$  in place of  $\overline{\dim}_H$  and limit supremum in place of limit infimum holds.

Note that the sets in Examples 3.4 (ii) below show that the statement in (III) does not hold for the lower mass and lower discrete Hausdorff dimensions.

*Proof.* The statements in (I) through (IV) follow from straightforward calculations that are left to the reader.

Both of the statements in (V) follow from (3.2) and the fact that for all  $\gamma \geq 0$  and all  $r^K \leq N \leq r^{K+1}$ ,

$$\frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, r^K)^d)}{r^{K\gamma}} \leq r^\gamma \frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)^d)}{N^\gamma} \leq r^{2\gamma} \frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, r^{K+1})^d)}{r^{(K+1)\gamma}}.$$

Indeed, this shows that the limit infimum (resp. limit supremum) of the sequence  $N \mapsto \mathcal{H}_{\geq 1}^\gamma(A \cap [0, r^N)) / r^{N\gamma}$  is nonzero if and only if the limit infimum (resp. limit supremum) of the sequence  $N \mapsto \mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)) / N^\gamma$  is nonzero.  $\square$ 

**Lemma 3.3.** For all  $A \subseteq \mathbb{N}_0^d$ ,

$$\overline{\dim}_H A \leq \overline{\dim}_M A \leq \overline{\dim}_M A,$$

$$\overline{\dim}_H A \leq \overline{\dim}_H A \leq \overline{\dim}_M A,$$

and no other comparisons are possible in general.

*Proof.* It is immediate from the definitions that  $\overline{\dim}_M A \leq \overline{\dim}_M A$  and  $\overline{\dim}_H A \leq \overline{\dim}_H A$ , and the set in Examples 3.4 (i) below shows that neither of these inequalities are, in general, equalities.

To see that  $\overline{\dim}_H A \leq \overline{\dim}_M A$  and that  $\overline{\dim}_H A \leq \overline{\dim}_M A$ , note that by covering  $A \cap [0, N)^d$  by  $|A \cap [0, N)^d|$  many balls of diameter 1 it follows that

$$\frac{\mathcal{H}_{\geq 1}^\gamma(A \cap [0, N)^d)}{N^\gamma} \leq \frac{|A \cap [0, N)^d|}{N^\gamma}.$$

If  $\gamma > \overline{\dim}_M A$  (resp.  $\gamma > \overline{\dim}_M A$ ), then the limit infimum (resp. limit supremum) of the right-hand side is zero, implying that  $\gamma \geq \overline{\dim}_H A$  (resp.  $\gamma \geq \overline{\dim}_H A$ ). It follows that  $\overline{\dim}_H A \leq \overline{\dim}_M A$  and  $\overline{\dim}_H A \leq \overline{\dim}_M A$ . The set in Examples 3.4 (iii) below shows that neither of these inequalities are, in general, equalities.

To see that no other comparisons are possible, it suffices to show that there can, in general, be no comparison between  $\overline{\dim}_H$  and  $\overline{\dim}_M$ . This is demonstrated by the sets in Examples 3.4 (i) and (iii) below.  $\square$ 

The following examples are meant to illustrate the extent to which the mass and discrete Hausdorff dimensions relate for subsets of  $\mathbb{N}_0$ . These examples do not feature the type of structures that we are concerned with in this work, so we leave some of the details to the reader.

Examples 3.4.

(i) Let  $(x_n)_{n=0}^{\infty} \subseteq \mathbb{N}_0$  be any sequence which satisfies  $\lim_{n \rightarrow \infty} \log(x_{n+1} - x_n) / \log x_{n+1} = 1$ , and define

$$A := \{0\} \cup \bigcup_{n=0}^{\infty} \{x_{2n}, x_{2n} + 1, \dots, x_{2n+1}\}.$$

It is easy to check that  $\overline{\dim}_M A = \overline{\dim}_H A = 0$  and that  $\overline{\dim}_M A = \overline{\dim}_H A = 1$ .

(ii) Let  $A$  be the set from (i). Put  $B = \{0\} \cup (\mathbb{N}_0 \setminus A)$ . Then  $\overline{\dim}_M B = \overline{\dim}_H B = 0$  while  $\overline{\dim}_M B = \overline{\dim}_H B = 1$ , and  $A + B = A \cup B = \mathbb{N}_0$ .  
 (iii) Define

$$A = \{0, \dots, 16\} \cup \bigcup_{n=2}^{\infty} \{2^n, \dots, 2^n + \lfloor 2^{n-n/\log n} \rfloor\}.$$

It is quick to check that the mass dimension of  $A$  exists and  $\overline{\dim}_M A = 1$ . On the other hand, by covering  $A$  with the intervals in its definition, it can be shown that the discrete Hausdorff dimension of  $A$  exists and  $\overline{\dim}_H A = 0$ .

We conclude this section by proving some basic upper and lower bounds on the dimension of product sets.

**Lemma 3.5.** For all nonempty  $A_1, \dots, A_d \subseteq \mathbb{N}_0$ ,

$$\overline{\dim}_M(A_1 \times \dots \times A_d) \leq \sum_{i=1}^d \overline{\dim}_M A_i, \tag{3.3}$$

$$\overline{\dim}_H(A_1 \times \dots \times A_d) \geq \sum_{i=1}^d \overline{\dim}_H A_i. \tag{3.4}$$

In particular, if  $\overline{\dim}_H A_i = \overline{\dim}_M A_i$  for each  $i \in \{1, \dots, d\}$ , then for all  $\overline{\dim} \in \{\overline{\dim}_M, \overline{\dim}_M, \overline{\dim}_H, \overline{\dim}_H\}$ ,

$$\overline{\dim}(A_1 \times \dots \times A_d) = \overline{\dim} A_1 + \dots + \overline{\dim} A_d.$$

*Proof.* The inequality in (3.3) is immediate from the definition of upper mass dimension. To prove the inequality in (3.4), define  $\gamma_i = \overline{\dim}_H A_i$  and  $\gamma = \sum_{i=1}^d \gamma_i$ . Define  $A = A_1 \times \dots \times A_d$ .

Let  $\varepsilon > 0$  and  $N \in \mathbb{N}$ . It follows by Lemma 2.10 that there exists a measure  $\mu_i$  supported on  $(A_i/N) \cap [0, 1)$  with  $\|\mu_i\| \geq \mathcal{H}_{\geq N^{-1}}^{\gamma_i - \varepsilon}((A_i/N) \cap [0, 1))$  and such that for all balls  $B$  of diameter at least  $N^{-1}$ ,  $\mu_i(B) \leq c \operatorname{diam}(B)^{\gamma_i - \varepsilon}$ .

Consider the product measure  $\mu = \mu_1 \times \dots \times \mu_d$ ; it is supported on the set  $A$  and has the property that for all balls  $B$  of diameter at least  $N^{-1}$ ,  $\mu(B) \leq c^d \operatorname{diam}(B)^{\gamma - d\varepsilon}$ . It follows by Lemma 2.9 and (3.2) that

$$\begin{aligned} \frac{\mathcal{H}_{\geq 1}^{\gamma - d\varepsilon}(A \cap [0, N)^d)}{N^{\gamma - d\varepsilon}} &= \mathcal{H}_{\geq N^{-1}}^{\gamma - d\varepsilon}\left(\frac{A}{N} \cap [0, 1)^d\right) \\ &\geq c^{-d} \prod_{i=1}^d \mathcal{H}_{\geq N^{-1}}^{\gamma_i - \varepsilon}((A_i/N) \cap [0, 1)) \\ &= c^{-d} \prod_{i=1}^d \frac{\mathcal{H}_{\geq 1}^{\gamma_i - \varepsilon}(A_i \cap [0, N))}{N^{\gamma_i - \varepsilon}}. \end{aligned}$$

By the definition of the lower discrete Hausdorff dimension, the limit infimum as  $N$  tends to infinity of the right-hand side of the previous inequality is positive, whereby  $\underline{\dim}_H A \geq \gamma - d\varepsilon$ . The conclusion of the lemma follows since  $\varepsilon > 0$  was arbitrary.  $\square$ 

### 3.2 | Dimension regularity of multiplicatively invariant sets

In this section, we prove that the mass and discrete Hausdorff dimensions of a multiplicatively invariant set (cf. Definition 1.5) exist and coincide. This is accomplished by adapting an argument of Furstenberg [14, Prop. III.1] from the continuous setting.

**Proposition 3.6.** *If  $A \subseteq \mathbb{N}_0$  is multiplicatively invariant (see Definition 1.5), then*

$$\underline{\dim}_H A = \overline{\dim}_H A = \underline{\dim}_M A = \overline{\dim}_M A.$$

*In particular, the mass and discrete Hausdorff dimensions of  $A$  exist and coincide.*

Before the proof, we introduce some notation that will be useful throughout this section and the following ones. Fix  $r \in \mathbb{N}$ ,  $r \geq 2$ , and denote by  $\Lambda_r$  the *alphabet*  $\{0, \dots, r-1\}$ . An element  $w \in \Lambda_r^\ell$  is a *word of length*  $|w| = \ell$ . The set of all *finite words* is  $\Lambda_r^* = \cup_{\ell=0}^{\infty} \Lambda_r^\ell$ , and the set of all *infinite words* is  $\Lambda_r^{\mathbb{N}_0}$ . The *empty word* is the sole element of the set  $\Lambda_r^0$ . The *concatenation* of the word  $w \in \Lambda_r^\ell$  with the word  $v \in \Lambda_r^k$  is denoted by juxtaposition: the word  $wv$  is an element of  $\Lambda_r^{\ell+k}$ . We write  $w^k$  for the word  $w$  concatenated with itself  $k$  many times. Finally, we write  $w = w_0 \dots w_{\ell-1}$  to indicate that the letters of  $w$  are  $w_0, \dots, w_{\ell-1} \in \Lambda_r$ , in that order.

For  $w = w_0 \dots w_{\ell-1} \in \Lambda_r^\ell$ , define an element in  $\mathbb{N}_0$  by

$$(w)_r := w_0 r^{\ell-1} + w_1 r^{\ell-2} + \dots + w_{\ell-2} r + w_{\ell-1}.$$

The function  $(\cdot)_r : \Lambda_r^* \rightarrow \mathbb{N}_0$  serves as the primary link between subsets of nonnegative integers and words. In the following subsection, we will use  $(\cdot)_r$  to connect  $\times r$ -invariant subsets of  $\mathbb{N}_0$  with symbolic subshifts. Note that  $(\cdot)_r$  is surjective, and is injective when restricted to  $\Lambda_r^\ell$  for some  $\ell \in \mathbb{N}_0$ .

As a final ingredient before the proof of Proposition 3.6, we give an equivalent characterization of the lower discrete Hausdorff dimension,  $\underline{\dim}_H$ .

**Lemma 3.7.** For all  $A \subseteq \mathbb{N}_0$ ,

$$\underline{\dim}_H A = \sup \left\{ \gamma \geq 0 \mid \liminf_{N \rightarrow \infty} \frac{\mathcal{H}_{\geq 1}^{\gamma,*}(A \cap [0, r^N))}{r^N \gamma} > 0 \right\},$$

where  $\mathcal{H}_{\geq 1}^{\gamma,*}(X)$  is defined to be

$$\min \left\{ \sum_{i \in I} r^{d_i \gamma} \mid X \subseteq \bigcup_{i \in I} \left( (w^{(i)} 0^{d_i})_r + [0, r^{d_i}) \right), w^{(i)} \in \Lambda_r^*, d_i \in \mathbb{N}_0 \right\}.$$

*Proof.* It suffices to show that for all finite  $X \subseteq \mathbb{N}_0$ ,  $\mathcal{H}_{\geq 1}^{\gamma,*}(X) \asymp \mathcal{H}_{\geq 1}^{\gamma}(X)$ , and then appeal to Lemma 3.2 (V). That  $\mathcal{H}_{\geq 1}^{\gamma,*}(X) \geq \mathcal{H}_{\geq 1}^{\gamma}(X)$  follows immediately from the definitions. To show that  $\mathcal{H}_{\geq 1}^{\gamma,*}(X) \ll \mathcal{H}_{\geq 1}^{\gamma}(X)$ , use the fact that any interval in  $\mathbb{N}_0$  of length  $\ell$  can be covered by at most two intervals of the form  $(w 0^d)_r + [0, r^d)$ , where  $d = \lceil \log_r \ell \rceil$ .  $\square$ 

*Proof of Proposition 3.6.* Suppose  $A \subseteq \mathbb{N}_0$  is  $\times r$ -invariant. Let  $\gamma > \underline{\dim}_H A$ . We will show that  $\limsup_{M \rightarrow \infty} |A \cap [0, r^M)| / r^{M\gamma} < \infty$ , from which it follows that  $\underline{\dim}_M A \leq \gamma$ . Since  $\gamma > \underline{\dim}_H A$  is arbitrary, it will follow that  $\underline{\dim}_M A \leq \underline{\dim}_H A$ . It will follow then from Lemma 3.3 that  $\underline{\dim}_H A = \underline{\dim}_H A = \underline{\dim}_M A = \underline{\dim}_M A$ , which will conclude the proof of the lemma.

According to Lemma 3.7, there exists  $N \in \mathbb{N}$  and a collection of intervals  $B_i = (w^{(i)} 0^{d_i})_r + [0, r^{d_i})$ ,  $i \in I$ , that cover  $A \cap [0, r^N)$  and for which  $\sum_{i \in I} r^{(d_i - N)\gamma} < 1$ . By prepending zeros onto each  $w^{(i)}$ , we may assume that  $|w^{(i)}| + d_i = N$ . Note that for all  $w \in \Lambda_r^N$ ,  $(w)_r \in B_i$  if and only if  $w = w^{(i)} w'$  for some  $w' \in \Lambda_r^{d_i}$ .

Let  $M \in \mathbb{N}$ ,  $M > N$ , and let  $n \in A \cap [0, r^M)$ . Write  $n = (w)_r$ , where  $w \in \Lambda_r^M$  (so that  $w$  may have leading zeroes). Since  $A$  is  $\mathfrak{R}_r$ -invariant,  $\mathfrak{R}_r^{M-N}(n) = (w_1 \cdots w_N)_r \in A \cap [0, r^N)$ . Since  $A \cap [0, r^N) \subseteq \cup_i B_i$ , there exists  $i_1 \in I$  such that  $(w_1 \cdots w_N)_r \in B_{i_1}$ . It follows that  $w = w^{(i_1)} w'$  for some  $w' \in \Lambda_r^{M-d_{i_1}}$ . Since  $A$  is  $\mathfrak{R}_r$ -invariant, applying  $\mathfrak{R}_r$  to  $n$  between 0 and  $|w^{(i_1)}|$ -many times (depending on how many initial zeroes there are in the word  $w^{(i_1)}$ ) to  $n$ , we see that  $(w')_r \in A$ . Repeating the argument with  $(w')_r \in A$ , there exists  $i_2 \in I$  such that  $w' = w^{(i_2)} w''$  for some  $w'' \in \Lambda_r^{M-d_{i_1}-d_{i_2}}$ . Repeating further, we see that there exist  $i_1, \dots, i_k \in I$  such that  $w = w^{(i_1)} \cdots w^{(i_k)} v$ , where  $v \in \Lambda_r^{<N}$ .

Using the factorization of words  $w \in \Lambda_r^M$  for which  $(w)_r \in A$  described in the previous paragraph and recalling that  $-|w^{(i)}| = d_i - N$ , we see that

$$\begin{aligned} \frac{|A \cap [0, 2^M)|}{r^{M\gamma}} &= \sum_{w \in \Lambda_r^M : (w)_r \in A} r^{-|w|\gamma} \\ &\leq \left( \sum_{v \in \Lambda_r^{<N}} r^{-|v|\gamma} \right) \left( 1 + \sum_{i_1 \in I} r^{(d_{i_1} - N)\gamma} + \sum_{i_1, i_2 \in I} r^{(d_{i_1} - N + d_{i_2} - N)\gamma} + \dots \right) \\ &= \left( \sum_{v \in \Lambda_r^{<N}} r^{-|v|\gamma} \right) \left( 1 - \sum_{i \in I} r^{(d_i - N)\gamma} \right)^{-1}. \end{aligned}$$

Since the final quantity is finite and independent of  $M$ , and since  $M > N$  was arbitrary, it follows that  $\limsup_{M \rightarrow \infty} |A \cap [0, r^M]| / r^{M\gamma} < \infty$ , as was to be shown.  $\square$ 

**Corollary 3.8.** *If  $A_1, \dots, A_d \subseteq \mathbb{N}_0$  are multiplicatively invariant (with respect to any bases), then for all  $\dim \in \{\dim_M, \dim_M, \dim_H, \dim_H\}$ ,*

$$\dim(A_1 \times \dots \times A_d) = \dim A_1 + \dots + \dim A_d.$$

*Proof.* This follows immediately by combining Lemma 3.5 and Proposition 3.6.  $\square$ 

### 3.3 | Connections to symbolic dynamics

Throughout this subsection, we use  $\sigma$  to denote the left shift on  $\Lambda_r^{\mathbb{N}_0}$ , which is defined by

$$\sigma : (w_n)_{n \in \mathbb{N}_0} \mapsto (w_{n+1})_{n \in \mathbb{N}_0}.$$

We endow  $\Lambda_r$  with the discrete topology and  $\Lambda_r^{\mathbb{N}_0}$  with the product (or Tychonoff) topology. In the context of symbolic dynamics, any closed subset of  $\Lambda_r^{\mathbb{N}_0}$  satisfying  $\sigma(\Sigma) \subseteq \Sigma$  is called a *subshift*. The *language set* associated to a subshift  $\Sigma$  is the set of all the finite words, including the empty word, appearing in the elements of  $\Sigma$ , that is,

$$\mathcal{L}(\Sigma) = \{w_0 \dots w_{\ell-1} \mid w = w_0 w_1 \dots \in \Sigma, \ell \in \mathbb{N}_0\}.$$

The language set of any subshift can be naturally embedded into the integers in two ways, giving rise to the following definition.

**Definition 3.9.** The  $r$ -language sets associated to a subshift  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  are the sets  $A_\Sigma, B_\Sigma \subseteq \mathbb{N}_0$  defined by

$$\begin{aligned} A_\Sigma &= \left\{ (w_0 \dots w_{\ell-1})_r = w_0 r^{\ell-1} + w_1 r^{\ell-2} + \dots + w_{\ell-2} r + w_{\ell-1} \mid w_0 \dots w_{\ell-1} \in \mathcal{L}(\Sigma) \right\}, \\ B_\Sigma &= \left\{ (w_{\ell-1} \dots w_0)_r = w_{\ell-1} r^{\ell-1} + w_{\ell-2} r^{\ell-2} + \dots + w_1 r + w_0 \mid w_0 \dots w_{\ell-1} \in \mathcal{L}(\Sigma) \right\}, \end{aligned}$$

where  $(w)_r = 0$  when  $w$  is the empty word.

The following proposition uses  $r$ -language sets to relate  $\times r$ -invariant sets with subshifts of  $\Lambda_r^{\mathbb{N}_0}$ . It is a generalization of some of the results in [28, Section 3], where subsets of integers arising from shifts of finite type are defined and studied.

**Proposition 3.10.** *The  $r$ -language sets  $A_\Sigma, B_\Sigma \subseteq \mathbb{N}_0$  corresponding to any nonempty subshift  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  are  $\times r$ -invariant sets, and have discrete mass and Hausdorff dimensions equal to the normalized topological entropy of the symbolic subshift  $(\Sigma, \sigma)$ , that is,*

$$\dim_H A_\Sigma = \dim_M A_\Sigma = \dim_H B_\Sigma = \dim_M B_\Sigma = \frac{h_{\text{top}}(\Sigma, \sigma)}{\log r}. \quad (3.5)$$

Moreover, for any  $\times r$ -invariant set  $B \subseteq \mathbb{N}_0$ , there exists a subshift  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  such that  $B$  coincides with the  $r$ -language set  $B_\Sigma$  associated to  $\Sigma$ .

*Remark 3.11.* The second part of Proposition 3.10 does not hold with  $A_\Sigma$  in place of  $B_\Sigma$  in general. As an example, let  $k \in \mathbb{N}$  and put  $B := \{0, 1, 2, \dots, k\} \subseteq \mathbb{N}_0$ . It is clear that for any  $r \geq 2$ , the set  $B$  is a  $\times r$ -invariant set. However, note that for any subshift  $\Sigma$ , the set  $A_\Sigma$  is either  $\{0\}$  or infinite, so we cannot have that  $A_\Sigma = B$ .

Proposition 3.10 shows that  $r$ -language sets (1) provide us with a natural way of producing examples of  $\times r$ -invariant subsets of the nonnegative integers; and (2) allow us to employ tools and techniques from symbolic dynamics to study  $\times r$ -invariant sets. Before the proof, we give some examples of  $\times r$ -invariant subsets of  $\mathbb{N}_0$  arising this way.

Examples 3.12. In each of the examples below, the language of the subshift  $\Sigma$  used to generate the  $r$ -language set  $A_\Sigma$  is invariant under reversing words. Therefore, in each example,  $B_\Sigma = A_\Sigma$ .

- • The classical *golden mean shift* is the subshift of  $\{0, 1\}^{\mathbb{N}_0}$  consisting of all binary sequences with no two consecutive 1's. This leads to a natural example of a  $\times 2$ -invariant set  $A_{\text{golden}} \subseteq \mathbb{N}_0$  consisting of all integers whose binary digit expansion does not contain two consecutive 1's. Since the topological entropy of the golden mean shift is known the equal  $\log((1 + \sqrt{5})/2)$  (cf. [29, Example 4.1.4]), it follows from Proposition 3.10 that the dimension of  $A_{\text{golden}}$  equals  $\log((1 + \sqrt{5})/2) / \log 2$ . Integer sets corresponding to the broader class of subshifts of finite type were also considered by Lima and Moreira in [28].
- • The *even shift* is the subshift of  $\{0, 1\}^{\mathbb{N}_0}$  consisting of all binary sequences so that between any two 1's there are an even number of 0's. The corresponding  $\times 2$ -invariant set  $A_{\text{even}} \subseteq \mathbb{N}_0$  consists of all integers whose binary digit expansion has an even number of 0's between any two 1's. Since the topological entropy of the golden mean shift coincides with the topological entropy of the even shift (cf. [29, Example 4.1.6]), we conclude that  $A_{\text{even}}$  and  $A_{\text{golden}}$  have the same dimension.
- • The *prime gap shift* is the subshift of  $\{0, 1\}^{\mathbb{N}_0}$  consisting of all binary sequences such that there is a prime number of 0's between any two 1's. This corresponds to the  $\times 2$ -invariant set  $A_{\text{prime}} \subseteq \mathbb{N}_0$  of all those numbers written in binary in which there is a prime number of 0's between any two 1's. For example, the first 17 elements of  $A_{\text{prime}}$  are: 0, 1, 2, 4, 8, 9, 16, 17, 18, 32, 34, 36, 64, 65, 68, 72, 73. The entropy of the prime gap shift is approximately 0.30293, (cf. [29, Exercise 4.3.7]) which implies that the dimension of  $A_{\text{prime}}$  is approximately 0.437.

*Proof of Proposition 3.10.* Let  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  be a subshift, and let  $A_\Sigma$  and  $B_\Sigma$  be the associated  $r$ -language sets. We begin with the proof that the set  $A_\Sigma$  is  $\times r$ -invariant. Note first that  $0 \in A_\Sigma$  because the empty word is in  $\mathcal{L}(\Sigma)$ . Let  $n \in A_\Sigma$ ,  $n \geq 1$ . Because  $\Sigma$  is shift-invariant, there exists a word  $w = w_0 \cdots w_{\ell-1} \in \mathcal{L}(\Sigma)$  such that  $w_0 \neq 0$  and  $(w)_r = n$ . We see that

$$\mathfrak{R}_r(n) = (w_0 \cdots w_{\ell-2})_r \quad \text{and} \quad \mathfrak{L}_r(n) = (w_1 \cdots w_{\ell-1})_r.$$

Since  $\mathcal{L}(\Sigma)$  is closed under prefixes,  $\mathfrak{R}_r(n) \in A_\Sigma$ , and since  $\Sigma$  is shift-invariant,  $\mathfrak{L}_r(n) \in A_\Sigma$ . This shows that  $A_\Sigma$  is  $\times r$ -invariant. The proof that  $B_\Sigma$  is  $\times r$ -invariant is identical, only with the order of letters reversed.

Next we will show (3.5). Since  $A_\Sigma$  and  $B_\Sigma$  are  $\times r$ -invariant, it follows from Proposition 3.6 that  $\dim_H A_\Sigma = \dim_M A_\Sigma$  and  $\dim_H B_\Sigma = \dim_M B_\Sigma$ . Therefore, it suffices to verify that  $\dim_M A_\Sigma = \dim_M B_\Sigma = h_{\text{top}}(\Sigma, T) / \log r$ .

Let  $\mathcal{L}_\ell(\Sigma)$  denote the set of words of length  $\ell$  appearing in the language set  $\mathcal{L}(\Sigma)$ , that is,

$$\mathcal{L}_\ell(\Sigma) := \{w_0 w_1 \cdots w_{\ell-1} \mid w = w_0 w_1 \cdots \in \Sigma\}.$$

It is well known (see, e.g., [42, Theorem 7.13 (i)]) that the topological entropy of  $(\Sigma, \sigma)$  is given by

$$h_{\text{top}}(\Sigma, \sigma) = \lim_{\ell \rightarrow \infty} \frac{1}{\ell} \log |\mathcal{L}_\ell(\Sigma)|, \quad (3.6)$$

where the limit as  $\ell \rightarrow \infty$  on the right-hand side is known to exist. We claim that for all  $\ell \in \mathbb{N}_0$ ,

$$|\mathcal{L}_\ell(\Sigma)| \leq |A_\Sigma \cap [0, r^\ell)| \leq \left| \bigcup_{k=0}^\ell \mathcal{L}_k(\Sigma) \right|. \quad (3.7)$$

Indeed, the first inequality follows immediately from the fact that  $(\cdot)_r : \Lambda_r^\ell \rightarrow [0, r^\ell)$  is injective. For the second inequality, associate to each  $n \in A_\Sigma \cap [0, r^\ell)$  a word  $w \in \mathcal{L}(\Sigma)$  such that  $w_0 \neq 0$  and  $(w)_r = n$ . Since  $n < r^\ell$ ,  $|w| \leq \ell$ . The second inequality follows then from the fact that the association just described is bijective.

Using the fact that the limit in (3.6) exists, it is a short exercise to show that  $\lim_{\ell \rightarrow \infty} \log |\cup_{k=0}^\ell \mathcal{L}_k(\Sigma)| / \ell$  exists and is equal to  $h_{\text{top}}(\Sigma, \sigma)$ . It follows from the inequalities in (3.7) that  $\dim_M A_\Sigma = h_{\text{top}}(\Sigma, T) / \log r$ . The same argument shows that similarly  $\dim_M B_\Sigma = h_{\text{top}}(\Sigma, T) / \log r$ , verifying the equality in (3.5).

Finally, suppose  $B \subseteq \mathbb{N}_0$  is a  $\times r$ -invariant set. We will prove that there exists a subshift  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  for which  $B_\Sigma = B$ . Let  $\Sigma^{(\ell)}$  denote the set of all infinite words  $w_0 w_1 \cdots \in \Lambda_r^{\mathbb{N}_0}$  for which  $(w_{\ell-1} \cdots w_0)_r \in B$ , and define

$$\Sigma := \bigcap_{\ell \in \mathbb{N}} \Sigma^{(\ell-1)}. \quad (3.8)$$

Being an intersection of closed sets,  $\Sigma$  is closed. From  $\mathfrak{R}_r(B) \subseteq B$ , it follows that  $\sigma(\Sigma^{(\ell)}) \subseteq \Sigma^{(\ell)}$ , whereby  $\sigma(\Sigma) \subseteq \Sigma$ . This proves that  $(\Sigma, \sigma)$  is a subshift. From the construction, it is clear that  $B_\Sigma \subseteq B$ .

On the other hand, if  $(w_{\ell-1} \cdots w_0)_r \in B$ , then the infinite word  $w_0 \cdots w_{\ell-1} 00 \cdots \in \Sigma$ . It follows that  $(w_{\ell-1} \cdots w_0)_r \in B_\Sigma$ , showing that  $B = B_\Sigma$ .  $\square$ 

We note that the identification of  $\times r$ -invariant subsets of  $\mathbb{N}_0$  and subshifts of  $\Lambda_r^{\mathbb{N}_0}$  given by Proposition 3.10 is not bijective. The subshift  $\Sigma$  defined in (3.8) can be shown to be the largest such that  $B_\Sigma = B$ , but, in general, there can be infinitely many distinct subshifts  $\Sigma'$  such that  $B_{\Sigma'} = B$ .

As a corollary to Proposition 3.10, we obtain the following result, which plays an important role in most of our main results.

**Corollary 3.13.** *For any  $\times r$ -invariant  $A \subseteq \mathbb{N}_0$ , the set*

$$A' := \bigcap_{k \in \mathbb{N}_0} \bigcap_{\ell \in \mathbb{N}_0} \mathfrak{R}_r^k \mathfrak{Q}_r^\ell(A)$$

satisfies  $\mathfrak{R}_r(A') = \mathfrak{L}_r(A') = A'$  (in particular,  $A'$  is  $\times r$ -invariant) and  $\dim_H A' = \dim_M A' = \dim_M A$ .

*Proof.* Note that  $A'$  is the largest subset of  $A$  satisfying  $\mathfrak{R}_r(A') = \mathfrak{L}_r(A') = A'$ ; in particular, it is  $\times r$ -invariant. Therefore, to prove  $\dim_M A' = \dim_M A$ , it suffices to find a subset  $A'' \subseteq A$  satisfying  $\mathfrak{R}_r(A'') = \mathfrak{L}_r(A'') = A''$  and  $\dim_M A'' = \dim_M A$ . Appealing to Proposition 3.6, this would also prove that  $\dim_H A' = \dim_M A$ . If  $\dim_M A = 0$ , then there is nothing to show, so let us proceed under the assumption that  $\dim_M A > 0$ .

According to Proposition 3.10, we can find a subshift  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  such that  $A$  coincides with the  $r$ -language set  $B_\Sigma$  associated to  $\Sigma$ . Let  $\mu$  be an ergodic  $\sigma$ -invariant Borel probability measure on  $\Sigma$  of maximal entropy (the existence of such a measure follows from, e.g., [42, Theorem 8.2 + Theorem 8.7 (v)]). Let  $\Sigma''$  denote the support of  $\mu$ , and observe that  $(\Sigma'', \sigma)$  is a subshift of  $(\Sigma, \sigma)$  with  $h_{\text{top}}(\Sigma, \sigma) = h_{\text{top}}(\Sigma'', \sigma)$ . Moreover, since  $\mu$  is ergodic, almost every point in  $\Sigma''$  has a dense orbit (by Birkhoff's ergodic theorem) and almost every point is recurrent (by Poincaré's recurrence theorem). Therefore, there exists a point  $x \in \Sigma''$  that visits every nonempty open set in  $\Sigma''$  infinitely often.

Let  $A'' \subseteq \mathbb{N}_0$  be the  $r$ -language set associated to  $\Sigma''$ , that is,  $A'' = B_{\Sigma''}$ . Since  $\Sigma'' \subseteq \Sigma$ , we have  $A'' \subseteq A$ . Also, by Proposition 3.10,  $\dim_M A = h_{\text{top}}(\Sigma, \sigma)/\log r$ ,  $\dim_M A'' = h_{\text{top}}(\Sigma'', \sigma)/\log r$ , and  $h_{\text{top}}(\Sigma, \sigma) = h_{\text{top}}(\Sigma'', \sigma)$ , which implies  $\dim_M A = \dim_M A''$ . All that remains to be shown is that  $\mathfrak{R}_r(A'') = \mathfrak{L}_r(A'') = A''$ .

Since  $A''$  is an  $r$ -language set, it is  $\times r$ -invariant, so we already have the inclusions

$$\mathfrak{R}_r(A'') \subseteq A'' \quad \text{and} \quad \mathfrak{L}_r(A'') \subseteq A''.$$

To prove the reverse inclusions, let  $n \in A''$ , and let  $w_0 \cdots w_{\ell-1} \in \mathcal{L}(\Sigma'')$  be such that  $n = (w_{\ell-1} \cdots w_0)_r \in A''$ . Since the point  $x$  visits every open set of  $\Sigma''$  infinitely often, the word  $w_0 \cdots w_{\ell-1}$  appears in  $x$  infinitely often. This implies that  $x$  cannot be equal to  $w_0 \cdots w_{\ell-1} 0^\infty$ , and so, there exists a nonzero letter  $u \in \Lambda_r$  and some  $k \in \mathbb{N}_0$  such that the word  $w_0 \cdots w_{\ell-1} 0^k u$  appears in  $x$  and hence in  $\mathcal{L}(\Sigma'')$ . Now  $(u 0^k w_{\ell-1} \cdots w_0)_r \in A''$  and  $\mathfrak{L}_r(u 0^k w_{\ell-1} \cdots w_0)_r = (w_{\ell-1} \cdots w_0)_r = n$ , showing that  $A'' \subseteq \mathfrak{L}_r(A'')$ .

Invoking again the fact that the word  $w_0 \cdots w_{\ell-1}$  appears infinitely often in  $x$ , there must exist a letter  $v \in \Lambda_r$  such that the word  $v w_0 \cdots w_{\ell-1}$  appears in  $x$  and hence belongs to  $\mathcal{L}(\Sigma'')$ . Now  $(w_{\ell-1} \cdots w_0 v)_r \in A''$  and  $\mathfrak{R}_r(w_{\ell-1} \cdots w_0 v)_r = n$ , showing that  $A'' \subseteq \mathfrak{R}_r(A'')$ .  $\square$ 

A well-known fact from geometric measure theory states that if  $X \subseteq [0, 1]$  is multiplicatively invariant and has Hausdorff dimension 1, then  $X = [0, 1]$  (see [15, discussion after Conjecture 2]). The following corollary of Proposition 3.10 offers a discrete analog of this result and may be of independent interest.

**Corollary 3.14.** *If  $A \subseteq \mathbb{N}_0$  is multiplicatively invariant and  $\overline{\dim_M A} = 1$ , then  $A = \mathbb{N}_0$ .*

*Proof.* Suppose  $A$  is  $\times r$ -invariant with  $\overline{\dim_M A} = 1$ . It follows from Proposition 3.6 that  $\dim_M A = 1$ . In view of Proposition 3.10, there exists a subshift  $\Sigma \subseteq \Lambda_r^{\mathbb{N}_0}$  such that  $A = B_\Sigma$  and  $h_{\text{top}}(\Sigma, \sigma) = \log r$ . However, the only subshift of  $\Lambda_r^{\mathbb{N}_0}$  with full entropy is the full shift. Hence,  $\Sigma = \Lambda_r^{\mathbb{N}_0}$ , which implies  $A = B_\Sigma = \mathbb{N}_0$ .  $\square$ 

### 3.4 | Connections to fractal geometry of the reals

The purpose of this subsection is to establish a connection between  $\times r$ -invariant subsets of the nonnegative integers and  $\times r$ -invariant subsets of  $[0,1]$ . Recall that  $X \subseteq [0,1]$  is called  $\times r$ -invariant if it is closed and  $T_r X \subseteq X$ , where  $T_r : x \mapsto rx \bmod 1$ .

First, we remark that every  $\times r$ -invariant subset of  $[0,1]$  can be “lifted” to a  $\times r$ -invariant subset of  $\mathbb{N}_0$ . Indeed, if  $X \subseteq [0,1]$  is  $\times r$ -invariant, then one can show that the set

$$\{ |r^k x| \mid x \in X, k \in \mathbb{N}_0 \}$$

is  $\times r$ -invariant. We will not make use of this fact, so we leave the details to the interested reader. Of more importance to us is the converse direction, stated in the following proposition. Recall from Section 2.1 the definition of Hausdorff distance.

**Proposition 3.15.** *For any  $\times r$ -invariant set  $A \subseteq \mathbb{N}_0$ , the sequence  $X_k := (A \cap [0, r^k))/r^k$  converges with respect to the Hausdorff metric  $d_H$  as  $k \rightarrow \infty$  to a  $\times r$ -invariant set  $X \subseteq [0,1]$  satisfying  $\dim_M X = \dim_M A$ .*

We remark that by Lemma 2.12 and Proposition 3.6, the Minkowski and Hausdorff dimensions of multiplicatively invariant sets in  $\mathbb{N}_0$  and  $[0,1]$  coincide. Thus, either dimension can be used in the conclusion of Proposition 3.15. For the proof of the proposition, we will need two technical lemmas.

**Lemma 3.16.** *Let  $A \subseteq \mathbb{N}_0$ , and define  $X_k := (A \cap [0, r^k))/r^k$ .*

- (I) *If  $\mathfrak{R}_r(A) \subseteq A$ , then for any  $k, l \in \mathbb{N}$  with  $l \geq k$ , we have  $X_l \subseteq [X_k]_{r^{-k}}$ .*
- (II) *If  $\mathfrak{R}_r(A) \supseteq A$ , then for any  $k, l \in \mathbb{N}$  with  $l \geq k$ , we have  $X_k \subseteq [X_l]_{r^{-k}}$ .*

*In particular, if  $\mathfrak{R}_r(A) = A$ , then for all  $l \geq k$ , we have  $d_H(X_l, X_k) \leq r^{-k}$ .*

*Proof.* It is helpful to note first that for all  $n, l, k \in \mathbb{N}$  with  $l \geq k$ ,

$$\left| \frac{n}{r^l} - \frac{\mathfrak{R}_r^{l-k}(n)}{r^k} \right| \leq \frac{1}{r^k}. \quad (3.9)$$

This inequality follows easily from the fact that  $\mathfrak{R}_r^{l-k}(n) = \lfloor n/r^{l-k} \rfloor$ . For the proof of part (I), let  $y \in X_l$  and write  $y = m/r^l$  for some  $m \in A$ . Note that  $\tilde{m} := \mathfrak{R}_r^{l-k}(m)$  belongs to  $A \cap [0, r^k)$  because  $\mathfrak{R}_r(A) \subseteq A$ . Then, setting  $\tilde{y} := \tilde{m}/r^k$ , we see that  $\tilde{y} \in X_k$  and, by (3.9),  $d(y, \tilde{y}) \leq r^{-k}$ . This proves  $X_l \subseteq [X_k]_{r^{-k}}$ .

Next, we prove part (II). For any  $x \in X_k$ , we can find  $n \in A \cap [0, r^k)$  such that  $x = n/r^k$ . Since  $A \subseteq \mathfrak{R}_r^{l-k}(A)$ , there exists  $\tilde{n} \in A \cap [0, r^l)$  such that

$$\mathfrak{R}_r^{l-k}(\tilde{n}) = n.$$

Now  $\tilde{x} := \tilde{n}/r^l$  belongs to  $X_l$  and it follows from (3.9) that  $d(x, \tilde{x}) \leq r^{-k}$ . This proves  $X_k \subseteq [X_l]_{r^{-k}}$ .  $\square$ 

**Lemma 3.17.** *Suppose  $A \subseteq \mathbb{N}_0$  satisfies  $\mathfrak{R}_r(A) \subseteq A$ , and define  $A' := \bigcap_{k \in \mathbb{N}} \mathfrak{R}_r^k(A)$ . Also, set  $X_k := (A \cap [0, r^k))/r^k$  and  $X'_k := (A' \cap [0, r^k))/r^k$ . Then  $\lim_{k \rightarrow \infty} d_H(X_k, X'_k) = 0$ .*

*Proof.* Let  $\varepsilon > 0$ , and let  $m \in \mathbb{N}$  such that  $2r^{-m} < \varepsilon$ . Since  $\mathfrak{R}_r(A) \subseteq A$ , we have

$$A \cap [0, r^m) \supseteq \mathfrak{R}_r(A) \cap [0, r^m) \supseteq \mathfrak{R}_r^2(A) \cap [0, r^m) \supseteq \mathfrak{R}_r^3(A) \cap [0, r^m) \supseteq \dots$$

In particular, the sequence  $k \mapsto \mathfrak{R}_r^k(A) \cap [0, r^m)$  eventually stabilizes, which happens exactly when  $\mathfrak{R}_r^k(A) \cap [0, r^m) = A' \cap [0, r^m)$ . It follows from (3.9) that

$$X_k \subset \left[ \frac{\mathfrak{R}_r^{k-m}(A) \cap [0, r^m)}{r^m} \right]_{r^{-m}}.$$

Therefore, for large enough  $k$ ,  $X_k \subset [X'_m]_{r^{-m}}$ . On the other hand, it is clear that  $X'_k \subset X_k$ . Finally, since from Lemma 3.16, we have that  $d_H(X'_k, X'_m) < r^{-m}$ , we conclude that  $X'_k \subset X_k \subset [X'_m]_{r^{-k}} \subset [X'_k]_{2r^{-m}}$ , when it follows that  $d_H(X_k, X'_k) < \varepsilon$ .  $\square$ 

*Proof of Proposition 3.15.* Define  $A' := \bigcap_{k \in \mathbb{N}_0} \mathfrak{R}_r^k(A)$  and  $X'_k := (A' \cap [0, r^k))/r^k$ . In view of Lemma 3.17, the sequence  $k \mapsto X_k$  converges with respect to the Hausdorff metric if and only if the sequence  $k \mapsto X'_k$  converges. Since  $A' = \mathfrak{R}_r(A')$ , it follows from Lemma 3.16 that

$$d_H(X'_k, X'_l) \leq r^{-k}, \quad \text{for all } k, l \in \mathbb{N} \text{ with } l \geq k.$$

This implies that  $k \mapsto X'_k$  is a Cauchy sequence, and hence, it is convergent (recall that by the Blaschke selection theorem, the set of all nonempty, compact subsets of  $[0, 1]$  equipped with the Hausdorff distance, is a complete metric space). Let  $X' = \lim_{k \rightarrow \infty} X'_k$ , and note that  $X' \subseteq X$ .

Next, let us show that  $X$  is  $\times r$ -invariant. Since  $\mathfrak{L}_r(A) \subseteq A$ , a simple computation shows  $T_r(X_k) \subseteq X_{k-1}$ . Therefore, using  $X = \lim_{k \rightarrow \infty} X_k$  and the fact that  $T_r$  is continuous on  $[0, 1) \setminus \{0, \frac{1}{r}, \dots, \frac{r-1}{r}\}$ , we get that for any closed set  $C \subseteq [0, 1) \setminus \{0, \frac{1}{r}, \dots, \frac{r-1}{r}\}$ ,

$$\begin{aligned} T_r(X \cap C) &= T_r\left(\lim_{k \rightarrow \infty} (X_k \cap C)\right) \\ &= \lim_{k \rightarrow \infty} T_r(X_k \cap C) \\ &\subseteq \lim_{k \rightarrow \infty} T_r(X_k) \\ &\subseteq \lim_{k \rightarrow \infty} X_{k-1} \\ &= X. \end{aligned}$$

It follows that  $T_r(X \setminus \{0, \frac{1}{r}, \dots, \frac{r-1}{r}\}) \subseteq X$ . Since  $0 \in X$ , we obtain  $T(\{0, \frac{1}{r}, \dots, \frac{r-1}{r}\}) \subseteq X$ , and hence,  $T_r(X) \subseteq X$ , as desired.

Finally, we must show  $\dim_M X = \dim_M A$ . As guaranteed by Corollary 3.13,  $\dim_M A = \dim_M A'$ . By combining part (I) of Lemma 3.16 with Lemma 2.5, we see that

$$\begin{aligned} 0 \leq \liminf_{k \rightarrow \infty} \left( \frac{\log \mathcal{N}(X_k, r^{-k})}{k \log r} - \frac{\log \mathcal{N}(X, r^{-k})}{k \log r} \right) \\ = \dim_M A - \limsup_{k \rightarrow \infty} \frac{\log \mathcal{N}(X, r^{-k})}{k \log r}, \end{aligned} \tag{3.10}$$

where the equality follows from the fact that  $\dim_M A = \lim_{k \rightarrow \infty} \frac{1}{k \log r} \log \mathcal{N}(X_k, r^{-k})$  (cf. Equation (3.1)). On the other hand, using part (II) of Lemma 3.16, Lemma 2.5, and the fact that  $\dim_M A' = \lim_{k \rightarrow \infty} \frac{1}{k \log r} \log \mathcal{N}(X'_k, r^{-k})$ , we see

$$\begin{aligned} 0 &\leq \liminf_{k \rightarrow \infty} \left( \frac{\log \mathcal{N}(X', r^{-k})}{k \log r} - \frac{\log \mathcal{N}(X'_k, r^{-k})}{k \log r} \right) \\ &= \liminf_{k \rightarrow \infty} \frac{\log \mathcal{N}(X', r^{-k})}{k \log r} - \dim_M A'. \end{aligned} \tag{3.11}$$

Combining (3.10) and (3.11) with the fact that  $X' \subseteq X$ , we see

$$\dim_M A' \leq \liminf_{k \rightarrow \infty} \frac{\log \mathcal{N}(X', r^{-k})}{k \log r} \leq \limsup_{k \rightarrow \infty} \frac{\log \mathcal{N}(X, r^{-k})}{k \log r} \leq \dim_M A.$$

Since  $\dim_M A = \dim_M A'$  and  $X' \subseteq X$ , we conclude that  $\dim_M X$  exists and is equal to  $\dim_M A$ .  $\square$ 

## 4 | TRANSVERSALITY BETWEEN MULTIPLICATIVELY INVARIANT SUBSETS OF THE INTEGERS

In this section, we prove our main results, Theorems A–D. As in the other sections, the positive integers  $r$  and  $s$  are fixed, and the implicit constants appearing in asymptotic notation may depend on  $r$  and  $s$  without further indication.

### 4.1 | Sets that are simultaneously multiplicatively invariant

In this subsection, we give a proof of Theorem A. We follow the notation and terminology established in Section 3.2. We say that a nonnegative integer  $n$  begins with the word  $w$  in base  $s$  if there exists  $d \in \mathbb{N}_0$  and  $n_0 \in [0, s^d)$  such that

$$n = (w)_s s^d + n_0. \tag{4.1}$$

If  $w = w_0 \cdots w_{\ell-1}$  and  $w_0 \neq 0$ , this means that the  $\ell$  most significant digits in the base- $s$  expansion of  $n$  are  $w_0, w_1, \dots, w_{\ell-1}$ , in order.

**Lemma 4.1.** *For all  $w \in \Lambda_s^\ell$ , there is an arc  $I_w \subseteq [0, 1)$  modulo 1 (meaning that  $I_w$  is an interval when 0 and 1 are identified) with the property that for all  $x \geq (w)_s$ , the integer  $\lfloor x \rfloor$  begins with  $w$  in base  $s$  if and only if  $\{\log x / \log s\} \in I_w$ .*

*Proof.* Let  $w \in \Lambda_s^{\ell+1}$ . It follows from (4.1) that a positive integer  $n$  begins with  $w$  in base  $s$  if and only if there exists  $d \in \mathbb{N}_0$  such that

$$(w)_s s^d \leq n < ((w)_s + 1) s^d.$$

Therefore, a positive real number  $x$  has the property that  $\lfloor x \rfloor$  begins with  $w$  in base  $s$  if and only if there exists  $d \in \mathbb{N}_0$  such that

$$(w)_s s^d \leq x < ((w)_s + 1) s^d.$$

The previous inequality is equivalent to

$$\frac{\log(w)_s}{\log s} + d \leq \frac{\log x}{\log s} < \frac{\log((w)_s + 1)}{\log s} + d. \quad (4.2)$$

Let  $I_w$  be the modulo 1 arc from the fractional part of  $\log(w)_s/\log s$  to the fractional part of  $\log((w)_s + 1)/\log s$  in the positive direction. We see that for all  $x \geq (w)_s$ , the integer  $\lfloor x \rfloor$  begins with  $w$  in base  $s$  if and only if (4.2) holds, which happens if and only if  $\{\log x/\log s\} \in I_w$ .  $\square$ 

Recall from Section 2.1 that  $[A]_\delta$  denotes the  $\delta$ -neighborhood of  $A$ .

**Lemma 4.2.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A \subseteq \mathbb{N}_0$  be  $\times r$ -invariant and infinite. If  $\lambda, \delta > 0$ ,  $\tau \in \mathbb{R}$ , and  $B \subseteq \mathbb{N}_0$  are such that  $\lambda A + \tau \subseteq [B]_\delta$ , then for all  $w \in \Lambda_s^*$ , there exists an integer in  $B$  that begins with  $w$  in base  $s$ .*

*Proof.* Let  $w \in \Lambda_s^*$ , and let  $I_w$  be the arc from Lemma 4.1. Let  $I'_w$  be the middle third subinterval of  $I_w$ , and let  $\xi$  be the length of  $I'_w$ . Define  $\alpha = \log r/\log s$ . Since  $\alpha$  is irrational, there exists  $K \in \mathbb{N}$  such that the set  $\{\{i\alpha\} \mid i \in \{0, \dots, K\}\}$  is  $\xi$ -dense in  $[0,1)$ .

Since  $A$  is infinite, there exists  $n \in A$  sufficiently large (to be specified momentarily) such that  $\lambda n/s^K + \tau \geq (w)_s + \delta + \lambda$ . Since  $A$  is  $\mathfrak{R}$ -invariant,  $n$ ,  $\lfloor n/r \rfloor$ ,  $\dots$ ,  $\lfloor n/r^K \rfloor$  are all elements of  $A$ . Let  $i \in \{0, \dots, K\}$ . Since  $\lambda A + \tau \subseteq [B]_\delta$ , the real number  $\lambda \lfloor n/r^i \rfloor + \tau$  is within a distance  $\delta$  of the set  $B$ . Therefore, there exists  $t_i \in \mathbb{R}$ ,  $|t_i| \leq \lambda + \delta$ , such that  $\lambda n/r^i + \tau + t_i \in B$ .

By the mean value theorem, ensuring that  $n$  is sufficiently large, we see that for all  $i \in \{0, \dots, K\}$ ,

$$\left| \frac{\log(\lambda n/r^i + \tau + t_i)}{\log s} - \frac{\log(\lambda n/r^i)}{\log s} \right| < \xi. \quad (4.3)$$

It follows from the fact that  $\log(\lambda n/r^i)/\log s = \log(\lambda n)/\log s - i\alpha$  and from our choice of  $K$  that there exists  $i \in \{0, \dots, K\}$  such that  $\{\log(\lambda n/r^i)/\log s\} \in I'_w$ . It follows from (4.3) and the definition of  $\xi$  that  $\{\log(\lambda n/r^i + \tau + t_i)/\log s\} \in I_w$ . By our choice of  $n$  and the fact that  $i \leq K$ , we have that  $\lambda n/r^i + \tau + t_i \geq (w)_s$ . Therefore, Lemma 4.1 gives that  $\lambda n/r^i + \tau + t_i$ , an integer in  $B$ , begins with the word  $w$  in base  $s$ , as was to be shown.  $\square$ 

*Proof of Theorem A.* Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Suppose  $\lambda, \eta > 0$ ,  $\sigma, \tau \in \mathbb{R}$ , and  $\delta > 0$  are such that  $\lambda A + \tau \subseteq [\eta B + \sigma]_\delta$ . We need to show that then either  $A$  is finite or  $B = \mathbb{N}_0$ .

Suppose  $A$  is infinite; we will argue that  $B = \mathbb{N}_0$ . Since  $B$  is  $\times s$ -invariant, it suffices to show that for all  $w \in \Lambda_s^*$ , there exists an integer in  $B$  that begins with  $w$  in base  $s$ .

Let  $w \in \Lambda_s^*$ . It follows from (1.11) that  $\lambda' A + \tau' \subseteq [B]_{\delta'}$ , where  $\lambda' = \lambda/\eta$ ,  $\tau' = (\tau - \sigma)/\eta$  and  $\delta' = \delta/\eta$ . Since  $A$  is  $\times r$ -invariant and infinite, Lemma 4.2 gives that some integer in  $B$  begins with  $w \in \Lambda_s^*$  in base  $s$ , as was to be shown.  $\square$ 

## 4.2 | Intersections of multiplicatively independent invariant sets

In this subsection, we prove Theorem B, showing that  $\times r$ - and  $\times s$ -invariant sets are geometrically transverse in the sense that the dimension of the intersection of one with any affine image of the other is small. In fact, we prove the following stronger version.

**Theorem 4.3.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Define  $\bar{\gamma} = \max(0, \dim_H A + \dim_H B - 1)$ . For every compact set  $I \subseteq \mathbb{R} \setminus \{0\}$  and  $\varepsilon > 0$ ,*

$$\lim_{N \rightarrow \infty} \sup_{\substack{\lambda, \eta \in I \\ \sigma, \tau \in \mathbb{R}}} \frac{|[\lambda(A \cap [0, N)) + \tau] \cap [\eta(B \cap [0, N)) + \sigma]|}{N^{\bar{\gamma} + \varepsilon}} = 0. \quad (4.4)$$

In particular, for all  $\lambda, \eta, \sigma, \tau \in \mathbb{R}$ ,

$$\overline{\dim}_M([\lambda A + \tau] \cap [\eta B + \sigma]) \leq \max(0, \dim_H A + \dim_H B - 1). \quad (4.5)$$

*Proof.* Let  $I \subseteq \mathbb{R} \setminus \{0\}$  be compact and  $\varepsilon > 0$ . Since  $[\lambda(A \cap [0, N)) + \tau] \subseteq [\lambda(A \cap [0, N)) + \tau]_1$  and  $[\eta(B \cap [0, N)) + \sigma] \subseteq [\eta(B \cap [0, N)) + \sigma]_1$ , the cardinality in the numerator on the left-hand side of (4.4) is bounded from above by

$$\mathcal{N}([\lambda(A \cap [0, N)) + \tau]_1 \cap [\eta(B \cap [0, N)) + \sigma]_1, 1),$$

which is quickly seen to be equal to

$$\mathcal{N}\left(\left[\lambda\left(\frac{A \cap [0, N)}{N}\right) + \frac{\tau}{N}\right]_{N^{-1}} \cap \left[\eta\left(\frac{B \cap [0, N)}{N}\right) + \frac{\sigma}{N}\right]_{N^{-1}}, N^{-1}\right). \quad (4.6)$$

Define for every  $k, \ell \in \mathbb{N}$ , the sets

$$X_k := \frac{A \cap [0, r^k]}{r^k} \quad \text{and} \quad Y_\ell := \frac{B \cap [0, s^\ell]}{s^\ell}.$$

Define  $k_N := \lfloor \log N / \log r \rfloor + 1$  and  $\ell_N := \lfloor \log N / \log s \rfloor + 1$ , and note that

$$N = r^{k_N} r^{\ell_N} = s^{\ell_N} s^{\log N / \log s} = s^{\ell_N - 1}.$$

Since  $N \leq \min(r^{k_N}, s^{\ell_N})$ , we have that  $A \cap [0, N) \subseteq A \cap [0, r^{k_N})$  and  $B \cap [0, N) \subseteq B \cap [0, s^{\ell_N})$ . Therefore, the expression in (4.6) is bounded from above by

$$\mathcal{N}\left(\left[\lambda r^{1-\{\log N / \log r\}} X_{k_N} + \tau / N\right]_{N^{-1}} \cap \left[\eta s^{1-\{\log N / \log s\}} Y_{\ell_N} + \sigma / N\right]_{N^{-1}}, N^{-1}\right).$$

Since  $I \subseteq \mathbb{R} \setminus \{0\}$  is compact, there exists  $t > 1$  such that  $I \subseteq \pm[t^{-1}, t]$ . If  $\lambda$  and  $\eta$  belong to  $I$ , then  $\lambda r^{1-\{\log N / \log r\}}$  and  $\eta s^{1-\{\log N / \log s\}}$  belong to  $J := \pm[t^{-1}, \max(r, s)t]$ . Therefore, to show (4.4), it suffices to prove

$$\lim_{N \rightarrow \infty} \sup_{\substack{\lambda, \eta \in I \\ \sigma, \tau \in \mathbb{R}}} \frac{\mathcal{N}\left(\left[\lambda X_{k_N} + \tau\right]_{N^{-1}} \cap \left[\eta Y_{\ell_N} + \sigma\right]_{N^{-1}}, N^{-1}\right)}{N^{\bar{\gamma} + \varepsilon}} = 0. \quad (4.7)$$

In view of Proposition 3.15, the limits  $X := \lim_{k \rightarrow \infty} X_k$  and  $Y := \lim_{\ell \rightarrow \infty} Y_\ell$  exist in the Hausdorff metric. Moreover,  $X$  and  $Y$  are  $\times$ - and  $\times$ -s-invariant, respectively, and  $\dim_H X = \dim_H A$ ,  $\dim_H Y = \dim_H B$ . By Lemma 3.16, we have that  $d_H(X_{k_N}, X) \leq N^{-1}$  and  $d_H(Y_{\ell_N}, Y) \leq N^{-1}$ . Put  $a = \max J$ , and note that for all  $\lambda, \eta \in J$  and  $\sigma, \tau \in \mathbb{R}$ ,

$$\left[ \lambda X_{k_N} + \tau \right]_{N^{-1}} \cap \left[ \eta Y_{\ell_N} + \sigma \right]_{N^{-1}} \subseteq [\lambda X + \tau]_{aN^{-1}} \cap [\eta Y + \sigma]_{aN^{-1}}. \quad (4.8)$$

We can now manipulate the left-hand side of (4.7) using (4.8), Lemma 2.6, and Corollary 2.19 (with  $J$  as  $I$ ), to get

$$\begin{aligned} & \limsup_{\substack{N \rightarrow \infty \\ \lambda, \eta \in J \\ \sigma, \tau \in \mathbb{R}}} \sup_{\substack{\lambda, \eta \in J \\ \sigma, \tau \in \mathbb{R}}} \frac{\mathcal{N}\left(\left[ \lambda X_{k_N} + \tau \right]_{N^{-1}} \cap \left[ \eta Y_{\ell_N} + \sigma \right]_{N^{-1}}, N^{-1}\right)}{N^{\bar{\gamma} + \varepsilon}} \\ & \leq \limsup_{\substack{N \rightarrow \infty \\ \lambda, \eta \in J \\ \sigma, \tau \in \mathbb{R}}} \sup_{\substack{\lambda, \eta \in J \\ \sigma, \tau \in \mathbb{R}}} \frac{\log \mathcal{N}\left(\left[ \lambda X + \tau \right]_{aN^{-1}} \cap \left[ \eta Y + \sigma \right]_{aN^{-1}}, N^{-1}\right)}{N^{\bar{\gamma} + \varepsilon}} \\ & \ll \lim_{\substack{N \rightarrow \infty \\ \lambda, \eta \in J \\ \sigma, \tau \in \mathbb{R}}} \sup_{\substack{\lambda, \eta \in J \\ \sigma, \tau \in \mathbb{R}}} \frac{\mathcal{N}\left(\left[ \lambda X + \tau \right]_{aN^{-1}} \cap \left[ \eta Y + \sigma \right]_{aN^{-1}}, aN^{-1}\right)}{(aN)^{\bar{\gamma} + \varepsilon}} = 0. \end{aligned}$$

This verifies (4.7) and concludes the proof of (4.4).

To show (4.5), let  $\lambda, \eta, \sigma, \tau \in \mathbb{R}$ . Put  $M = 3 \max(|\lambda|^{-1}, |\eta|^{-1})$ , and note that for all  $N \geq \max(|\sigma|, |\tau|)$ ,

$$\left[ \lambda A + \tau \right] \cap \left[ \eta B + \sigma \right] \cap [0, N) \subseteq \left[ \lambda(A \cap [0, MN)) + \tau \right] \cap \left[ \eta(B \cap [0, MN)) + \sigma \right].$$

It follows from this containment and (4.4) that for all  $\varepsilon > 0$ ,

$$\frac{1}{M^{\bar{\gamma} + \varepsilon}} \lim_{N \rightarrow \infty} \frac{\left| \left[ \lambda A + \tau \right] \cap \left[ \eta B + \sigma \right] \cap [0, N) \right|}{N^{\bar{\gamma} + \varepsilon}} = 0.$$

This proves (4.5) and concludes the proof of the theorem.  $\square$ 

*Remark 4.4.* We note two modifications to the statement of Theorem 4.3 that can be proved with minor corresponding modifications made to the proof. First, the initial interval  $[0, N)$  can be replaced by an interval symmetric about the origin,  $(-N, N)$ . Though  $A$  and  $B$  consist of positive integers, this is meaningful because the theorem allows for  $\lambda$  and/or  $\eta$  to be negative. Second, using the floor function to round to the integer lattice is a mere convenience: the result hold when the sets  $\lambda X + \tau$  and  $\eta Y + \sigma$  are rounded to any other discrete subgroup (or translate of a discrete subgroup) of  $\mathbb{R}$ .

### 4.3 | Sums of multiplicatively independent invariant sets

In this subsection, we prove Theorem C, showing that sets that are multiplicatively invariant with respect to multiplicatively independent bases are transverse in an additive combinatorial sense. The results can be phrased in terms of the size (cardinality or Hausdorff content) of finite subsets of multiplicatively invariant sets. The upper bounds on the size of the sumsets are contained in Lemma 4.5 and follow from general considerations. The difficulty in the main results is in proving the lower bounds, which are handled in Theorem 4.6 and are derived from their continuous counterparts in Theorem 2.21.

**Lemma 4.5.** *For all finite, nonempty  $A', B' \subseteq \mathbb{N}_0$ , all  $\lambda, \eta > 0$ , and all  $0 \leq \gamma \leq 1$ ,*

$$||\lambda A' + \eta B'|| \leq |A' \times B'|, \quad (4.9)$$

$$\mathcal{H}_{\geq 1}^\gamma(|\lambda A' + \eta B'|) \ll_{\max(\lambda, \eta)} \mathcal{H}_{\geq 1}^\gamma(A' \times B'). \quad (4.10)$$

Moreover, for all  $A, B \subseteq \mathbb{N}_0$ , all  $\dim \in \{\overline{\dim}_M, \overline{\dim}_M, \overline{\dim}_H, \overline{\dim}_H\}$ , and all  $\lambda, \eta > 0$ ,

$$\dim(|\lambda A + \eta B|) \leq \min(1, \dim(A \times B)).$$

*Proof.* Let  $A', B' \subseteq \mathbb{N}_0$  be finite, nonempty, let  $\lambda, \eta > 0$ , and let  $0 \leq \gamma \leq 1$ . Denote by  $\varphi : \mathbb{R}^2 \rightarrow \mathbb{R}$  the map  $\varphi(x, y) = \lambda x + \eta y$ ; it is Lipschitz with Lipschitz constant  $\max(\lambda, \eta)$ . Note that  $\varphi(A' \times B') = \lambda A' + \eta B'$ .

The upper bound in (4.9) follows from the fact that  $||\varphi(A' \times B')|| \leq |\varphi(A' \times B')| \leq |A' \times B'|$ , while the upper bound in (4.10) follows from Lemma 2.5 and Lemma 2.7 via

$$\mathcal{H}_{\geq 1}^\gamma(|\varphi(A' \times B')|) \asymp \mathcal{H}_{\geq 1}^\gamma(\varphi(A' \times B')) \ll_{\max(\lambda, \eta)} \mathcal{H}_{\geq 1}^\gamma(A' \times B').$$

To prove the dimension inequality for  $A, B \subseteq \mathbb{N}_0$ , note that there exists  $M \in \mathbb{N}$ , depending only on  $\max(\lambda, \eta)$ , such that for all  $N \in \mathbb{N}$ ,

$$|\lambda A + \eta B| \cap [0, N) \subseteq [\lambda(A \cap [0, NM)) + \eta(B \cap [0, NM))]. \quad (4.11)$$

Let  $\dim \in \{\overline{\dim}_M, \overline{\dim}_M, \overline{\dim}_H, \overline{\dim}_H\}$ , and let  $\gamma > \dim(A \times B)$ . It follows from (4.9), (4.10), and (4.11) that

$$\begin{aligned} \frac{||\lambda A + \eta B|| \cap [0, N)|}{N^\gamma} &\leq M^\gamma \frac{|(A \times B) \cap [0, NM)^2|}{(NM)^\gamma}, \\ \frac{\mathcal{H}_{\geq 1}^\gamma(|\lambda A + \eta B| \cap [0, N))}{N^\gamma} &\ll_{\max(\lambda, \eta)} M^\gamma \frac{\mathcal{H}_{\geq 1}^\gamma((A \times B) \cap [0, NM)^2)}{(NM)^\gamma}. \end{aligned}$$

Considering the first or second inequality (if  $\dim$  is the discrete Minkowski or Hausdorff dimension, respectively), the limit infimum or limit supremum (if  $\dim$  is a lower or upper dimension, respectively) of the quantity on the right-hand side is equal to zero because  $\gamma > \dim(A \times B)$ . It follows that  $\dim(|\lambda A + \eta B|) \leq \gamma$ . This suffices for the conclusion of the lemma since  $\gamma > \dim(A \times B)$  was arbitrary and since  $\dim(|\lambda A + \eta B|)$  is clearly bounded from above by 1.  $\square$ 

**Theorem 4.6.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Define  $\bar{\gamma} = \max(0, \dim_H(A \times B) - 1)$ . For all compact  $I \subseteq (0, \infty)$ , all  $0 \leq \gamma \leq 1$ , all  $\varepsilon > 0$ , all sufficiently large  $N$  (depending on  $A, B, I, \gamma$ , and  $\varepsilon$ ), all nonempty  $A' \subseteq A \cap [0, N)$  and  $B' \subseteq B \cap [0, N)$ , and all  $\lambda, \eta \in I$ ,*

$$||\lambda A' + \eta B'|| \geq \frac{|A' \times B'|}{N^{\bar{\gamma}+\varepsilon}}, \text{ and} \quad (4.12)$$

$$\frac{\mathcal{H}_{\geq 1}^{\gamma}(|\lambda A' + \eta B'|)}{N^{\gamma}} \gg_{I, \gamma, \varepsilon} \frac{\mathcal{H}_{\geq 1}^{\gamma+\bar{\gamma}+\varepsilon}(A' \times B')}{N^{\gamma+\bar{\gamma}+\varepsilon}}. \quad (4.13)$$

*Proof.* For all  $k, \ell \in \mathbb{N}$ , define the sets

$$X_k := \frac{A \cap [0, r^k)}{r^k} \quad \text{and} \quad Y_{\ell} := \frac{B \cap [0, s^{\ell})}{s^{\ell}}.$$

Let  $X = \lim_{k \rightarrow \infty} X_k$  and  $Y = \lim_{\ell \rightarrow \infty} Y_{\ell}$  in the Hausdorff metric; Proposition 3.15 gives that these limits exist, that  $X$  and  $Y$  are  $\times r$ - and  $\times s$ -invariant subsets of  $[0, 1]$ , respectively, and that  $\dim_H X = \dim_H A$  and  $\dim_H Y = \dim_H B$ . For  $N \in \mathbb{N}$ , define  $k_N := \lfloor \log N / \log r \rfloor + 1$  and  $\ell_N := \lfloor \log N / \log s \rfloor + 1$ , and note that

$$N = r^{k_N} r^{\{\log N / \log r\}-1} = s^{\ell_N} s^{\{\log N / \log s\}-1}. \quad (4.14)$$

By Lemma 3.16, we have that

$$d_H(X_{k_N}, X) \leq N^{-1} \text{ and } d_H(Y_{\ell_N}, Y) \leq N^{-1}. \quad (4.15)$$

Let  $I \subseteq (0, \infty)$  be compact,  $0 \leq \gamma \leq 1$ , and  $\varepsilon > 0$ . Define  $J := [\min I, rs \max I]$ . Next, we invoke Theorem 2.21 with  $J$  in place of  $I$  and either  $\varepsilon/2$  in place of  $\varepsilon$  (to prove (4.12)) or  $\varepsilon$  as it is (to prove (4.13)). Let  $N$  be sufficiently large, to be specified later, but in particular so that  $\rho := 1/N$  is sufficiently small for Theorem 2.21 to apply (with  $\varepsilon$  as either  $\varepsilon/2$  or  $\varepsilon$ ).

Let  $A' \subseteq A \cap [0, N)$  and  $B' \subseteq B \cap [0, N)$  be nonempty, and  $\lambda, \eta \in I$ . It follows from (4.14) that  $N \leq \min(r^{k_N}, s^{\ell_N})$ , whereby

$$\frac{A'}{r^{k_N}} \subseteq X_{k_N} \text{ and } \frac{B'}{s^{k_N}} \subseteq Y_{k_N}.$$

Combining these facts with (4.15), it follows from Lemma 2.4 that there exist nonempty compact sets  $X' \subseteq X$  and  $Y' \subseteq Y$  such that

$$d_H\left(X', \frac{A'}{r^{k_N}}\right) \leq N^{-1} \text{ and } d_H\left(Y', \frac{B'}{s^{\ell_N}}\right) \leq N^{-1}. \quad (4.16)$$

Define  $\lambda' = r^{k_N} \lambda / N = r^{1-\{\log N / \log r\}} \lambda$  and  $\eta' = s^{\ell_N} \eta / N = s^{1-\{\log N / \log s\}} \eta$ . Note that  $\lambda', \eta' \in J$  and that

$$\lambda' \frac{A'}{r^{k_N}} + \eta' \frac{B'}{s^{\ell_N}} = \frac{\lambda A' + \eta B'}{N}. \quad (4.17)$$

Combining (4.16) and (4.17) with basic properties of the Hausdorff distance, we see that

$$d_H\left(\lambda' X' + \eta' Y', \frac{\lambda A' + \eta B'}{N}\right) \leq 2rs \max(I) N^{-1}, \text{ and} \quad (4.18)$$

$$d_H\left(X' \times Y', \frac{A'}{r^{k_N}} \times \frac{B'}{s^{\ell_N}}\right) \leq N^{-1}. \quad (4.19)$$

It follows from Lemma 2.7 and (4.19) that

$$\mathcal{N}(X' \times Y', N^{-1}) \asymp \mathcal{N}\left(\frac{A' \times B'}{N}, N^{-1}\right) = \mathcal{N}(A' \times B', 1) = |A' \times B'|, \text{ and} \quad (4.20)$$

$$\mathcal{H}_{\geq N^{-1}}^{\gamma + \bar{\gamma} + \varepsilon}(X' \times Y') \asymp \mathcal{H}_{\geq N^{-1}}^{\gamma + \bar{\gamma} + \varepsilon}\left(\frac{A' \times B'}{N}\right) = \frac{\mathcal{H}_{\geq 1}^{\gamma + \bar{\gamma} + \varepsilon}(A' \times B')}{N^{\gamma + \bar{\gamma} + \varepsilon}}. \quad (4.21)$$

Appealing to (4.18), Lemma 2.5, Theorem 2.21 (with  $\varepsilon/2$  as  $\varepsilon$ ), and (4.20), we see that

$$\begin{aligned} |[\lambda A' + \eta B']| &\asymp \mathcal{N}(\lambda A' + \eta B', 1) = \mathcal{N}\left(\frac{\lambda A' + \eta B'}{N}, N^{-1}\right) \\ &\asymp_I \mathcal{N}(\lambda' X' + \eta' Y', N^{-1}) \geq \frac{\mathcal{N}(X' \times Y', N^{-1})}{N^{\bar{\gamma} + \varepsilon/2}} \asymp \frac{|A' \times B'|}{N^{\bar{\gamma} + \varepsilon/2}}. \end{aligned}$$

Thus, there exists a constant  $C > 0$  depending only on  $r, s$ , and  $I$  for which  $|[\lambda A' + \eta B']| \geq |A' \times B'|/(CN^{\bar{\gamma} + \varepsilon/2})$ . The inequality in (4.12) follows as long as  $N^{\varepsilon/2} > C$ .

Replacing cardinality and packing number with the  $\gamma$ -dimensional discrete Hausdorff content and appealing to (4.18), Lemma 2.5, Theorem 2.21 (with  $\varepsilon$  as  $\varepsilon$ ), and (4.21) in the same way, we see that

$$\begin{aligned} \frac{\mathcal{H}_{\geq 1}^{\gamma}([\lambda A' + \eta B'])}{N^{\gamma}} &\asymp \frac{\mathcal{H}_{\geq 1}^{\gamma}(\lambda A' + \eta B')}{N^{\gamma}} = \mathcal{H}_{\geq N^{-1}}^{\gamma}\left(\frac{\lambda A' + \eta B'}{N}\right) \\ &\asymp_I \mathcal{H}_{\geq N^{-1}}^{\gamma}(\lambda' X' + \eta' Y') \gg_{I, \gamma, \varepsilon} \mathcal{H}_{\geq N^{-1}}^{\gamma + \bar{\gamma} + \varepsilon}(X' \times Y') \asymp \frac{\mathcal{H}_{\geq 1}^{\gamma + \bar{\gamma} + \varepsilon}(A' \times B')}{N^{\gamma + \bar{\gamma} + \varepsilon}}. \end{aligned}$$

This is precisely the inequality in (4.13), completing the proof.  $\square$ 

In the following corollary, note that it is a consequence of Corollary 3.8 that all four discrete notions of dimension,  $\underline{\dim}_M, \overline{\dim}_M, \underline{\dim}_H, \overline{\dim}_H$ , coincide for multiplicatively invariant sets  $A$  and  $B$  and their Cartesian product  $A \times B$ . In particular,

$$\dim(A \times B) = \dim A + \dim B$$

for any  $\dim \in \{\underline{\dim}_M, \overline{\dim}_M, \underline{\dim}_H, \overline{\dim}_H\}$ .

**Corollary 4.7.** *Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ -and  $\times s$ -invariant sets, respectively. For all  $\dim \in \{\underline{\dim}_M, \overline{\dim}_M, \underline{\dim}_H, \overline{\dim}_H\}$  and  $\lambda, \eta \in (0, \infty)$ ,*

$$\dim([\lambda A + \eta B]) = \min(1, \dim(A \times B)). \quad (4.22)$$

Moreover, for all  $A' \subseteq A$  and  $B' \subseteq B$ ,

- • if  $\dim A + \dim B \leq 1$ , then

$$\dim([\lambda A' + \eta B']) = \dim(A' \times B'); \quad (4.23)$$

- • if  $\dim A + \dim B > 1$ , then

$$\dim (\lfloor \lambda A' + \eta B' \rfloor) \geq \dim (A' \times B') - \dim (A \times B) + 1. \quad (4.24)$$

*Proof.* First, note that (4.22) is a consequence of (4.23) and (4.24). Indeed, setting  $A' = A$  and  $B' = B$ , if  $\dim A + \dim B \leq 1$ , then (4.22) becomes (4.23), and if  $\dim A + \dim B > 1$ , then (4.24) implies that  $\dim (\lfloor \lambda A + \eta B \rfloor) \geq 1$ . Since any subset of  $\mathbb{N}_0$  has dimension at most 1, (4.22) follows in this case as well.

Define  $\bar{\gamma} = \max(0, \dim_H(A \times B) - 1)$ , and let  $A' \subseteq A$  and  $B' \subseteq B$ . To show (4.23) and (4.24), it suffices to show

$$\dim (\lfloor \lambda A' + \eta B' \rfloor) \geq \dim (A' \times B') - \bar{\gamma}. \quad (4.25)$$

Indeed, this is the lower bound in (4.24), and the upper bound guaranteed by Lemma 4.5 combined with this lower bound gives the desired equality in (4.23).

Let  $\dim \in \{\underline{\dim}_M, \underline{\dim}_M, \underline{\dim}_H, \underline{\dim}_H\}$  and  $\lambda, \eta \in (0, \infty)$ . If  $\dim(A' \times B') = 0$ , the conclusion is immediate, so we can proceed under the assumption that  $\dim(A' \times B') > 0$ .

There exists  $M \in \mathbb{N}$  such that for all  $N \in \mathbb{N}$ ,

$$\lfloor \lambda A' + \eta B' \rfloor \cap [0, N) \supseteq \left| \lambda(A' \cap [0, N/M)) + \eta(B' \cap [0, N/M)) \right|.$$

Let  $\varepsilon > 0$ , and let  $\gamma = \dim(A' \times B') - \bar{\gamma} - 2\varepsilon$ . Let  $N$  be large enough that Theorem 4.6 holds with  $N/M$  in place of  $N$ , and define  $A'' = A' \cap [0, N/M)$  and  $B'' = B' \cap [0, N/M)$ . It follows from Theorem 4.6 that

$$\begin{aligned} \frac{|(\lambda A' + \eta B') \cap [0, N)|}{N^\gamma} &\geq \frac{|A'' \times B''|}{N^\gamma (N/M)^{\bar{\gamma}+\varepsilon}} = M^{\bar{\gamma}+\varepsilon} \frac{|(A' \times B') \cap [0, N/M)^2|}{N^{\gamma+\bar{\gamma}+\varepsilon}}, \\ \frac{\mathcal{H}_{\geq 1}^\gamma (\lfloor \lambda A' + \eta B' \rfloor \cap [0, N))}{N^\gamma} &\gg_{\lambda, \eta, \gamma, \varepsilon} \frac{\mathcal{H}_{\geq 1}^{\gamma+\bar{\gamma}+\varepsilon} (A'' \times B'')}{N^\gamma (N/M)^{\bar{\gamma}+\varepsilon}} \\ &= M^{\bar{\gamma}+\varepsilon} \frac{\mathcal{H}_{\geq 1}^{\gamma+\bar{\gamma}+\varepsilon} ((A' \times B') \cap [0, N/M)^2)}{N^{\gamma+\bar{\gamma}+\varepsilon}}. \end{aligned}$$

Consider the first inequality if  $\dim$  is the discrete Minkowski dimension and the second inequality if  $\dim$  is the discrete Hausdorff dimension. Because  $\gamma + \bar{\gamma} + \varepsilon = \dim(A' \times B') - \varepsilon$ , the limit infimum (if  $\dim$  is a lower dimension) or limit supremum (if  $\dim$  is an upper dimension) as  $N$  tends to infinity of the right-hand side is positive. It follows that

$$\dim (\lfloor \lambda A' + \eta B' \rfloor) \geq \gamma.$$

The inequality in (4.25) now follows from the fact that  $\gamma = \dim(A' \times B') - \bar{\gamma} - 2\varepsilon$  and  $\varepsilon > 0$  was arbitrary, concluding the proof.  $\square$ 

#### 4.4 | An example that shows $\mathfrak{R}$ -invariance does not suffice

Fix  $2 \leq r < s$ . In this section, we construct two sets  $A, B \subseteq \mathbb{N}_0$  that satisfy the following properties:

- (I) the mass dimensions of  $A$  and  $B$  exist and  $\dim_M A = \dim_M B = 1/2$ ;
- (II)  $rA \subseteq A$  and  $sB \subseteq B$ ;
- (III)  $\underline{\mathfrak{R}}_r(A) = A$  and  $\underline{\mathfrak{R}}_s(B) = B$ ; and
- (IV)  $\dim_M(A + B) \leq 4/5$ .

This example demonstrates that neither  $\underline{\mathfrak{R}}$ -invariance nor the invariance indicated in (II) suffice to obtain the result in Corollary 4.7. This is in contrast to Theorem A, where the conclusion holds under the weaker assumption that the sets  $A$  and  $B$  are  $\underline{\mathfrak{R}}_r$ - and  $\underline{\mathfrak{R}}_s$ -invariant, respectively. We do not know whether  $\underline{\mathfrak{R}}$ -invariance alone suffices in either Theorem A or Corollary 4.7, but invariance under multiplication by  $r$  and  $s$  (in the sense of (II)) does not suffice to reach the conclusions in either theorem: the set of squares is invariant under multiplication by both 4 and 9 simultaneously, but has dimension equal to  $1/2$ , while the sets  $A$  and  $B$  above demonstrate that Corollary 4.7 does not hold under the assumption of invariance under multiplication.

In what follows, the interval notation  $[a, b]$  is understood to mean  $[a, b] \cap \mathbb{N}_0$ . For  $i, j \in \mathbb{N}_0$ , let

$$I_i = [r^i, r^i + r^{(i+1)/2}], \quad J_j = [s^j, s^j + s^{(j+1)/2}],$$

and then define

$$A = \{0\} \cup \bigcup_{i, \ell \geq 0} r^\ell I_i, \quad B = \{0\} \cup \bigcup_{j, m \geq 0} s^m J_j.$$

First, we will verify (I) by showing that the mass dimension of  $A$  exists and is equal to  $1/2$ ; the argument for  $B$  is the same. It is easy to see that for all  $N \geq 1$ ,

$$I_{N-1} \subseteq A \cap [1, r^N] \subseteq \bigcup_{\substack{i, \ell \geq 0 \\ i+\ell \leq N}} r^\ell I_i,$$

from which it follows that

$$r^{N/2} \leq |A \cap [0, r^N]| \leq (N+1)^2 (r^{(N+1)/2} + 1).$$

This shows that  $\underline{\dim}_M A = \underline{\dim}_M A = \dim_M A = 1/2$ .

It is clear from the definition of the sets  $A$  and  $B$  that (II) holds.

Next, we will verify (III) by showing that  $\underline{\mathfrak{R}}_r(A) = A$ ; the same argument works to show that  $\underline{\mathfrak{R}}_s(B) = B$ . Since  $rA \subseteq A$ , we have that

$$A = \underline{\mathfrak{R}}_r(rA) \subseteq \underline{\mathfrak{R}}_r(A) = \{0\} \cup \bigcup_{i, \ell \geq 0} \underline{\mathfrak{R}}_r(r^\ell I_i).$$

Since  $0 \in A$ , we need only to verify that for all  $i, \ell \geq 0$ ,  $\underline{\mathfrak{R}}_r(r^\ell I_i) \subseteq A$ . If  $\ell \geq 1$ , then  $\underline{\mathfrak{R}}_r(r^\ell I_i) = r^{\ell-1} I_i \subseteq A$ . If  $\ell = 0$  and  $i = 0$ , then we see  $\underline{\mathfrak{R}}_r(I_0) = \{0\} \subseteq A$ . If  $\ell = 0$  and  $i \geq 1$ , then we see  $\underline{\mathfrak{R}}_r(I_i) = [r^{i-1}, r^{i-1} + r^{(i-1)/2}] \subseteq I_{i-1} \subseteq A$ . Thus,  $\underline{\mathfrak{R}}_r(A) = A$ .

$$|(A + B) \cap [0, r^N]| \leq 4N^4 r^{4N/5}. \quad (4.26)$$

Let  $\sigma = \log s / \log r$ . Because

$$B \cap [1, r^N) \subseteq \bigcup_{\substack{i, \ell \geq 0 \\ \sigma(j+m) \leq N}} s^m J_j,$$

we have that

$$|(A + B) \cap [0, r^N)| \leq 1 + \sum_{i, j, \ell, m} |r^\ell I_i + s^m J_j|, \quad (4.27)$$

where the sum is over all  $i, j, \ell, m \geq 0$  for which  $i + \ell \leq N$  and  $\sigma(j + m) \leq N$ . We will estimate this sum from above by splitting the sum indices into two sets depending on the “type” of the pair  $(i, j)$ , which we now define.

A pair  $(i, j)$  is of Type I if

$$\frac{i+1}{2} + \sigma \frac{j+1}{2} \leq \frac{4N}{5}.$$

Using the trivial bound  $|C + D| \leq |C||D|$  for finite sets  $C, D \subseteq \mathbb{N}_0$ , we see that if  $i, j, \ell$ , and  $m$  are such that  $(i, j)$  is of Type I, then

$$|r^\ell I_i + s^m J_j| \leq |I_i| |J_j| = r^{(i+1)/2} s^{(j+1)/2} \leq r^{4N/5}. \quad (4.28)$$

A pair  $(i, j)$  is of Type II if it is not of Type I, that is, if

$$\frac{i+1}{2} + \sigma \frac{j+1}{2} > \frac{4N}{5}. \quad (4.29)$$

Using the fact that  $\sigma j \leq N$  and that  $N$  is sufficiently large, we see from (4.29) that  $(i-1)/2 > N/4$ . It follows then from the fact that  $i + \ell \leq N$  that

$$\ell + \frac{i+1}{2} < \frac{4N}{5}. \quad (4.30)$$

Similarly, using that  $i \leq N$  and the fact that  $N$  is sufficiently large, we see from (4.29) that  $\sigma(j-1)/2 > N/4$ . It follows from the fact that  $\sigma(j+m) \leq N$  that

$$\sigma\left(m + \frac{j+1}{2}\right) < \frac{4N}{5}. \quad (4.31)$$

Now we are in a position to use the following fact: if  $C, D \subseteq \mathbb{N}_0$  are contained in intervals of length  $L$ ,  $M$ , respectively, then  $C + D$  is contained in an interval of length  $L + M$  and hence  $|C + D| \leq L + M + 1$ . If  $i, j, \ell$ , and  $m$  are such that  $(i, j)$  is of Type II, then

$$|r^\ell I_i + s^m J_j| \leq r^{\ell+(i+1)/2} + s^{m+(j+1)/2} + 1.$$

Using (4.30) and (4.31), we have that

$$|r^\ell I_i + s^m J_j| \leq 3r^{4N/5}. \quad (4.32)$$

Finally, by splitting up the sum in (4.27) into tuples for which the pairs  $(i, j)$  are of Type I or Type II, we see by combining (4.28) and (4.32) that the desired inequality in (4.26) holds.

**4.5 | Iterated sums of a multiplicatively invariant set**

In this section, we will prove Theorem D. The strategy is to use tools from Section 3.4 to derive Theorem D from the theorem of Lindenstrauss–Meiri–Peres, Theorem 1.4. Throughout this section,  $r \geq 2$  is fixed and all of the asymptotic notation may implicitly depend on it.

*Remark 4.8.* There are some useful remarks to make before the proof. Let  $X_1, X_2, \dots, X_n \subseteq [0, 1]$  be  $\times r$ -invariant sets. The sumset  $X_1 + \dots + X_n$  may be interpreted in  $\mathbb{R}/\mathbb{Z}$  or in  $\mathbb{R}$ . Denote temporarily by  $W_n$  the set  $X_1 + \dots + X_n$  interpreted modulo 1 as a subset of  $[0, 1]$  and by  $Y_n$  the set  $X_1 + \dots + X_n$  interpreted in  $\mathbb{R}$  as a subset of  $[0, n]$ . Two facts of particular relevance to us are: (1) set  $W_n$  is  $\times r$ -invariant, and (2)  $\dim_H W_n = \dim_H Y_n$ . The first fact follows easily from the fact that multiplication by  $r$  is a group endomorphism of  $(\mathbb{R}/\mathbb{Z}, +)$ . (In contrast, note that the sumset of  $\times r$ -invariant subsets of  $\mathbb{N}_0$  is not necessarily  $\times r$ -invariant: if  $A$  is the base-10 restricted digit Cantor set with allowed digits 0 and 5, then  $A + A$  contains 10 but does not contain  $\mathfrak{R}_{10}(10) = 1$ , e.g.). The second fact follows immediately by writing  $W_n = \cup_{i=0}^{n-1} ((Y_n \cap [i, i+1]) - i)$  and using the translation-invariance and finite (countable) stability under unions of the Hausdorff dimension.

*Proof of Theorem D.* Recall that  $(A_i)_{i=1}^\infty$  is a sequence of  $\times r$ -invariant subsets of  $\mathbb{N}_0$ . For each  $i \in \mathbb{N}$ , let  $A'_i$  be the set described in Corollary 3.13, and define  $X_i \subseteq [0, 1]$  to be the Hausdorff limit of the sequence  $(A'_i \cap [0, r^N)/r^N)_{N=1}^\infty$  as in Proposition 3.15. Since  $\dim_H X_i = \dim_H A'_i = \dim_H A_i$  and  $\sum_{i=1}^\infty \dim_H A_i/|\log \dim_H A_i|$  diverges, we have that  $\sum_{i=1}^\infty \dim_H X_i/|\log \dim_H X_i|$  diverges. It follows by Theorem 1.4 that

$$\lim_{n \rightarrow \infty} \dim_H (X_1 + \dots + X_n) = 1. \tag{4.33}$$

According to Remark 4.8, we can and will interpret the sum  $X_1 + \dots + X_n$  to be in  $\mathbb{R}$ .

We claim now that for all  $n \in \mathbb{N}$ , the discrete Hausdorff dimension of the set  $A'_1 + \dots + A'_n$  exists and

$$\dim_H (A'_1 + \dots + A'_n) = \dim_H (X_1 + \dots + X_n). \tag{4.34}$$

Combined with (4.33), this suffices to conclude the proof of Theorem D since  $A'_i \subseteq A_i$  implies that  $\dim_H (A'_1 + \dots + A'_n) \leq \dim_H (A_1 + \dots + A_n)$ .

To show (4.34), let  $n \in \mathbb{N}$ , and define  $k = \lfloor \log n / \log r \rfloor + 1$ . Define  $B_n = A'_1 + \dots + A'_n$  and  $Y_n = X_1 + \dots + X_n$ , where the sum defining  $Y_n$  is understood to be in  $\mathbb{R}$ . Note that for all  $N \geq k$ ,

$$\sum_{i=1}^n \frac{A'_i \cap [0, r^{N-k})}{r^N} \subseteq \frac{B_n \cap [0, r^N)}{r^N} \subseteq \sum_{i=1}^n \frac{A'_i \cap [0, r^N)}{r^N}, \tag{4.35}$$

where the sums indicate sumsets. The goal now is to compare the discrete Hausdorff contents of each of these sets at scale  $r^{-N}$ .

By the definition of the set  $X_i$ , it follows from Lemma 3.16 that

$$d_H \left( \frac{A'_i \cap [0, r^N)}{r^N}, X_i \right) \ll r^{-N}, \tag{4.36}$$

which implies by Lemma 2.5 that for all  $\gamma \in [0, 1]$ ,

$$\mathcal{H}_{\geq r^{-N}}^\gamma \left( \sum_{i=1}^n \frac{A'_i \cap [0, r^N)}{r^N} \right) \asymp_n \mathcal{H}_{\geq r^{-N}}^\gamma(Y_n). \quad (4.37)$$

It also follows from (4.36) that

$$d_H \left( \frac{A'_i \cap [0, r^{N-k})}{r^N}, \frac{X_i}{r^k} \right) \ll_n r^{-N},$$

which implies by Lemma 2.5 that

$$\mathcal{H}_{\geq r^{-N}}^\gamma \left( \sum_{i=1}^n \frac{A'_i \cap [0, r^{N-k})}{r^N} \right) \asymp_n \mathcal{H}_{\geq r^{-N}}^\gamma \left( \frac{Y_n}{r^k} \right). \quad (4.38)$$

Combining (4.35) with (4.37) and (4.38), we see that

$$\mathcal{H}_{\geq r^{-N}}^\gamma \left( \frac{Y_n}{r^k} \right) \ll_n \mathcal{H}_{\geq r^{-N}}^\gamma \left( \frac{B_n \cap [0, r^N)}{r^N} \right) = \frac{\mathcal{H}_{\geq 1}^\gamma(B_n \cap [0, r^N))}{r^{N\gamma}} \ll_n \mathcal{H}_{\geq r^{-N}}^\gamma(Y_n).$$

Letting  $N$  tend to infinity and noting that  $n$ , and hence  $k$ , are fixed, these inequalities combine with Remark 2.3, Lemma 3.2 (V), (4.33), and the fact that  $\dim_H(Y_n/r^k) = \dim_H Y_n$  to prove the equality in (4.34).  $\square$ 

## 5 | OPEN DIRECTIONS

We collect in this section a number of interesting open questions concerning multiplicatively invariant subsets of the nonnegative integers. Though these questions and conjectures are stated for arbitrary  $\times r$ -invariant subsets of  $\mathbb{N}_0$ , many are already open and interesting for the special case of base- $r$  restricted digit Cantor sets.

### 5.1 | Positive density for sumsets of full dimension

In [19, Problem 4.10], Hochman asks whether the sumset  $X + Y$  of a  $\times r$ - and a  $\times s$ -invariant subset of  $[0, 1]$  satisfying  $\dim_H X + \dim_H Y > 1$  has positive Lebesgue measure. We remark that a projection theorem of Marstrand [32, Theorem I] implies that  $\lambda X + \eta Y$  has positive Lebesgue measure for a.e.  $(\lambda, \eta) \in \mathbb{R}^2$ , suggesting a possible affirmative answer. In [17, Theorem 1.4], a version of Marstrand's projection theorem for subsets of the integers was obtained, with Lebesgue measure replaced by the notion of upper natural density.<sup>†</sup> It therefore makes sense to consider the following integer analog of Hochman's question.

**Question 5.1.** Let  $r, s \in \mathbb{N}$  be multiplicatively independent, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant, respectively. If  $\dim_M A + \dim_M B > 1$ , then does the sumset  $A + B$  have positive upper natural density?

<sup>†</sup> Given a set  $E \subseteq \mathbb{Z}$ , its *upper natural density* is defined by  $\bar{d}(E) := \limsup_{N \rightarrow \infty} |E \cap \{-N, \dots, N\}| / (2N + 1)$ .

## 5.2 | Small intersections

While Question 5.1 considers the sum  $A + B$  when sum of the dimensions is larger than 1, it is also natural to ask about the intersection  $A \cap B$  when the sum of the dimensions is below 1. A special case of a conjecture posed by Furstenberg in [15] asserts that if  $r, s \in \mathbb{N}$  are multiplicatively independent and  $X, Y \subseteq [0, 1]$  are  $\times r$ - and  $\times s$ -invariant, respectively, then

$$\dim X + \dim Y < 1 \Rightarrow X \cap Y \subseteq \mathbb{Q}.$$

Furstenberg showed that an affirmative answer to this question implies that any large enough power of 2 contains every digit (in base 10), which is a variant of the conjecture of Erdős [11] mentioned in the introduction.

The following question is inspired by Furstenberg's conjecture.

**Question 5.2.** Let  $r, s \in \mathbb{N}$  be multiplicatively independent, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant, respectively. Is it true that

$$\dim A + \dim B < 1 \Rightarrow A \cap B \text{ is finite?}$$

A special case of this question is formulated in [45, Conjecture 6.2]. If the answer to Question 5.2 is positive, then Erdős' conjecture holds (this can be seen by taking  $r = 2, s = 3, A$  to be the powers of 2, and  $B$  to be a restricted digit Cantor set). A weaker version of this statement was established by Lagarias [27].

One can formulate a natural quantitative strengthening of Question 5.2 as follows. Given  $n, r, k \in \mathbb{N}$ , let  $d_{r,k}(n)$  be the number of subwords of  $(n)_r$  of length at most  $k$ . Then, the answer to Question 5.2 is positive if one can show that

$$\limsup_{k \rightarrow \infty} \liminf_{n \rightarrow \infty} \left( \frac{\log d_{r,k}(n)}{k \log r} + \frac{\log d_{s,k}(n)}{k \log s} \right) = 1. \quad (5.1)$$

In fact, it suffices to prove that the expression in (5.1) is greater than or equal to 1. Indeed, by considering  $n$  to be a power of  $r$ , for any  $k \in \mathbb{N}$ ,  $\liminf_{n \rightarrow \infty} \log d_{r,k}(n)/k \log r = \log 2k/k \log r$ , whereby the expression in (5.1) is at most 1. We believe the limit in (5.1) as  $k$  tends to infinity exists, but this would not be necessary to imply a positive answer to Question 5.2.

## 5.3 | Difference sets

For closed subsets  $X, Y \subseteq [0, 1]$ , working with the difference set  $X - Y$  is no harder than working with the sumset  $X + Y$ . In particular, proving that

$$\dim_M(X - Y) = \min(\dim_M X + \dim_M Y, 1)$$

in Equation (1.9) requires no additional work. The story changes in the setting of the nonnegative integers, where difference sets are much more cumbersome to handle, ultimately because the fibers of the map  $(a, b) \mapsto a - b$  are not compact. This observation explains why our main results in the integer setting only deal with sumsets  $\lambda A + \eta B$  with  $\lambda$  and  $\eta$  both positive, and it naturally leads us to the following question.

**Question 5.3.** Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant, respectively. Is it true that

$$\dim_M(A - B) = \min(\dim_M A + \dim_M B, 1)?$$

The methods used in Section 4.3 allow us to establish the lower bound  $\underline{\dim}_M(A - B) \geq \min(\dim_M A + \dim_M B, 1)$ . However, the upper bound  $\overline{\dim}_M(A - B) \leq \min(\dim_M A + \dim_M B, 1)$ , which is straightforward for sums, remains open for differences.

There are many natural variants and extensions of Question 5.3: one can replace  $A - B$  with a more general expression  $\lfloor \lambda A + \eta B \rfloor$  for any nonzero real numbers  $\lambda, \eta$ , or one can replace  $\dim_M$  with  $\dim_H$ . One can ask about combinations of the form  $\lfloor \lambda A' + \eta B' \rfloor$  for arbitrary subsets  $A'$  and  $B'$  of  $A$  and  $B$ , or one can look only at the positive portion  $(A - B) \cap \mathbb{N}$  of the difference set. Our methods provide an outline for obtaining lower bounds, but upper bounds seem to require a new strategy.

## 5.4 | Analogous results for other notions of discrete dimension

The *upper Banach dimension* (or *upper counting dimension*, cf. [28] and [17]) of a set  $A \subseteq \mathbb{N}_0$  is

$$\dim^* A := \limsup_{N-M \rightarrow \infty} \frac{\log |A \cap [M, N]|}{\log(N - M)}.$$

In general, we only have the inequality  $\dim^* A \geq \overline{\dim}_M A$ , but if  $A \subseteq \mathbb{N}_0$  is  $\times r$ -invariant, then it can be shown that  $\dim_M A = \dim_H A = \dim^* A$ .

**Question 5.4.** Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant, respectively. Is it true that

$$\dim^*(A + B) = \min(\dim^* A + \dim^* B, 1), \text{ and / or}$$

$$\dim^*(A \cap B) \leq \max(\dim^* A + \dim^* B - 1, 0)?$$

Note that the lower bound  $\dim^*(A + B) \geq \min(\dim^* A + \dim^* B, 1)$  follows from Theorem C using the fact that  $\dim^* \geq \overline{\dim}_M$ .

There are several other ways to define natural notions of dimensions for subsets of  $\mathbb{N}_0$ . Barlow and Taylor [5] define, for example, a discrete notion of packing dimension. The main results in this article suggest possible analogs for their discrete packing dimension.

## 5.5 | Polynomial functions of multiplicatively invariant sets

The dimension of the sumset of affine images of multiplicatively invariant sets  $A$  and  $B$  is described in Theorem C. It is natural to ask about the extent to which the results in that theorem might hold for the sumset of images of  $A$  and  $B$  under other functions.

In this subsection, for  $n \in \mathbb{N}$ , denote by  $A^{(n)}$  the set of  $n$ th-powers of elements of  $A$ :  $A^{(n)} := \{a^n \mid a \in A\}$ . The following question is a (special case of a) natural polynomial extension of Theorem C.

**Question 5.5.** Let  $n, m \in \mathbb{N}$ , let  $r, s \in \mathbb{N}$  be multiplicatively independent, and let  $A, B \subseteq \mathbb{N}_0$  be  $\times r$ - and  $\times s$ -invariant, respectively. Is it true that

$$\dim_M \left( A^{(n)} + B^{(m)} \right) = \min \left( \frac{1}{n} \dim_M A + \frac{1}{m} \dim_M B, 1 \right)? \quad (5.2)$$

When  $A = B = \mathbb{N}_0$ , an affirmative answer to Question 5.5 follows from basic facts in number theory. It is easy to see that for any  $A \subseteq \mathbb{N}_0$  for which the Minkowski dimension exists, the set  $A^{(n)}$  has dimension  $\dim_M A^{(n)} = \dim_M A/n$  (however, it is not true in general that  $A^{(n)}$  is  $\times r$ -invariant when  $A$  is). Thus, for arbitrary sets  $A$  and  $B$  that satisfy a natural dimension condition (see footnote), it follows from the discrete version of Marstrand's projection theorem in (1.10) that  $\dim_M (\lfloor \lambda A^{(n)} + \eta B^{(m)} \rfloor)$  is equal to the right-hand side of (5.2) for Lebesgue almost every  $\lambda, \eta > 0$ .

We cannot rule out the possibility that (5.2) holds when  $n, m \geq 2$  for arbitrary sets  $A$  and  $B$  for which the Minkowski dimensions exist. When  $A = B$  and  $n = m = 2$ , equality in (5.2) is an infinitary version of a conjecture attributed to Ruzsa; see [9, Conjecture 5].

## 5.6 | Multiplicatively invariant sets in relation to other arithmetic sets in the integers

In this paper, we are concerned with transversality between  $\times r$ - and  $\times s$ -invariant sets whenever  $r$  and  $s$  are multiplicatively independent. In principle, it makes sense to inquire about transversality (or *independence*) between any two sets that are structured in different ways. To keep the discussion short, we restrict to infinite arithmetic progressions (or congruence classes), the set of perfect squares, and the set of primes.

**Question 5.6.** Let  $A \subseteq \mathbb{N}_0$  be a  $\times r$ -invariant set, and let  $P$  be an infinite arithmetic progression. Is it true that  $\dim_M(A \cap P)$  is either 0 or  $\dim_M(A)$ ?

The answer is yes for restricted digit Cantor sets. In fact, it is proved in [12] that such sets satisfy “good equidistribution properties” in residue classes.

More generally, one could ask about the sum or the intersection of a  $\times r$ -invariant set and the image of an arbitrary polynomial with integer coefficients, for instance, the set of perfect squares,  $S = \{n^2 \mid n \in \mathbb{N}_0\}$ . Note that  $\dim_M S = 1/2$ .

**Question 5.7.** Let  $A \subseteq \mathbb{N}_0$  be a  $\times r$ -invariant set. Is it true that

$$\dim_M(A + S) = \min(\dim_M A + 1/2, 1)$$

and/or

$$\overline{\dim_M(A \cap S)} \leq \max(\dim_M A - 1/2, 0)?$$

Note that the first expression in this question is a special case of the equality in Question 5.5. In a similar vein, one can ask about intersections with the set of prime numbers,  $\mathbb{P}$ . Note that  $\dim_M \mathbb{P} = 1$ .

Maynard showed in [34] that the answer to Question 5.8 is positive when  $A$  is a restricted digit Cantor set where the number of restricted digits is small enough with respect to the base. In fact, he obtains a Prime Number Theorem in such sets, which is stronger than simply  $\dim_M(A \cap \mathbb{P}) = \dim_M A$ . Question 5.8 is open for general restricted digit Cantor sets, and may be very difficult in general. The methods in this paper do not appear to shed new light on this line of inquiry.

## 5.7 | Transversality of multiplicatively invariant sets in the $rs$ -adics

The  $rs$ -adics is a non-Archimedean regime in which it is easy to ask questions analogous to those asked in this work. Furstenberg proved in [15, Theorem 3] an analog of Theorem 1.1 in the  $rs$ -adics.

Following Furstenberg, note that the maps  $\mathfrak{R}_r$  and  $\mathfrak{R}_s$ , with domains extended to  $\mathbb{Z}$ , are uniformly continuous with respect to the  $rs$ -adic metric on  $\mathbb{Z}$ , and therefore extend to continuous transformations of the set of  $rs$ -adic integers,  $\mathbb{Z}_{rs}$ . As a compact metric space, there is a natural Hausdorff dimension to measure the size of subsets of  $\mathbb{Z}_{rs}$ . Let us call a set  $X \subseteq \mathbb{Z}_{rs} \times r\text{-invariant}$  if it is closed and  $\mathfrak{R}_r X \subseteq X$ .

**Question 5.9.** Let  $r$  and  $s$  be multiplicatively independent positive integers, and let  $X, Y \subseteq \mathbb{Z}_{rs}$  be  $\times r$ - and  $\times s$ -invariant sets, respectively. Is it true that

$$\begin{aligned} \dim_H(X + Y) &= \min(\dim_H X + \dim_H Y, \dim_H \mathbb{Z}_{rs}), \text{ and / or} \\ \dim_H(X \cap Y) &\leq \max(\dim_H X + \dim_H Y - \dim_H \mathbb{Z}_{rs}, 0)? \end{aligned}$$

The upper bound on  $\dim_H(X \cap Y)$  in the previous question was conjectured by Furstenberg in [15, Conjecture 3]. A positive answer to these questions would bring transversality results in the  $rs$ -adics in line with those in the real and integer settings.

## ACKNOWLEDGMENTS

The authors extend a debt of gratitude to Pablo Shmerkin and Mark Pollicott, whose insightful questions led to improvements in early formulations of Theorem C, and to Sam Chow for help with Section 5.5. We also thank Vicente Saavedra Araya who pointed out a mistake in an earlier draft of this paper. The third author is supported by the [Swiss National Science Foundation](#) under grant number TMSGI2-211214.

## JOURNAL INFORMATION

The *Journal of the London Mathematical Society* is wholly owned and managed by the London Mathematical Society, a not-for-profit Charity registered with the UK Charity Commission. All surplus income from its publishing programme is used to support mathematicians and mathematics research in the form of research grants, conference grants, prizes, initiatives for early career researchers and the promotion of mathematics.

## REFERENCES

1. 1. T. Austin, *A new dynamical proof of the Shmerkin-Wu theorem*, J. Mod. Dyn. **18** (2022), 1–11.
2. 2. W. D. Banks, A. Conflitti, and I. E. Shparlinski, *Character sums over integers with restricted  $g$ -ary digits*, Illinois J. Math. **46** (2002), no. 3, 819–836.
3. 3. W. D. Banks and I. E. Shparlinski, *Arithmetic properties of numbers with restricted digits*, Acta Arith. **112** (2004), no. 4, 313–332.

1. 4. M. T. Barlow and S. J. Taylor, *Fractional dimension of sets in discrete spaces*, J. Phys. A **22** (1989), no. 13, 2621–2628. With a reply by Jan Naudts.
2. 5. M. T. Barlow and S. J. Taylor, *Defining fractal subsets of  $\mathbb{Z}^d$* , Proc. London Math. Soc. (3) **64** (1992), no. 1, 125–152.
3. 6. C. J. Bishop and Y. Peres, *Fractals in probability and analysis*, Cambridge Studies in Advanced Mathematics, vol. 162, Cambridge University Press, Cambridge, 2017.
4. 7. S. A. Burrell and H. Yu, *Digit expansions of numbers in different bases*, arXiv e-prints, arXiv:1905.00832, 2019.
5. 8. J. W. S. Cassels, *On a problem of Steinhaus about normal numbers*, Colloq. Math. **7** (1959), 95–101.
6. 9. J. Cilleruelo and A. Granville, *Lattice points on circles, squares in arithmetic progressions and sumsets of squares*, Additive combinatorics, CRM Proc. Lecture Notes, vol. 43, Amer. Math. Soc., Providence, RI, 2007, pp. 241–262.
7. 10. T. Dupuy and D. E. Weirich, *Bits of  $3^n$  in binary, Wieferich primes and a conjecture of Erdős*, J. Number Theory **158** (2016), 268–280.
8. 11. P. Erdős, *Some unconventional problems in number theory*, Math. Mag. **52** (1979), no. 2, 67–70.
9. 12. P. Erdős, C. Mauduit, and A. Sárközy, *On arithmetic properties of integers with missing digits. I. Distribution in residue classes*, J. Number Theory **70** (1998), no. 2, 99–120.
10. 13. J. M. Fraser, D. C. Howroyd, and H. Yu, *Dimension growth for iterated sumsets*, Math. Z. **293** (2019), no. 3–4, 1015–1042.
11. 14. H. Furstenberg, *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation*, Math. Systems Theory **1** (1967), 1–49.
12. 15. H. Furstenberg, *Intersections of Cantor sets and transversality of semigroups*, Problems in analysis (Sympos. in honor of Salomon Bochner, Princeton Univ., Princeton, N.J., 1969), Princeton University Press, Princeton, NJ, 1970, pp. 41–59.
13. 16. H. Furstenberg, *Ergodic fractal measures and dimension conservation*, Ergodic Theory Dynam. Systems **28** (2008), no. 2, 405–422.
14. 17. D. Glasscock, *Marstrand-type theorems for the counting and mass dimensions in  $\mathbb{Z}^d$* , Combin. Probab. Comput. **25** (2016), no. 5, 700–743.
15. 18. D. Glasscock, J. Moreira, and F. K. Richter, *A combinatorial proof of a sumset conjecture of Furstenberg*, arXiv e-prints, arXiv:2107.10605, 2021.
16. 19. M. Hochman, *Dimension theory of self-similar sets and measures*, Proceedings of the International Congress of Mathematicians—Rio de Janeiro 2018. Vol. III. Invited lectures, World Sci. Publ., Hackensack, NJ, 2018, pp. 1949–1972.
17. 20. M. Hochman and P. Shmerkin, *Local entropy averages and projections of fractal measures*, Ann. of Math. (2) **175** (2012), no. 3, 1001–1059.
18. 21. M. Hochman and P. Shmerkin, *Equidistribution from fractal measures*, Invent. Math. **202** (2015), no. 1, 427–479.
19. 22. B. Host, *Nombres normaux, entropie, translations*, Israel J. Math. **91** (1995), no. 1–3, 419–428.
20. 23. A. Iosevich, M. Rudnev, and I. Uriarte-Tuero, *Theory of dimension for large discrete sets and applications*, Math. Model. Nat. Phenom. **9** (2014), no. 5, 148–169.
21. 24. T. Jordan and A. Rapaport, *Dimension of ergodic measures projected onto self-similar sets with overlaps*, Proc. London Math. Soc. (3) **122** (2021), no. 2, 191–206.
22. 25. S. Konyagin, C. Mauduit, and A. Sárközy, *On the number of prime factors of integers characterized by digit properties*, Period. Math. Hungar. **40** (2000), no. 1, 37–52.
23. 26. S. Konyagin, *Arithmetic properties of integers with missing digits: distribution in residue classes*, Period. Math. Hungar. **42** (2001), no. 1–2, 145–162.
24. 27. J. C. Lagarias, *Ternary expansions of powers of 2*, J. London Math. Soc. (2) **79** (2009), no. 3, 562–588.
25. 28. Y. Lima and C. G. Moreira, *A Marstrand theorem for subsets of integers*, Combin. Probab. Comput. **23** (2014), no. 1, 116–134.
26. 29. D. Lind and B. Marcus, *An introduction to symbolic dynamics and coding*, Cambridge University Press, Cambridge, 1995.
27. 30. E. Lindenstrauss, *p-adic foliation and equidistribution*, Israel J. Math. **122** (2001), 29–42.
28. 31. E. Lindenstrauss, D. Meiri, and Y. Peres, *Entropy of convolutions on the circle*, Ann. of Math. (2) **149** (1999), no. 3, 871–904.
29. 32. J. M. Marstrand, *Some fundamental geometrical properties of plane sets of fractional dimensions*, Proc. London Math. Soc. (3) **4** (1954), 257–302.

1. 33. P. Mattila, *Geometry of sets and measures in Euclidean spaces*, Cambridge Studies in Advanced Mathematics, vol. 44, Cambridge University Press, Cambridge, 1995. Fractals and rectifiability.
2. 34. J. Maynard, *Primes with restricted digits*, Invent. Math. **217** (2019), no. 1, 127–218.
3. 35. M. Mendès France, *Sur les décimales des nombres algébriques réels*, Seminar on Number Theory, 1979–1980 (French), Univ. Bordeaux I, Talence, 1980, pp. Exp. No. 28, 7.
4. 36. J. Naudts, *Dimension of discrete fractal spaces*, J. Phys. A **21** (1988), no. 2, 447–452.
5. 37. J. Naudts, *Reply to a paper by Martin T. Barlow and Samuel J. Taylor*, J. Phys. A **22** (1989), no. 13, 2627–2628.
6. 38. OEIS Foundation Inc, *The on-line encyclopedia of integer sequences*, <http://oeis.org/A146025>, 2020.
7. 39. W. M. Schmidt, *On normal numbers*, Pacific J. Math. **10** (1960), 661–672.
8. 40. P. Shmerkin, *On Furstenberg’s intersection conjecture, self-similar measures, and the  $L^q$  norms of convolutions*, Ann. of Math. (2) **189** (2019), no. 2, 319–391.
9. 41. T. Tao and V. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Mathematics, vol. 105, Cambridge University Press, Cambridge, 2006.
10. 42. P. Walters, *An introduction to ergodic theory*, vol. 79, Graduate Texts in Mathematics, Springer, New York-Berlin, 1982.
11. 43. M. Wu, *A proof of Furstenberg’s conjecture on the intersections of  $\times p$ - and  $\times q$ -invariant sets*, Ann. of Math. (2) **189** (2019), no. 3, 707–751.
12. 44. H. Yu, *A higher dimensional version of Furstenberg’s intersection problem and additive properties of numbers with restricted digits*, arXiv e-prints, arXiv:2004.05926, 2020.
13. 45. H. Yu, *Additive properties of numbers with restricted digits*, arXiv e-prints, arXiv:2004.05926, 2020.
14. 46. H. Yu, *Fractal projections with an application in number theory*, arXiv e-prints, arXiv:2004.05924, 2020.
15. 47. H. Yu, *An improvement on Furstenberg’s intersection problem*, Trans. Amer. Math. Soc. **374** (2021), no. 9, 6583–6610.