# SYMBOLIC DYNAMICS II. STURMIAN TRAJECTORIES.\*

By Marston Morse and Gustav A. HEDLUND.

1. Introduction. In a recent paper' we initiated a theory of symbolic dynamics. In this theory we consider unending sequences of symbols or symbolic trajectories and devote attention to those properties of symbolic trajectories which are suggested by dynamical considerations. A symbolic trajectory is formed from symbols taken from a finite set of generating symbols subject to certain rules of admissibility. In SD admissibility conditions were formulated of such generality that the resulting symbolic trajectories include in particular those which arise in the geodesic problem on surfaces which satisfy the condition of uniform geodesic instability.

However, no surface of the topological type of a torus satisfies the condition of uniform geodesic instability and the admissibility conditions of SD do not include those which arise in the case of the torus.

In the present paper we consider a class of symbolic trajectories formed from two generating symbols subject to admissibility conditions defined by a simple comparison property. These are the symbolic trajectories which characterize the geodesics on a flat torus. They may be used to characterize the distribution of the zeros of the solutions of a differential equation of the form y"' + f(x)y =0, where f(x) is a periodic function of x We term the tra jectories of this class Sturmian. A first fundamental result is as follows:

Sturmian trajectories possess certain numerical characteristics, namely, a frequency, a pole, and a type index, and admit mechanical constructions uniquely determined by these characteristics.

There are three types of Sturmian trajectories,—irrational, skew and periodic. The trajectories of irrational type are recurrent but not periodic; those of skew type are not recurrent. The recurrency function of a recurrent Sturmian trajectory is completely determined by the frequency @ of the trajectory and may be denoted by R(n,a). We introduce the variable =a(1+ a)". Let C./D, be the convergents in .a continued fraction representation of y. We have the following fundamental theorem:

<sup>\*</sup>Received June 19, 1939.

<sup>\*</sup>Cf. Morse and Hedlund. (References will be found in the bibliography at the end of the paper.) This paper will hereafter be referred to as SD. Numerous references will be found in the bibliography at the end of SD.

When «@ is irrational, R(n,«) increases by unity when n increases from n—1 to n except whenn = D,,v=0,1,---. For these exceptional values of n we have the relation

$$R(D_{\nu}, \alpha) = D_{\nu+1} + 2D_{\nu} - 1$$
  $(\nu = 0, 1, 2, \cdots)$ 

starting with v=1 in the special case Dy) = D,.

The preceding theorem thus gives a simple mode of evaluating R(n, «) when @ is irrational. Previous to this the only non-periodic recurrent trajectory of which the recurrency function had been determined was the Morse recurrent trajectory (cf. SD §8).

The evaluation of R(n,«) permits various extensions of our knowledge of recurrency functions. In particular we are able to solve one of the problems posed at the end of SD. We had shown in SD § 7 that if R(m) is the recurrency function of a general non-periodic recurrent trajectory, lim inf R(n)/n = 2. The results of the present paper show that the constant 2 cannot be replaced by a greater constant.

The proper choice of « yields a recurrency function R(n,«) such that

$$R(n,\alpha) < \frac{5 + \sqrt{5}}{2} n$$

with R(n,«) becoming infinite more slowly than for any other previously known non-periodic trajectory. A final result on the asymptotic behavior of R(n,«) is as follows. Let ¢(a) be a positive monotonically increasing function of w defined for « > 0. As n becomes infinite the lim. sup. of

$$\frac{R(n,\alpha)}{n\phi\ (\log n)}$$

is finite or infinite for almost all values of « according as the series

$$\sum_{n=1}^{\infty} \frac{1}{\phi(n)}$$

converges or diverges. In particular the lim. sup. of

$$\frac{R(n,\alpha)}{n\log n}$$

is infinite for almost all values of n while the lim. sup. of

$$\frac{R(n,\alpha)}{n(\log n)^c} \qquad (c>1)$$

|

is zero for almost all values of «.

|

The results of this paper and its predecessor will presently be given its appropriate dynamical setting (cf. G. D. Birkhoff) in terms of trajectories on a space form.

### I. CLASSIFICATION AND REPRESENTATION.

2. The comparison condition and general theorems. We shall consider sequences X of two symbols a and b of the forms

(2.1) 
$$\cdots aB_{-1}aB_0aB_1a \cdots,$$

$$(2.2)' \qquad aB_raB_{r+1}a \cdots.$$

$$(2.2)'' \cdot \cdot \cdot aB_{r-1}aB_ra,$$

$$(2.3) aB_r a \cdot \cdot \cdot aB_s a (r \leq s),$$

in which  $B_n$  is a finite block of b's. We admit that  $B_n$  may be the null set. We term  $B_n$  the cell of X of index n, and term X a cell-sequence. A cell-sequence X of the form (2.1), (2.2) or (2.3) will be respectively termed a cell-series, a cell-beam or a chain. A chain which contains n cells will be termed an n-chain. If the chain (2.3) appears in X it will be termed the chain [r,s] of X.

Two cell-series (cell-beams) X and Y will be regarded as *identical* if and only if the cells of X and Y have the same index range and if cells with the same index are identical. On the other hand, two n-chains of the form

$$aB_{p+1}a \cdot \cdot \cdot aB_{p+n}a,$$
  
 $aB'_{q+1}a \cdot \cdot \cdot aB'_{q+n}a,$ 

will be regarded as identical if and only if

$$B_{p+i} = B'_{q+i}$$
  $(i, = 1, 2, \cdots, n).$ 

The number of symbols b in an n-chain x will be called the b-length of x. We shall be concerned with cell-sequences X which satisfy the following condition.

C. Under Condition C the b-lengths of any two n-chains of X with the same n shall differ by at most one.

We term this condition the *comparison condition*. Cell-sequences which satisfy the comparison condition will be called *Sturmian*. As we shall see, Sturmian sequences appear in the theory of linear second order differential equations.

Theorem 2.1. The b-lengths  $b_m$  and  $b_n$  of arbitrary m- and n-chains of a Sturmian chain satisfy the relation

$$(2.4) n(b_m+1) > m(b_n-1).$$

We shall give an inductive proof of the theorem, first noting that (2. 4) holds when m =n=1. Let N be any positive integer at most the maximum of m and n in the theorem. We assume the truth of (2.4) for n and m both less than NV, and shall prove that (2.4) holds when m and n are at most N. Since (2.4) holds for m =n, there remain two cases to consider.

Case I. N=m>n. We here set m=pn-+q withOSq<n. An m-chain x may be regarded as a sequence of p successive n-chains followed by a q-chain, two successive chains having a symbol a in common. The b-lengths of our p n-chains are each at least b, —1 so that

$$(2.5) b_m \ge p(b_n - 1) + b_q$$

where bg is the b-length of the final qg-chain of z We are assuming that (2.4) holds when m and n are both less than JN, so that

$$(2.6) n(b_q+1) > q(b_n-1).$$

Adding 1 to both members of (2.5) and multiplying by n we find that

$$(2.7) n(b_m+1) \ge np(b_n-1) + n(b_q+1).$$

Upon using (2.6), (2.7) takes the form (2.4) and the proof is complete in Case I.

Case II. N=n>m. Setn=pm+qwithhOSq<m. Essentially as in Case I we find that

$$(2.8) b_n \leq p(b_m + 1) + b_q,$$

where by, is the b-length of an arbitrary n-chain y and bg is the b-length of the final g-chain of y. By virtue of our inductive hypothesis

$$(2.9) m(b_q-1) < q(b_m+1).$$

Subtracting 1 from both members of (2.8), then multiplying by m and using (2.9), relation (2.4) results again as in Case I.

The proof of the theorem is complete.

THEOREM 2.2. If by ts the b-length of an arbitrary n-chain of a Sturmian beam or series, then b»/n tends to a finite limit « as n becomes infinite.

It follows from (2.4) that

$$\left| \frac{b_n}{n} - \frac{b_m}{m} \right| < \frac{1}{m} + \frac{1}{n}$$

and the theorem follows directly.

We term «a the frequency of the Sturmian beam or series. When «= 0 we set 8 = 1/a and term £ the corresponding rotation number. When « = 0, B shall be « by convention.

When X is a Sturmian chain we shall set

(2.10) 
$$\alpha' = \max \left[ \frac{b_m}{m} - \frac{1}{m} \right], \quad \alpha'' = \min \left[ \frac{b_m}{m} + \frac{1}{m} \right],$$

bm ranging over all b-lengths of m-chains of 1.

THEOREM 2.3. (a) A necessary and sufficient condition that a cellsequence T be Sturmian is that there exist a constant a=0 such that the b-lengths by of n-chains of T satisfy one of the two following sets of conditions for each n:

$$(2.11)' n\alpha - 1 < b_n \le n\alpha + 1,$$

$$(2.11)'' n\alpha - 1 \leq b_n < n\alpha + 1.$$

(b) If T is a Sturmian chain, conditions (2.11) are satisfied tf and only if a is on the interval o Sa a", the right and left equalities prevailing in (2.11) at most when a=" and @ respectively. (c) If T is a Sturmian beam or series, (2.11) is satisfied if and only if « ws the frequency.

The conditions (2.11)' or the conditions (2.11)" are sufficient that T be Sturmian since there are at most two integral values of by» which satisfy (2.11)' or (2.11)" respectively for a given n, and these integral values differ by at most one.

To prove the conditions (2.11) necessary we suppose 7' Sturmian.

We begin with the case in which 7' is a chain. It follows from (2.4) that

$$\frac{b_m}{m} - \frac{1}{m} < \frac{b_n}{n} + \frac{1}{n} ,$$

so that a' < @". Moreover a' = 0 except in the trivial case in which bm = 0 for each m. It is easily seen that (2.11) holds for o& <a<a@". For in such a case

$$(2.13) n\alpha + 1 > n\alpha' + 1 \ge n \left[ \frac{b_n}{n} - \frac{1}{n} \right] + 1 = b_n.$$

Similarly

$$(2.14) n\alpha - 1 < n\alpha'' - 1 \le n \left[ \frac{b_n}{n} + \frac{1}{n} \right] - 1 = b_n$$

For & <a<«@"', (2.11) thus holds with the equalities excluded. It is also clear from (2.13) and (2.14) that (2.11)' holds when «=a and (2.11)" when a=" but that (2.11)' does not hold in general when a=" nor (2.11)" when «=

The preceding analysis includes a proof of (b), as well as a proof of the necessity of (2.11) when T is a finite chain.

@

We come to the case in which 7 is a Sturmian beam or series with frequency a That bm = ma-+ 1 follows at once from (2.12) upon letting n become infinite. Similarly we see from (2.12) that b, = na — 1 upon letting m become infinite. The conditions (2.11) taken as a whole are accordingly satisfied by 7. But it is impossible that bm = ma-+1 and bra = na—1 for the same beam or cell-series 7. For in such a case we find that

$$m(b_n+1)=n(b_m-1),$$

contrary to (2.4). Thus conditions (2.11) are necessary in one of the two forms.

That (2.11) holds at most when @ is the frequency follows upon dividing the respective members of (2.11) by » and letting n become infinite.

The proof of the theorem is complete.

3. The classification of Sturmian beams and series according to frequencies. Let f& be a Sturmian beam with a rational frequency # When a >0 we set «—4gq/p where q¢ and p are relatively prime integers. When == ( we understand that g = 0 and p=—1.

Lemma 3.1. In a Sturmian beam R with a rational frequency q/p, there cannot exist two p-chains with b-lengths different from q, with different cell indices.

The lemma is illustrated by the Sturmian series

$$(3.1) \cdot \cdot \cdot aB_{-1}aB_0aB_1a \cdot \cdot \cdot$$

in which the cell-series obtained by omitting Boa is periodic with cell lengths elternatingly 2 and 3, starting with b(B,) = 3. The b-length of Bo shall be 3. Here p= 2, qg=5. The 2-chains in general have the b-length q=5. But the 2-chain aB,aB,a has the b-length 6.

We come to the proof of the lemma.

The b-lengths by of p-chains of FR satisfy (2.11)' or (2.11)". We consider the case in which (2. 11)' is satisfied. Then bp must be q or gq +1.

We suppose the lemma false. There then exist two p-chains x and y of R with b-lengths ¢g+ 1 and with different cell indices. Without loss of generality we can suppose that x precedes y in R. Let w be the m-chain of RF with z as its initial p-chain and y its terminal p-chain. We distinguish two cases: Casel. m=2p; Case Il. p< m < 2p.

Case I. Let z be the subchain of w whose cells are not cells of 2 or y, and suppose that z is an r-chain. We understand that r may be zero. Let b, and bm be the b-lengths of z and w respectively. We have m = 2p-+r and

bm = by + 2q¢ +2. Upon applying (2. 11)' to and to bm respectively, we find that

$$(3.2) \frac{rq}{p} - 1 < b_r \leq \frac{rq}{p} + 1,$$

(3.3) 
$$(2p+r)\frac{q}{p}-1 < b_r+2q+2 \le (2p+r)\frac{q}{p}+1.$$

Upon subtracting 2q from each member of (3.3) we see that (3.2) is satisfied with b, replaced by 6, + 2. Since this is impossible we infer that Case I is impossible.

Case II. Let z be the subchain of w whose cells occur in both a and y, and suppose that z is an r-chain. Let b, and bm be the b-lengths of z and w respectively. We have m = 2p—r and bm =2q +2—l,. Upon applying (2. 11)' to b, and bm respectively, we obtain (3.2) and the relation

$$(3.3)' (2p-r)\frac{q}{p}-1 < 2q+2-b_r \le (2p-r)\frac{q}{p}+1.$$

Upon formally adding the respective members of (3.2) and (3. 3)' we obtain the relation

$$-2 < 2 \le 2$$

from which we infer that the equality holds in (3.2). Hence r must be a multiple of p. But this is impossible if p< < 2p. Thus Case II is equally impossible.

The case where (2.11)" holds is similarly treated, and the proof is complete.

A Sturmian beam or series will be said to have the cell-period p if its cells satisfy the relation

$$(3.4) B_{i+p} = B_i$$

for each admissible 7.

THEOREM 3.1. A periodic Sturmian series T or beam R with rational frequency «= 4q/p, where\*® (q,p) =1, has the minimum cell-period p. The b-lengths by of its n-chains satisfy the condition

$$(3.5) n\alpha - 1 < b_n < n\alpha + 1,$$

assuming each integral value bn which satisfies (3.5).

The p-chains of 7 have the constant b-length g. Otherwise there would be infinitely many p-chains with different cell-indices and with b-lengths different from g contrary to Lemma 3.1. Hence 7 has the cell-period p.

<sup>2</sup>The notation (q,p) =1 shall mean that q and p are relatively prime integers.

f

Let s be an arbitrary cell-period of T and let r be the b-length of an s-chain of 7. Then

$$\alpha = \frac{r}{s} = \frac{q}{p}$$

This is possible only if s is a multiple of p. Hence p is the minimum cellperiod of 7.

That (3.5) is satisfied will follow from (2.11) once the equality signs are excluded from (2.11). But an equality can hold in (2.11) only if na is an integer or zero, and this implies that n is a multiple of p. When n= rp, bn =1q since a p-chain of 7' has the b-length q, and we conclude that bn = 12. Hence the equality never prevails in (2.11) and (3.5) holds as stated.

To see that b» assumes each integral value which satisfies (3.5) we first note that when n is a multiple of p, na is the only value of by» which satisfies (3.5). There remains the case where 1 is not a multiple of p. But if for the given n, b, had but one value, n would be a period of 7, and hence a multiple of p, contrary to hypothesis. Hence b, assumes each integral value which satisfies (3.5).

A similar proof applies to beams.

The proof of the theorem is complete.

Sturmian series with irrational frequencies will be termed trrational.

THEOREM 3.2. The b-lengths by» of the n-chain of an irrational Sturmian series with frequency « salisfy the condition

$$(3,6) n\alpha - 1 < b_n < n\alpha + 1,$$

assuming each integral value bn which satisfies (3.6).

The numbers by satisfy (2.11)' or (2.11)" as we have seen. But when @ is irrational the equality can never prevail in (2.11). Moreover, for each n, bn assumes the two values defined by (3.6). Otherwise 7' would have the cell-period n, and hence a rational frequency.

The proof of the theorem is complete.

Sturmian series which have rational frequencies but which are not periodic will be termed skew. The appropriateness of the term will appear later. An example of a skew Sturmian series has already been given in (3.1). Another example 7\* will be given here. To define 7\* we first define a cell-series 7. The beam of Z whose first cell is Bm shall have the cell-period 5. The b-lengths of its cells shall have a period block 21211. The beam of Z whose final cell is Bm-\_, shall also have the cell-period 5. The b-lengths of its ceils shall have a period block 11212. The 6-lengths of cells of Z thus form a sequence

## + + (11212) (11212) (21211) (21211) ---.

To obtain 7\* from Z we replace Bm in Z by a cell of b-length 1. The series T\* is seen to be Sturmian. Its frequency is 7/5.

To analyze skew Sturmian series we introduce several terms. An n-chain of a Sturmian series 7' whose b-length is the maximum or minimum among b-lengths of n-chains of T' will be said to be of maa or min type respectively. A cell B, of 7 will be said to be of max or min type if the chain aB,a is of max or min type respectively.

It follows from Lemma 3.1 that in any skew Sturmian series 7' with frequency q/p there exists one and only one p-chain whose b-length is different from q. This chain will be called the critical chain of T.

THEOREM 3.3. Let T bea skew Sturmian series with critical p-chain C. The beam following (preceding) the initial (final) cell of C has the cellperiod p. The initial cell B of C ts identical with the final cell of C while the cells immediately preceding and following C are identical and opposite in type to B.

Let X and Y be respectively the beams preceding the final and following the initial cell of C. The beams X and Y have the cell-period p since each of their p-chains has the b-length q.

Suppose for simplicity that C is of max type. Let B' be the terminal cell of C. The beams

$$(3.7) aBX, YB'a$$

are not periodic for their terminal p-chains C have b-length q¢-+ 1. All the p-chains in the two beams (3.7) will have the b-length q provided their terminal cells are reduced by a unit in b-length, following which reduction both beams have the cell-period p. The cells thereby replacing B and B' have copies in 7' and must be of minimum type. Hence B and B' are of maximum type and identical.

That the cell preceding (following) C in 7' is of type opposite to B follows from the fact that the beams (3.7) are not periodic.

The case where C is of minimum type is similarly treated.

THEOREM 3.4. The b-length bn of the n-chains of a skew Sturmian serles T with frequency « satisfy one of the conditions (2.11). Condition (2.11)' {(2.11)"} is satisfied if the critical chain is of max type {min type}. The integers b, assume all integral values satisfying (2.11)' {(2.11)"}.

That the numbers bn satisfy one of the conditions (2.11)' or (2.11)" follows from Theorem 2.3. Let us suppose that the conditions (2.11)' are satisfied. Since 7 is not periodic, b» must assume two distinct values for each

positive integer n. Corresponding to a given integer n there are only two integral values which satisfy (2.11)' and it follows that  $b_n$  must assume all integral values which satisfy (2.11)'. If  $\alpha = q/p$ , where (q, p) = 1, then  $b_p = q$  or q + 1. The critical p-chain of T must have b-length q + 1 and hence is of max type.

Analogous arguments hold if the integers  $b_n$  satisfy (2.11)" and the proof of the theorem is complete.

CONDITION A. A set of m-chains will be said to satisfy Condition A if, n being any positive integer not exceeding m, the b-lengths of the sub n-chains of the given set of m-chains assume at most two values.

Lemma 3.2. If a set of m-chains satisfies Condition A, the number of chains in the set cannot exceed m + 1.

If X and Y are m- and n-chains respectively, XY shall mean the (m + n)-chain whose first m-chain and last n-chain are X and Y respectively.

The lemma is obviously true if m=1. We assume the lemma true for integers not exceeding m-1 and prove that the lemma holds for the integer m>1. If the lemma were not true there would exist a set of m+2 different m-chains satisfying Condition A. Let us denote such a set by

$$C_1, C_2, \cdots, C_{m+2}.$$

By the hypothesis of the induction, this set contains at most two different 1-chains B and  $B^*$  and therefore the set can be written in the form

(C) 
$$C_1 = D_1 B_1, \cdots, C_{m+2} = D_{m+2} B_{m+2},$$

where  $B_i$ ,  $i = 1, 2, \dots, m + 2$ , is either B or  $B^*$  and the chains of the set

$$(D) D_1, D_2, \cdots, D_{m+2}$$

are (m-1)-chains. By the hypothesis of the induction, there can be at most m different (m-1)-chains in the set (D). Since the members of the set (C) are assumed to be all different, there cannot be three identical (m-1)-chains in the set (D). It follows that there are at least two pairs in the set (D) such that members of the same pair are identical. We can assume the notation so chosen that

$$D_1 = D_2, \quad D_3 = D_4,$$
  $C_1 = D_1 B, \quad C_2 = D_1 B^*, \quad C_3 = D_3 B, \quad C_4 = D_3 B^*.$ 

Since the members of the set (C) are all different, it follows that  $D_1$  and  $D_3$  must differ in some cell and can be written in the form

$$D_1 = E_1 B_1 F_1, \quad D_3 = E_3 B_3 F_1,$$

where /7,, F;, FH; are chains, while one of the pair B,, B; is B and the other is B\*, The chains

$$B_1F_1B$$
,  $B_1F_1B^*$ ,  $B_3F_1B$ ,  $B_3F_1B^*$ 

are subchains of the given set of m-chains. These four chains contain the same number of cells and their b-lengths assume three different values. From this contradiction we infer the truth of the lemma.

LeMMA 3.3. Corresponding to a gwen constant «= 0 the set of Slurmian chains satisfying (2.11)' {(2.11)"} contains at most n +1 different n-chains.

For the set of Sturmian n-chains satisfying (2.11)' {(2.11)"} is a set satisfying Condition A and it follows from Lemma 3.2 that there can be at most » + 1 different n-chains in the set.

Let 7 be a Sturmian series and r an integer, positive, negative or zero. The Sturmian series 7" which results upon adding r to the index of each cell of T will be said to be similar to T. We write T'~ T.

| |

THEOREM 3.5. A periodic Slurmian serves T {beam R} with frequency a—=q/p, where (q,p) =1, contains n+ 1 different n-chains if 0<n< p and p different n-chains if n= p. Two periodic Sturmian series with the same frequency are similar. | |

The series 7' has the minimum cell-period p (cf. Theorem 3.1). It follows that if n < p, T must contain at least n+ 1 different n-chains, for otherwise (cf. SD § 7; the arguments given in SD concern blocks, but similar arguments apply to chains) 7' would have a cell-period less than p. The b-lengths of the n-chains of 7' satisfy one of the conditions (2.11) and we infer from Lemma 3.3 that 7' contains at most n + 1 different n-chains. Thus T contains n+ 1 different n-chains if 0<n< p. Since the number of different n-chains of 7' is a non-decreasing function of n, T contains at least p different n-chains if n= p. The periodicity of T implies that 7 contains at most p different n-chains.

Let 7 and YT" be periodic Sturmian series with the same frequency a=q/p, =1. The b-lengths of the n-chains of 7' and T" satisfy (3.5) and hence (2.11)'. It follows from Lemma 3.3 that the totality of (p—1)-chains in 7 and 7" form a set containing at most p different (p— 1) chains. But it has been shown that each of the cell-series 7' and T" contains p different (—1)-chains and we infer that 7 and 7" contain the same (p—1) chains. In particular, 7 and 7" contain identical (p—1)-chains and since the b-length of any p-chain of 7 or T" is q, it follows that T and T" contain

H

i

identical p-chains. Since T and 7" are periodic with cell-period p, they are similar.

The proof of the theorem is complete.

THEOREM 3.6. A skew Sturmian series U contains n+ 1 different n-chains for every positive integer n. Two skew Sturmian series with the same frequency and with critical chains of the same b-length are similar.

Let n be a positive integer. Since U is not periodic it must contain at least n + 1 different n-chains and it follows from Theorem 3.4 and Lemma 3.3 that U contains exactly n + 1 different n-chains.

Let U and V be skew Sturmian series with the same frequency « = q/p, where (q, p) = 1, and with critical p-chains of the same length. The critical p-chains of U and V are either both of b-length q+ 1 or both of b-length q—1. In the former case U and V satisfy (2.11)' and in the latter (2.11)". It follows from Lemma 3.3 that U and V contain the same n-chains and in particular the same critical p-chains. By virtue of the relation of a skew Sturmian trajectory to its critical chain, as given in Theorem 3. 3, we infer that U and V are similar. .

Let X be a cell-series and let Y be the cell-series obtained from X by inverting the order of the indices of the cells of X. We term Y the inverse of X. If X is a Sturmian series, the inverse of Y satisfies Condition C and hence is Sturmian. If the inverse Y of a Sturmian series X is similar to X, we term X symmetric.

CoroLuary. A skew Sturmian series is symmetric.

For if X is a skew Sturmian series, its inverse Y is evidently skew Sturmian with frequency equal to that of X and with critical chain of b-length equal to that of the critical chain of XY. It follows from Theorem 3.6 that Y is similar to X and hence X is symmetric.

|

4

0

THEOREM 3.7. Two irrational Sturmian trajectories with the same frequency contain the same n +-1 different n-chains for each posilwe integer n.

Let T and 7" be irrational Sturmian trajectories with the same frequency a. Since neither 7 nor 7" is periodic, each must contain at least n+ 1 different n-chains for each positive integer n. Since T and T" have the same frequency @ the b-lengths of the n-chains of both T and T" satisfy (3.6) and hence (2.11)'. We infer from Lemma 3.3 that the totality of n-chains in both 7 and 7' cannot consist of more than n + 1 different n-chains. It follows that 7 and 7" contain the same n + 1 different n-chains. The proof of the theorem is complete. ir

4, Mechanical sequences. Let « be a positive real number and c an arbitrary real number. On the real axis — 0 <4<-+ o we introduce the set of points

$$(4.0) \cdot \cdot \cdot, c-2\beta, c-\beta, c, c+\beta, c+2\beta, \cdot \cdot \cdot (\beta=1/\alpha).$$

We term c the pole of this set of points.

Let T'(c, a) {7'(c,«)} denote the cell-series of the form (2.1) in which the 1-th cell B; contains as many 6's as there are points (4.0) in the interval (tc rsi+l}. The b-length of an n-chain of T(c,a) or T'(c,%) is either sn or Ss, + 1, where

$$(4.1) n = s_n \beta + r_n (0 \le r_n < \beta).$$

It follows that 7'(c,«) and T'(c,«) are Sturmian series. Observe that

$$\alpha = \frac{1}{\beta} = \lim_{n \to \infty} \left( \frac{s_n}{n} + \frac{r_n}{n\beta} \right) = \lim_{n \to \infty} \frac{s_n}{n},$$

so that « is the frequency of both T'(c,a) and T'(c, a).

When « = 0 we understand that (4.0) is a null set of points. The corresponding cell-series contains no b's and will be denoted by either T'(c,0) or (é, 9).

If c, = c, mod B the corresponding sets (4.0) are identical and 7'(¢,, «) T'(¢,,%) =T'(c.,a). The set of points congruent to B will be denoted by P(x). The domain of P(x) will be regarded as a circle T. The function P(x) maps the z-axis onto the circle [. In this map the image on I of a neighborhood of a point ¢ on the z-axis will be regarded as a neighborhood of P(c) on T. The circle T will be taken in the sense which corresponds locally to the sense of increasing c. The interval PQ on T, PAQ, shall mean the segment of [ which begins with P and ends with Q, taking in its positive sense, and including P but not Q. When P = Q, the interval PQ shall be the whole of T. We term I the f-circle.

Lemma 4.1. Jf P(r) AP(n+1) and «>0, an m-chain [r,n] of T'(c,«) is of max or min type respectively according as P(c) is on the interval P(r)P(n + 1) or the complementary interval P(n + 1)P(r) of the B-circle. If P(r) =P(n +1) all m-chains have the same b-length.

This follows at once from the conventions upon noting that the type of an m-chain [r,n] of T'(c,a) decreases when P(c) leaves the interval P(r)P(n+ 1) and remains invariant as P(c) varies on this interval, or its complement. In particular, suppose s is an integer between r and n+ 1 inclusive. Suppose P(r) AP(n+1). Then P(s) AP(s +1) whatever

the integer s. As P(c) enters an interval beginning with P(s), P(c) varying in the positive sense on T the cells Bs, and Bs, change their types to min and max, respectively.

We define the alternate interval PQ, P ~Q, of T as the segment of T which begins with P and ends with Q, taking T in its positive sense, and including Q but not P. When P= Q, the alternate interval PQ shall be the whole of T. The proof of the following lemma is analogous to that of Lemma 4, 1.

Lemma 4.1'. Read Lemma 4.1 with T(c,«) replaced by T'(c,%) and with the term interval replaced by alternate interval.

TuHEorEM 4.1. If a is irrational, two series T(c,a) and T(a, @) {T'(c,«) and T'(a, «)} are identical if and only if c=amod B.

If @ is irrational, the points P(n), (n=1,2,°° +), are everywhere dense on the f-circle T. If mod P(c) ~AP(a). There accordingly exist integers r and n with r<m such that P(c) lies on the interval P(r)P(n +1) of T while P(a) lies on the complementary interval. It follows from Lemma 4.1 that the chains [r,n] of T'(c,«) and T(a,a) are different. If a=c mod B, T(a,a) =T(c,a). The proof of the theorem is complete for the Sturmian series T'(c,a) and T(a,«).

The proof of the theorem for the series T'(c,«) and 7"'(a,a) is similar. The residue intervals. Suppose «—gq/p with q>0, p>O, and (q,p) =1. Let m be an arbitrary integer. Then

$$qm = sp + r, \qquad 0 \le r < p,$$

where s and r are integers. Hence

|

i

$$m = s \frac{p}{q} + \frac{r}{q}.$$

It follows that the numbers r/q with r= 0,1,- -, p—1, form a complete set of residues mod £ of the rational integers, and the point set P(n) on the B-circle T reduces to the set of p points P(r/q). The latter set is identical with the set of points

$$(4.2) P(0), P(1), \cdots, P(p-1)$$

since no two integers for which 0 = n = p—1 are congruent mod £.

The points (4.2) divide the B-circle T into p successive intervals termed residue intervals if the initial but not the terminal point is included in an interval, and the alternate residue intervals if the terminal but not the initial point is included in an interval.

The following theorem is an easy consequence of Lemmas 4. 1 and 4. 1'.

THEOREM 4.2. When «@ is positive and rational, two cell-series T(c, «) {T'(c,a)} are identical and only the corresponding points P(c) le on the same residue interval {alternate residue interval}.

THEOREM 4.3. When @ is irrational, T(a,«) =T'(c,a) if and only if mod B and mod B where m is an integer. If a=c=m mod B£, m an 'ntoger, the corresponding cells of T(a,«) and T'(c, a) are equal except that Bm and By, are of max and min type respectively in T(a,a) and of opposite types in T'(c, a).

If cm mod £, where m is an integer, the number of points of the set (4.0) in the interval 1+ = a2<%1+1 is identical with the number in the interval i< a@Si-+1. Thus the cell By of T'(c,«) is identical with the cell B; of T'(c,a) and T(c,a) =T'(c,a). If a=-mod 8 it follows from Theorem 4.1 that 7'(a,%)=T(c,a) and hence 7'(a,a) =T'(c,«@).

Conversely, let us assume that T'(a,%) =T"'(c,a). Since @ is irrational the points P(n), n =1,2,° + +, are everywhere dense on the f-circle T and by arguments similar to those given in the proof of Theorem 4.1, it is easily shown that mod If c=~m mod the interval contains one more point of the set (4.0) than does the interval m—1S2< m, namely the point m. It follows that the cell Bm\_, is of min type in 7'(a,«%) and of max type in T'(c,a). Similarly, the cell Bm is of max type in 7'(a,«) and of min type in T'(c,a). Thus if T'(a, a) =T(c, a) we must have a==c ~™m mod

The second statement of the theorem follows readily.

The following theorem is easily derived with the aid of Theorem 4. 2.

THEOREM 4.4. When « is positive and rational, the cell-series T (a, «) and T'(c,«) are identical if and only if the residue interval in which P(a) lies, coincides, except for end points, with the allernate residue interval in which P(c) les.

TueorEM 4.5. If is irrational, T(c,%) ~ T (a, «){T'(¢, ~T'(a, «)} if and only if c=a+ pB + q, where p and q are integers.

If c—a+p8+q it follows from Theorem 4.1 that T(c, @) =T(a+q,%). But the chain [r,s] of 7'(a,«) is identical with the chain [r+qs+4q] of T(a+ q,«), independently of the values of r and s, and hence ~T(a+q,a) =T(c, 2).

To prove the converse we assume that 7'(c,a) ~T(a,a). It follows that there exists an integer q such that the cell B; of T'(c,%) is identical with the cell Bi of T(a,«) for all integral values of 1. The cell By of

T(a+q,%) is identical with the cell Bi of T(c,a). Thus T(c,a) =T (a+ q,%) and we infer from Theorem 4.1 that c=a-+q, or c=a-+ pB-+q, where p and q are integers.

A similar proof applies to the pair 7'(c,a) and T'(a,a). The proof of the theorem is complete.

THEOREM 4.6. If @ is rational the cell-series T(c,«) and T'(c,«) are periodic and any two of these cell-series are similar, whatever the value of c.

The periodicity of these cell-series is evident. They are all Sturmian series with the same rational frequency a. It follows from Theorem 3. 5 that any two of these cell-series are similar. The proof of the theorem is complete.

If « is irrational and c4m, mod f where m is an integer, the cell-series T(c,«) and T'(c,a) are identical. 'Thus the class of cell-series 7'(c, «) corresponding to a given value of % includes most of the cell-series T'(c, @). However, as stated in the following theorem, there are exceptions.

THEOREM 4.7. If « is irrational and c=m, mod B, where m is an integer, the cell-sertes T'(c,a) is not similar to any cell-series T (a, a).

Let us suppose that 7'(c,«) and 7'(a,a) are similar. It follows that there exists an integer g such that T(a-+ q,a) =T'(c,«). We infer from Theorem 4.3 that cs4m, mod £, where m is an integer. From this contradiction we infer the truth of the theorem.

The cell-series S(m,a) and S'(m,a). The preceding cell-series T'(c, «) and 7"'(c,«) include no skew Sturmian series. To obtain such cell-series we introduce new mechanical sequences as follows. Let c be a rational integer m and «@ positive and rational. In S(m,«a) the number of b's in By shall equal the number of points of the set (4.0) on the intervals

$$n < x \le n+1$$
,  $m < x < m+1$ ,  $n \le x < n+1$ ,

according asn <m,n=—=m,orn>m. In S'(m,a) the number of b's in Bn shall equal the number of points of the set (4.0) on the intervals

$$n < x \le n+1$$
,  $m \le x \le m+1$ ,  $n < x \le n+1$ ,

according asn<m,n=—=m,orn>m. As a special convention we understand that S'(m,0) shall consist of null cells except that Bm shall be 0b. S(m,0) will not be defined.

THEOREM 4.8. The cell-sequences S(m,a) and S'(m,a) are skew Sturmian with a critical chain of min and max type respectively. The cell Bm is the initial cell of the critical chain of S(m, a) {S'(m, «)}.

In case « = 0, all the cells of S'(m, a) are null save Bm and the theorem is obvious. We accordingly assume that « > 0.

To establish the theorem it is sufficient to show that S {S'} is Sturmian. To that end let 6 be the b-length of an n-chain of § B,. Then @ is the number of points of the set (4.0) on an interval I(S) {1(S')} of length n beginning at the point sr. Various cases arise accord- {S'} whose initial cell is ing to the nature of n according as J includes one, both, or neither of its end points. We represent n in the form

$$n = s_n \beta + r_n, \qquad 0 \le r_n < \beta,$$

and distinguish between the two following cases.

Case I. 1,40. Tere J contains at most one of the points (4.0) as an end point and @=s, or s,-+-1. The comparison Condition C is accordingly satisfied.

Case Il. t=0. When rs4m mod £, no point of (4.0) is at an end point of J and 6=s,. When r=m mod 8, there are points of (4.0) at both points of J(S) {1(S')}. We see that 6s, or s,—1 in S and sp or Sn +1 in S'. The Condition C is accordingly satisfied.

Thus S and S' are Sturmian. They have the frequency a They are not periodic by virtue of the definition of Bm. Moreover S and S' are skew Sturmian with critical p-chain [m,m-+ p—1]. For the b-lengths of this p-chain in S(m,«) or S'(m, a), respectively, are the number of points of the set (4.0) on the intervals

$$m < x < m + q\beta$$
,  $m \le x \le m + q\beta$ ,  $(p = q\beta)$ ,

and in either case are different from q, the length of every other p-chain. Hence Bm is the initial cell of the critical chain of S or 8'.

5. On the representation of Sturmian series by mechanical sequences. The mechanical sequences are Sturmian. We show conversely that any Sturmian series is identical with a properly chosen mechanical sequence.

THEOREM 5.1. A periodic Sturmian series U with frequency « is identical with T(c,«) for suitable choice of c.

If « = 0 the only symbol appearing in U and T(c, 0) is a and the theorem is evident.

We assume where (q,p) =1. According to Theorem 4.6, T'(c,«) is a periodic Sturmian series. Since U and 7'(c,«) are periodic Sturmian series with the same frequency, we infer from Theorem 3.5 that U

—

and T'(c,«) are similar. The series U has the cell-period p and thus there are at most p different Sturmian series which are similar to U and such that no.two are identical. According to Theorem 4. 2, the cell-series T''(c,%) and T'(a,%) are identical only if the points P(c) and P(a) lie on the same residue interval. Since there are p residue intervals corresponding to «= q/p it follows that there are p cell-series 7'(c,%), no two of which are identical. Since all of these cell-series are similar to U, we infer that one of them is identical with U. The proof of the theorem is complete.

THEOREM 5.2. A skew Sturmian series U with frequency « is identical with one of the cell-series S(n,a) or S'(n,a) for suitable choice of the integer n.

In the case « = 0 the cell-series U is evidently identical with S'(m, 0). We assume « = g/p > 0, where (q,p) =1. Let U be a skew Sturmian series with frequency «, with critical chain of min type and with Bm as the initial cell of its critical chain. Then U and S(m,a) are skew Sturmian series with the same frequency and with critical chains of the same b-lengths. 'It follows from Theorem 3.6 that U and S(m,«) are similar. According to Theorem 4. 8, B,, is the initial cell of the critical chain of S(m,a). It follows from Theorem 3.3 that S(m,a) and U are identical.

Similar arguments show that if the critical chain of U is of max type, U is identical with S'(m,«) for suitable choice of m.

Lemma 5.1. An m-chain B whose n-chains satisfy the condition

$$(5.1) n\alpha - 1 < b_n < n\alpha + 1$$

for some « = 0 has a copy in the cell-series T(c,«) for each value of c.

The case « = 0 is trivial since = 0 for each n when «= 0.

If « is irrational the cell series T'(c,«) contains m + 1 different m-chains (cf. Theorem 3.7) whose n-chains satisfy (5.1) (cf. Theorem 3.2). If the m-chains of a set of m-chains satisfy (5.1), they satisfy (2.11)' and are Sturmian. It follows from Lemma 3.3 that the number of different m-chains in such a set cannot exceed m +1. Thus 7'(c,«) contains all m-chains whose n-chains satisfy (5.1) and in particular T'(c,) contains B.

If «—q/p~0, where (q,p) =1, arguments similar to those of the irrational case apply if m <p. It follows from (5.1) that all p-chains of B have b-length q; B is periodic with cell-period p and is completely determined by its initial (p—1)-chain B\* and the integer g. Since T(c, q/p) contains all the p possible (7 —1)-chains whose n-chains satisfy (5.1) (cf. Theorem 3.5 and proof) it contains B\*. But T(c,q/p) is periodic with cellperiod p and each of its p-chains is of b-length q. It follows that T'(c, q/p) contains B.

The proof of the lemma is complete.

THEOREM 5.3. A Sturman series U with irrational frequency a ts identical with T'(c,a) or T'(c,%) for at least one value of c.

Let [r,s:a] denote the chain [r,s] of T(a,«) and let [r,s:a]' denote the chain [r,s] of T'(a,a). If n is any positive integer it follows from Lemma 5. 1 that the chain [— n, n] of U is identical with a chain [—n + pn, n+ pn:c] of T(c,a) and hence that [—n,n] is identical with the chain [—n,n:dn] of T(adn,%) where dn pn. The points P(an) of T have a cluster point P(a) and we can assume the sequence ni, (11, 2,° °°), so chosen that the points dn,,@n,.,° °° vary in one sense on the z-axis and approach «=a as a limit point. With increasing i, the points

(5.2) 
$$a_{n_i} - m\beta$$
,  $\cdots$ ,  $a_{n_i} - \beta$ ,  $a_{n_i}$ ,  $a_{n_i} + \beta$ ,  $\cdots$ ,  $a_{n_i} + m\beta$ , approach the points

$$(5.3) a - m\beta, \cdots, a - \beta, a, a + \beta, \cdots, a + m\beta,$$

respectively, either from the right or from the left. If a=k mod B for no integer /, no point of the set (5.3) is integral. For a given m and 1 sufficiently large the chain [— m, m: dn,] is identical with the chain [— m, m:a]. If i is also chosen so large that mS mj, the chain [—m,m] of U and the chain [— m, m:4n,] are identical. It follows that the chain [— m] of U is identical with the chain [— m,m:a] of T(a,a) for every positive integer m and hence U is identical with T'(a, a).

If a=k mod B, where k& is an integer, and the points (5.2) approach the points (5.3) from the right, the chains [— m, m:an,] and [— m, m: a] are again identical for fixed m and for sufficiently large 1. Again U is identical with T(a,~).

If a=k, mod B, where & is an integer and the points (5.2) approach the points (5.3) from the left it is easily seen that the chain [— m, m: dn, ] and the chain [— m,m:a]' of T'(a,«) are identical for fixed m and for 1 sufficiently large. In this case the chain |[— m, m] of U is identical with the chain [—m,m:a]' of T'(a,a) for every positive integer m. But this implies the identity of U and T'(a, «).

The proof of the theorem is complete.

6. The continuation of Sturmian series. A Sturmian n-chain which appears as a subchain of a Sturmian series 7' will be said to admit T as a Sturmian continuation.

THEOREM 6.1. Each Sturmian chain x admits aleph continuations.

By virtue of Theorem 2.3 there exists an open interval of values of x such that the n-chains of « satisfy the relations (5.1). It follows from Lemma 5.1 that for each such value of « there exists a constant ¢ such that T(c,«) contains a copy of a. If «2 the cell series T(c,x) and T(a, 2') are not identical so that there are aleph Sturmian continuations of .r.

A Sturmian beam whose cells B; are respectively identical with the cells B';, with the same index in a Sturmian series 7' will be said to admit J as a Sturmian continuation.

THEOREM 6.2. Hach Sturmian beam R with irrational frequency x admits at least one and at most two- Sturmian continuations. In the case where R admits different continuations these continuations are identical respectively with the cell-series T(m,«) and T'(m, a) for a suitable choice of the integer m.

If the Sturmian beam F# with irrational frequency admits a Sturmian continuation, we infer from Theorem 5.3 that this continuation is identical with one of the cell series T'(c, a) or T'(c,«) for a suitable choice of c. The Sturmian beam F does not admit two distinct Sturmian continuations of the form T'(c,«) and T(a,a). For T(c,%) and T'(a,«) would then have a common beam and it would follow as in the proof of Theorem 4.1 that c==amod f, and hence T(c, a) =T(a,a). Similarly R admits at most one Sturmian continuation of the form T'(c, «).

Essentially as in the proof of Theorem 5.3, so here it follows that R possesses at least one continuation of the form 7'(c, a) or T'(c,2). If T(c, «) and T'(a,a) are different Sturmian continuations of 2, it would follow as in the proof of Theorem 4.1 that a=cmodf. But since T(c,#) AT'(a, «) we conclude from Theorem 4.3 that c==m mod where m is a suitably chosen integer. But then 7T(c,a) and 7'(a,a) are identical with T'(m, ~) and 7'(m,a) respectively. The proof of the theorem is complete.

THEOREM 6.3. A non-periodic Sturmian beam R with rational frequency a admits a unique Sturmian continuation.

Without loss of generality we can assume that F is of the form

$$aB'_{k}aB'_{k+1}a\cdots$$

If «—4q/p, where (q, p) =1, it follows from Lemma 3.1 that there exists cne and only one p-chain of & whose b-length is different from q. We term this chain the critical chain C of R. Exactly as in the proof of Theorem 3. 3, so here it follows that the beam following the initial cell B'm of C and the chain preceding the terminal cell of C are periodic with cell-period p.

The 6-length of the n-chains of R satisfy one of the conditions (2.11), say (2.11)". The b-lengths of the n-chains of S(m, a) also satisfy (2. 11)" and it follows as in the proof of Theorem 3. 6 that the critical p-chains of R and S(m,«) are identical. That their cells have the same indices follows from our choice of m. In view of the relation of S(m, «) to its critical p-chain as disclosed in Theorem 3.8 and the relation of F to its critical p-chain, we can affirm that 2 appears as a beam of S(m, ) and of no other skew Sturmian series.

In the case where F satisfies (2.11)' similar arguments apply and show that S'(m,«) is the unique continuation of R.

The proof of the theorem is complete.

THEOREM 6.4. A periodic-Sturmian beam R with rational frequency z= > 0 admits three dissimilar Sturmian continuations of which one is periodic, and two are skew with critical chains of different type. If «= 0, R admits two Sturmian continuations of which one is periodic and the other 1s skew.

The proof of Theorem 3.5 shows that if two periodic Sturmian beams have the same frequency « = q/p where (q, p) =1, they have the same cellperiod p and contain the same p-chains. If « > 0, each of the cell-series T(c,«%), S(m,%) and S'(m,«) contains a periodic beam similar to Rk. If ¢ and m are suitably chosen, each of these cell-series will be a continuation of RP. The cell-series 7'(c,a), S(m,a) and S'(m,«) are dissimilar and it follows from Theorems 3.5 and 3.6 that any other Sturmian series with frequency is similar to one of these.

If 2 = 0 it is easily seen that 7'(c,0) and S'(m, 0), where m is a suitably chosen integer, are the only dissimilar Sturmian continuations of 7.

The proof of the theorem is complete.

We distinguish between 7'(c,a) and T'(c,«) by assigning a lype-indexr +-1 or —1 respectively to these series. We can similarly assign a type-index 1 or —1 to the series S(m,@) and S'(m,«) respectively. Thus every Sturmian series 7' possesses a frequency, at least one pole and a type-index. As we have seen, 7' admits a mechanical continuation uniquely determined by these numerical characteristics.

In Part II a class of similar Sturmian series will be called a Sturmian trajectory. We note that the members of such a class admit the same numerical characteristics.

### II, THe RecurRENCY FUNCTION.

7. Sturmian trajectories and rays. We return to the concept of trajectories and J-trajectories of SD, using the preceding symbols a and 6 as

| |

| |

generating symbols. Recall that an I-trajectory A is an indexed sequence of the form

$$(7.1) \cdot \cdot \cdot c_{-2}c_{-1}c_0c_1c_2 \cdot \cdot \cdot$$

in which the symbol ¢c; is a or b. The class of I-trajectories " similar " to A is a trajectory 2 represented by A.

Let x be an m-block of Q. The number of symbols a or b in « will be termed the a-length or b-length respectively of x and written a(z) or b(z). Corresponding to the comparison condition of § 2 we here introduce the following condition.

S. Under Condition S the a-lengths (b-lengths) of two m-blocks with the same m shall differ by at most one.

A trajectory whose blocks satisfy Condition S will be termed a Sturmian trajectory.

Prior to the present section we have been considering Sturmian series. Such series are sequences in which the cells are indexed rather than the symbols a and b. They are accordingly logically distinct from indexed trajectories. In the latter the individual symbols a and b are indexed. Each Sturmian series 7' however defines a trajectory 2 consisting of the symbols a and b appearing in 7 ordered as in T. We shall say that Q is represented by T.

In any Sturmian trajectory at least one of the symbols a or 6 appears infinitely many times preceding and following any given symbol. If in particular the symbol a does not so appear, the trajectory 7' must have one of the two following special forms:

$$(7.2) \qquad \cdots b b b b \cdots,$$

$$(7.3) \cdot \cdot \cdot b b a b b \cdot \cdot \cdot \cdot$$

These trajectories will be called b-trajectories.

The trajectories defined by Sturmian series always include infinitely many a's and so never include the b-trajectories. More precisely, we have the following theorem.

THEOREM 7.1. The trajectories defined by Sturmian series satisfy Condition S and include all such trajectories except the b-trajectories.

Let T be a Sturmian series and let © be the trajectory defined by T. Let a and y be arbitrary m-blocks of 2. Let wu be the chain of maximum a-length in a, and v a chain of minimum a-length in 7 containing y. We see that a(v) Sa(y) + 2, and that a(w) =a(a). If it were true that

$$(7.4) a(y) + 2 \leq a(x),$$

it would follow that a(v) Sa(u) and there would be a subchain of u with the a-length of v. We could then infer from Condition C that

$$(7.5) b(v) \leq b(u) + 1.$$

From (7.4) and (7.5) we find that

$$a(y) + b(v) \le a(x) + b(u) - 1.$$

sut this is impossible since

$$m \le a(y) + b(v), \quad a(x) + b(u) \le m.$$

Relation (7.4) is accordingly false. We infer | a(z) —a(y)| <1. Upon recalling that x and y have the same length m we conclude that | b(x) — b(y)| =1. The trajectory Q thus satisfies S.

Conversely, let Q be an arbitrary Sturmian trajectory which is not a b-trajectory. It is clear that there are no unending sequences of b's in Q. The symbols b of © can therefore be grouped into maximal blocks of symbols h each preceded and followed by a symbol a. There accordingly exists a cellsequence 7' whose symbols a and 6 appear in 7' in their order in Q. It remains to prove that the chains of 7' satisfy Condition C.

Let « and y be two s-chains of T. If b(y) < b(#) —1, the subblock of x obtained by dropping the two terminal a's of « would contain a subblock z of the length of y. Then a(y) —a(z) = 2, contrary to the fact that satisfies Condition S. Hence b(y) = —1. Similarly = b(y) —1. Thus 7' satisfies Condition C,.

We have seen that a Sturmian trajectory 2 which is not a b-trajectory is representable by a Sturmian series 7. The n-chains of 7 will be termed n-chains of 2. It is clear that the class of n-chains of Q is independent of the choice of the Sturmian series 7' representing @.

A non-special Sturmian trajectory 2 will be said to have the frequency z of any Sturmian series 7 representing Q. It is clear that 2 is independent of the choice of Sturmian series 7' representing 2. A special Sturmian trajectory will be said to have the frequency =

A Sturmian trajectory Q defined by an irrational or skew Sturmian series, respectively, will be termed irrational or skew. The special trajectory (7.3) will also be termed skew Sturmian. Sturmian trajectories defined by periodic Sturmian series are periodic in the sense of SD. They include all periodic Sturmian trajectories except (7.2).

A trajectory © is recurrent if corresponding to any positive integer n there exists an integer m such that each m-block of 2 contains a copy of every n-block of Q. The least such value of m is called the n-th recurrency index

R(n) of  $\Omega$  and the function R(n) is termed the recurrency function of  $\Omega$  (cf. SD, p. 827). It is clear that a skew Sturmian trajectory is not recurrent. We shall show that all other Sturmian trajectories are recurrent.

The Sturmian trajectory  $\cdots bbb \cdots$  has the recurrency function R(n) = n. Any other periodic Sturmian trajectory has a finite rational frequency  $\alpha$  and is represented by  $T(0,\alpha)$ . It is clear that  $\Omega$  is recurrent. The recurrency function of  $\Omega$  depends merely on  $\alpha$  and will be denoted by  $R(n,\alpha)$ .

To show that irrational Sturmian trajectories are recurrent we shall need the following lemma.

Lemma 7.1. If  $\Omega$  is a Sturmian trajectory with frequency  $\alpha$  and  $\Omega'$  is a limit trajectory of  $\Omega$ , then  $\Omega'$  is a Sturmian trajectory with frequency  $\alpha$ .

Since  $\Omega'$  is a limit trajectory of  $\Omega$ , every block of  $\Omega'$  appears in  $\Omega$ . Hence  $\Omega'$  satisfies Condition S and is Sturmian. Every *n*-chain of  $\Omega'$  appears in  $\Omega$ , and since the definition of the frequency  $\alpha$  leaves the choice of *n*-chains arbitrary subject to the condition that *n* become infinite, it appears that  $\Omega$  and  $\Omega'$  have the same frequency. The proof of the lemma is complete.

Now consider a Sturmian trajectory  $\Omega$  with irrational frequency  $\alpha$ . Any limit trajectory  $\Omega'$  of  $\Omega$  is Sturmian and has the frequency  $\alpha$ . It follows from Theorem 3.7 that  $\Omega$  and  $\Omega'$  contain the same chains and hence the same blocks. The permutation number P(n) of  $\Omega$  (cf. SD, §6) is accordingly identical with that of  $\Omega'$ , so that  $\Omega$  is a minimal trajectory. A minimal trajectory is recurrent as stated in Theorem 7.2 of SD. Finally, the recurrency function of  $\Omega$  depends only on  $\alpha$ . For the chains and blocks of  $\Omega$  are exactly those of  $T(0,\alpha)$  so that the recurrency function of  $\Omega$  is that of  $T(0,\alpha)$ . We thus have the following theorem.

Theorem 7.2. Any Sturmian trajectory with irrational frequency is recurrent with a recurrency function  $R(n, \alpha)$  uniquely determined by  $\alpha$ .

8. The derivation of Sturmian trajectories. Let  $\Omega$  be a Sturmian trajectory represented by a cell-sequence

$$(8.1) \cdot \cdot \cdot aB_{-1}aB_0aB_1a \cdot \cdot \cdot .$$

Corresponding to  $\Omega$  we introduce a new trajectory  $\Omega'$  with an indexed representation

(8.2) 
$$\cdot \cdot \cdot c_{-2}c_{-1}c_{0}c_{1}c_{2} \cdot \cdot \cdot$$

defined as follows. Let  $c_i = a$  if  $B_i$  is of minimum type, and let  $c_i = b$  if  $B_i$  is of maximum type. If all cells  $B_i$  are of the same type let  $c_i = a$  for all i. The trajectory  $\Omega'$  will be said to be *derived* from  $\Omega$  and the I-representation

(8.2) of Q' will be said to correspond to the representation (8.1) of 2. We proceed with a proof of the following theorem.

THEOREM 8.1. Let Q' bea trajectory derived from a recurrent Sturmian trajectory Q with a frequency a The trajectory Q' is Sturmian and has a frequency

(8.3) 
$$\alpha' = \frac{\omega}{1 - \omega}$$
where  $^3 \omega = \alpha - \lceil \alpha \rceil$ .

Let / be the number of b's in a cell of © of minimum type. Suppose Q represented by (8.1). Let x be an arbitrary n-chain of (8.1) and let y be the corresponding n-block of (8.2). Let bn denote the b-length of x and let nq and n, denote the a-length and b-length respectively of y. Each symbol a in (8.2) corresponds to a cell of (8.1) of b-length k, and each symbol b of (8.2) corresponds to a cell of (8.1) of b-length & +1. Hence

$$b_n = kn_a + (k+1)n_b.$$

But nq + n, =n so that bn may be given the forms

But 
$$n_a + n_b = n$$
 so that  $b_n$  may be given the forms  
(8.4) 
$$b_n = (k+1)n - n_a = kn + n_b.$$

Since (8.1) is a Sturmian series, b, varies by at most one for different n-chains x of (8.1). Hence the values of nq {ny} differ by at most one for different n-blocks y of (8.2). Thus 9' is Sturmian.

It remains to evaluate the frequency @ of 9'. First observe that the symbol a occurs infinitely many times preceding and following each symbol of (8.2) since @ is recurrent. Suppose the block y of (8.2) is an m-chain. Then m = mq— 1 and

$$\alpha' = \lim_{m \to \infty} \frac{n_b}{m} = \lim_{n \to \infty} \frac{n_b}{n_a - 1} = \lim_{n \to \infty} \frac{n_b}{n_a}.$$

Upon making use of (8.4) we see that

|

$$\alpha' = \lim_{n \to \infty} \frac{b_n - kn}{(k+1)n - b_n} = \frac{\alpha - k}{(k+1) - \alpha}.$$

If « is not an integer it follows from (2.11) that & is the least integer such that

$$\alpha - 1 < k < \alpha + 1$$
.

Hence k [a]. If @ is an integer each cell of 2 has the b-length « and ==a%==[]. Hence (8.3) holds as stated.

<sup>\* [</sup>a] is the maximum integer not exceeding a.

Corotiary. If Q is periodic or irrational, then Q is respectively periodic or irrational.

For 9 is recurrent and 2' is rational or irrational according as 2 is rational or irrational.

Let 2 be a recurrent Sturmian trajectory with frequency z and let 9' be the trajectory derived from 2. Since Q is recurrent it has the following property of chain recurrence. Given any positive integer n there exists an integer m such that every m-chain of 2 contains a copy of every n-chain of 0. The least such integer m will be denoted by p(n,a@) and termed the chain recurrency function of Q. If # is the frequency of 9' it is clear that

$$\rho(n,\alpha) = R(n,\alpha') = R\left(n, \frac{\omega}{1-\omega}\right)$$

where = a%—[a]. In particular, if 0=¢< 1, then [2] and o—z so that

(8.5) 
$$\rho(n,\alpha) = R\left(n, \frac{\alpha}{1-\alpha}\right), \qquad (0 \le \alpha < 1).$$

Upon setting

$$\delta = \frac{\alpha}{1 - \alpha}, \qquad (0 \le \alpha < 1)$$

we find that

|

$$\alpha = \frac{\delta}{1+\delta} \,, \qquad (0 \le \delta < \infty)$$

T (!

so that (8.5) takes the form

(8.6) 
$$R(n,\delta) = \rho\left(n, \frac{\delta}{1+\delta}\right), \qquad (0 \le \delta < \infty).$$

The recurrency function R(n,8) of recurrent Sturmian trajectories will accordingly be known. once we have determined the chain recurrency function p(n, %) for 0=a< 1. We proceed with a study of chain recurrency functions.

9. The determination of p(m,) in terms of the functions E(c, ~) and I(n,a). The function p(n, «) is the chain recurrency function of T(c, «) and is independent of c. We shall suppose that @ is irrational inasmuch as the recurrency function of a trajectory with period w is o+n—1 forn Zo. 4 |

We introduce the points

$$(9.0) P(c+1), P(c+2), \cdots, P(c+n), (n \ge 1)$$

on the B-circle T. These points are all distinct since @ is irrational. They determine n non-overlapping intervals PQ on I, where in the special case n=1, PQ and PQ is the whole of fT. (For the conventions concerning intervals PQ see §4.) Let this set of intervals be denoted by /(c, n, 2).

Since the set (9.0) can be obtained from a similar set with ¢ replaced by ¢' by a rotation of I into itself, the lengths of the shortest and longest intervals of I(c,n,«) are independent of ¢ and will be denoted by /(n, %) and L(n, a) respectively. When n is infinite in (9.0) the points (9.0) are everywhere dense on I and it follows that

$$\lim_{n\to\infty} l(n,\alpha) = \lim_{n\to\infty} L(n,\alpha) = 0.$$

Let « be a constant such thatO Ce. Let E(e, a) be the least integer m such that the maximum of the lengths of intervals of J(c, m, «) is at most e. It is clear that /'(«,a) is independent of c in (9.0). We term H(e,a) the ergodic function belonging to a.

Recall that [7,s:c] denotes the chain [r,s] of 7'(c, a).

LEMMA 9.1. A set of n-chains

$$[1, n: a_i],$$
  $(i = 1, 2, \cdots, k),$ 

contains all n-chains of T(c,«) af and only if there is a point of the set P(ai), (1=1,---,k), in each of the intervals of the set 1(0,n +1, @).

An arbitrary n-chain [r,s] of 7T'(c,) is identical with the chain [1,7] of 7' (c—r,«). Hence the n-chains of T'(c,«) are found among the chains [1,] of T(a,a) for suitable choices of a. Observe that two n-chains [1, n] of T(a,a) and 7'(a',a) will be identical if corresponding subchains have the same type. Lemma 4.1 gives the conditions under which two such subchains are of the same type, stating these conditions in terms of the intervals of T defined by the points

$$P(1), \cdots, P(n+1).$$

Lemma 9.1 follows from Lemma 4. 1.

THEOREM 9.1. The chain recurrency function p(n,«) of a recurrent Sturmian trajectory has the value

$$(9.1)$$

We shall begin by proving the following:

(a) If m is an integer which equals the right member of (9.1), then any m-chain « of T(c,%) contains every n-chain of T(c, «).

The m-chain «x is identical with an m-chain [1,m:a] for a suitable choice of a. Since m =n, the chain [1, m:a] contains the n-chains

$$[1, n:a], [2, n+1:a], \cdots, [m-n+1, m:a].$$

These chains are respectively identical with the chains

$$[1, n:a], [1, n:a-1], \cdots, [1, n:a-m+n].$$

According to Lemma 9.1, the set (9.2) contains all *n*-chains of  $T(c, \alpha)$  provided there is a point of the set

(9.3) 
$$P(a), P(a-1), \cdots, P(a-m+n)$$

in each of the intervals of  $I(0, n + 1, \alpha)$ .

By hypothesis in (a)

$$m-n+1=E[l(n+1,\alpha),\alpha]$$

and it follows from the definition of  $E(\epsilon, \alpha)$  that the maximum length of the non-overlapping intervals on  $\Gamma$  defined by the points (9.3) is at most  $l(n+1,\alpha)$ . But the length of the shortest of the intervals  $I(0,n+1,\alpha)$  is  $l(n+1,\alpha)$  and we conclude that there is a point of the set (9.3) in each of the intervals of  $I(0,n+1,\alpha)$ . The set (9.2) and hence [1,m:a] and x contain each n-chain of  $T(c,\alpha)$ . The proof of (a) is complete.

It follows from (a) that when m equals the right member of (9.1)  $\rho(n,\alpha) \leq m$ . Hence

(9.4) 
$$\rho(n,\alpha) \leq E[l(n+1,\alpha),\alpha] + n - 1.$$

We shall now suppose that m is an integer such that

$$(9.5) 0 < m - n + 1 < E[l(n + 1, \alpha), \alpha]$$

and show that there exists an *m*-chain of  $T(c, \alpha)$  which does not contain every *n*-chain of  $T(c, \alpha)$ .

When (9.5) holds there is an interval  $\Delta(a)$  of  $\Gamma$  of length  $l(n-1, \alpha)$  containing none of the points (9.3). By choosing a properly, the interval  $\Delta(a)$  can be brought into coincidence with any given interval of length  $l(n+1,\alpha)$  of  $\Gamma$ . There is an interval  $\Delta^*$  of length  $l(n+1,\alpha)$  in the set  $I(0,n+1,\alpha)$  and we can assume a so chosen that the interval  $\Delta(a)$  coincides with  $\Delta^*$ . But then the set (9.2) of n-chains does not contain all n-chains of  $T(c,\alpha)$  so that the m-chain [1,m:a] does not contain all n-chains of  $T(c,\alpha)$ . But the chain [1,m:a] is identical with an m-chain of  $T(c,\alpha)$ , for the cell-series  $T(c,\alpha)$  and  $T(a,\alpha)$  contain the same set of m-chains. Thus, if (9.5) holds, there is an m-chain of  $T(c,\alpha)$  which does not contain all n-chains of  $T(c,\alpha)$ . We conclude that

(9.6) 
$$\rho(n,\alpha) \ge E[l(n+1,\alpha),\alpha] + n - 1.$$

The theorem follows from (9.4) and (9.6).

10. The evaluation of the recurrency function of Sturmian trajectories. According to (8.6) the recurrency function  $R(n, \alpha)$  of a recurrent Sturmian trajectory with frequency  $\alpha > 0$  is the chain recurrency function of a Sturmian trajectory with frequency  $\alpha(1+\alpha)^{-1} = \gamma$ . As given by (9.1),

be

in

ar

re

(1

As

the chain recurrency function p(n, y) is completely determined by the function E[l(n + 1,7), 7]. 'We shall show that the latter function bears a simple relation to the denominators Dy of the successive convergents of the continued fraction representing y.

According to its definition 1(n,#), n = 1, & irrational, is the length of the shortest of the intervals of I determined by the points

(10.0) 
$$P(c+1), P(c+2), \cdots, P(c+n).$$

Thus /(n + 1, «), where n = 1, is the length of an interval P(c + 7)P(¢ + j) of where 1 j and and j lie between 1 and n+ 1 inclusive. But the length of such an interval is |s—rB|~0, where s=|t—j| and r is a properly chosen integer. Thus

$$l(n+1, \alpha) = |s-r\beta|$$

where s is an integer such that 0 < sn. Conversely, if s is an integer such that 0 <s=n and r is any integer, then either the length of the interval P(e +1)P(e+s+1) or that of its complement on T does not exceed |s—rB | and hence

$$l(n+1,\alpha) \leq |s-r\beta|$$
.

Hence we have the following lemma.

|

|

LemMA 10.0. The function I(n +1, %) ts the least positive value of

$$|s - r\beta| = \frac{1}{2} |s\alpha - r| \qquad (\alpha > 0)$$

as r ranges over all integral values and s ussumes the values 1,2,° --°, 7.

We are concerned with the behavior of R(n,a) for large values of n. If «= q/p where (p,q) =1, the Sturmian trajectory has the period p+ q and

$$R(n, \alpha) = p + q + n - 1, \quad n \ge p + q.$$

We turn to the case in which @ is irrational. Let

$$\alpha = \lceil b_0, b_1, b_2, \cdots \rceil$$

be the development of « as a continued fraction (cf. Perron, p. 39). The integers 6; are uniquely determined by « and with the possible exception of bo are positive. The successive convergents Av/Bv, v= 0, of « are determined recursively by the formulas

(10.1) 
$$\begin{cases} A_{-1} = 1, & A_0 = b_0, & A_v = b_v A_{v-1} + A_{v-2}, \\ B_{-1} = 0, & B_0 = 1, & B_v = b_v B_{v-1} + B_{v-2}, \end{cases} \quad (v \ge 1)$$

As is well known, the integers Ay and By are relatively prime and

|

|

cl in

$$(10.2) 1 = B_0 \le B_1 < B_2 < \cdots.$$

Set

$$M_{\nu} = B_{\nu} - A_{\nu}\beta$$
.

LemMMa 10.1. Corresponding to a given irrational a, 1(n + 1, ts constant on each wmterval of the form By. =n < By, (v >) and there has the value | My.|.

If n is an integer satisfying the conditions of the lemma and s is an integer such that 0< sn, it follows that 0<s< By. Recall that (Av, By) =1, so that r/s AAv/By no matter what the integral choice of +. It follows from a theorem of Lagrange (cf. Perron, p. 52) that

(10.3) 
$$\frac{1}{\alpha} | s\alpha - r | \ge \frac{1}{\alpha} | B_{\nu-1}\alpha - A_{\nu-1} | = | M_{\nu-1} |.$$

It follows from Lemma 10. 0 that

$$l(n+1,\alpha) \geq |M_{\nu-1}|.$$

The function 1(n + 1, ) decreases monotonically with n so that for n = Bv.,,

$$l(n+1,\alpha) \leq l(B_{\nu-1}+1,\alpha).$$

By virtue of Lemma 10.0, 1(Bv..+1,%) does not exceed the value of |s—rB| when s= By\_, and r= Ay-, so that

$$l(n+1,\alpha) \leq |B_{\nu-1} - A_{\nu-1}\beta| = |M_{\nu-1}|.$$

The proof of the lemma is complete.

Recall that L(n, «) is the maximum length of the non-overlapping intervals of T determined by the points (10.0), and that it is independent of c in (10.0).

Lemma 10.2. For « trrational and v > 0

(10.5) 
$$L(B_{\nu-1} + B_{\nu}, \alpha) \leq |M_{\nu-1}|,$$

$$(10.5)' L(B_{\nu-1} + B_{\nu} - 1, \alpha) > |M_{\nu-1}|,$$

except when v=1 and Bo =

The left member of (10.5) is the maximum length of the non-overlapping intervals of T determined by the points 4 be

(10.6) 
$$P(1), P(2), \cdots, P(B_{\nu-1} + B_{\nu}).$$

To prove (10.5) it is sufficient to show that each point of the set (10.6) is followed on T by a point of (10.6) at a distance not exceeding | My\_.|. We distinguish two cases according to the sign of M,-1.

Case I. My. > 0. It follows from Perron, p. 42, that

$$0 < M_{\nu-1} = \frac{1}{\alpha} (B_{\nu-1}\alpha - A_{\nu-1}) < \frac{1}{\alpha} |B_{-1}\alpha - A_{-1}| = \beta$$

On the axis of reals the point By, + 7% follows the point i at a distance By-. But = mod and lies between 0 and so that P( By. + 7) follows P(i) on T at a distance equal to My\_,. Since My, > 0, it follows from Perron, p. 42, that My les between 0 and — 8 so that the point P(t) follows P(By +i) on T at a distance equal to | My | < My1. Thus each point of the set (10.6) is followed on I' by a point of (10.6) at a distance not exceeding My... The proof of (10.5) is complete in Case I.

Case II. My..< 0. Arguments similar to those given in Case I show that each point of the set (10.6) is preceded (and hence followed) by a point of (10.6) at a distance not exceeding | Mv. |.

The proof of (10.5) is complete.

We turn to the proof of (10.5)'. It follows from Lemma 10. 1 that

$$l(B_{\nu}, \alpha) = |M_{\nu-1}| = l(B_{\nu-1} + 1, \alpha)$$

so that there is no point of the set

|

e

(10.7) 
$$P(1), P(2), \cdots, P(B_{\nu}-1)$$

in the interior of an interval I of length 2 | Mv. | with P(By) as midpoint. Both end points of J cannot belong to the set (10.7). For if this were the case and these end points were P(t) and P(j) where 1Si<jSBvy—1, then

$$B_{\nu} - i \equiv j - B_{\nu} \mod \beta.$$

But this is impossible if « and hence £ is irrational. Thus it is clear that there is an interval 7\* of T of length exceeding | Mv-.|, with P(By) as one of its end points, and with no point of the set (10.7) or P(By) in its interior.

Consider the set

(10,8) 
$$P(B_v), P(B_v+1), \cdots, P(B_{v-1}+B_v-1).$$

There are By\_, points in this set and if vy —1, or if vy=2 and B, = B, — 1, the set consists of the single point P(By) which is not in the interior of J\*. In any other case it follows from Lemma 10.1 that the shortest distance on T between points of the set (10.8) is | Mv.| > |Mv.|. But then a suitably chosen subinterval /\*\* of ZJ\* contains no points of the set (10.8) in its interior and has a length exceeding | My, |. There are no points of the sets (10.7) or (10.8) in /\*\*, This implies (10. 5)'.

The proof of the lemma is complete.

Lemma 10.3. If 
$$\nu > 0$$
 and  $B_{\nu-1} \le n < B_{\nu}$ ,

(10.9) 
$$E\{l(n+1,\alpha),\alpha\} = B_{\nu-1} + B_{\nu}.$$

For if By, =n < By, it follows from Lemma 10.1 that

$$l(n+1,\alpha) = |M_{\nu-1}|.$$

According to (10. 5)' there exists an interval of T' of length exceeding | My, | which contains none of the points

(10.10) 
$$P(1), P(2), \dots, P(B_{\nu-1} + B_{\nu} - 1)$$

and hence

(10.11) 
$$E\{l(n+1,\alpha),\alpha\} > B_{\nu-1} + B_{\nu} - 1.$$

It follows from (10.5) that every interval of T of length | J/,\_; | contains a point of the set (10.6) and thus

(10.12) 
$$E\{l(n+1,\alpha),\alpha\} \leq B_{\nu-1} + B_{\nu}.$$

The equality (10.9) is implied by (10.11) and (10.12).

Recall that y=a(1-+ Let y=([do, di, do,- be the continued fraction representation of y and let Cy/Dy be the corresponding v-th convergent.

THEOREM 10.1. The recurrency funclion R(n,a@) increases by unity when n increases from n—1 to n except when n is a denominator Dy of y=a(1+ a)". For these exceptional values of n,

(10.13) 
$$R(D_{\nu}, \alpha) = D_{\nu+1} + 2D_{\nu} - 1 \qquad (\nu \ge 0)$$

starting with D, when Do =D,. R(n,«) ts thereby uniquely determined for all positive integers n.

According to (8.6) and (9.1)

(10.14) 
$$R(n, \alpha) = \rho(n, \gamma) = E\{l(n+1, \gamma), \gamma\} + n - 1.$$

If Dy, Sn < Dy, it follows from (10.14) and (10.9) that

(10.15) 
$$R(n,\alpha) = D_{\nu} + D_{\nu-1} + n - 1$$

and consequently if Dyv..§<n< Dy,

(10.16) 
$$R(n, \alpha) = D_{\nu} + D_{\nu-1} + n - 1 = R(n-1, \alpha) + 1.$$

But when « and hence y is irrational, each positive integer n not a denominator of y lies between two successive denominators of y. Thus (10.16) holds if n is not a denominator of y. Upon setting n = Dy, in (10.15) we find that

0 a ( (

(1

$$R(D_{\nu-1}, \alpha) = D_{\nu} + 2D_{\nu-1} - 1$$

excepting the case where Dy\_, = Dy) = D,.

We infer the truth of the theorem. | (1

> THEOREM 10.2. For twrrational « the recurrency functions R(n,a) and R(n,1/a) are identical; conversely if R(n,%) and R(n, a') are equal for all values of n, either =a or =a",

Let 2 be the Sturmian trajectory defined by T(c,a). The function R(n,%) is the recurrency function of Q. The trajectory Q\* obtained from T'(c,«) by replacing a by b and b by a has the frequency «\*. But the definition of the recurrency function of a Sturmian trajectory is symmetric with respect to a and 6 and it follows that the recurrency function R(n, a) of \* is identical with R(n, a).

To prove the converse let us assume that R(n,«) and R(n, a') are equal for all values of n. It follows from Theorem 10,1 that the denominators of a(1-+ «)-\* and of #(1-++ a') are identical as sets of numbers. Let Dy and D', be respectively the v-th denominators of #(1-+ @)- and of #(1-+ a') with y= 0. We distinguish between four cases:

Case I. 
$$D_0 < D_1$$
,  $D'_0 < D'_1$ .  
Case II.  $D_0 = D_1$ ,  $D'_0 = D'_1$ .  
Case III.  $D_0 = D_1$ ,  $D'_0 < D'_1$ .  
Case IV.  $D_0 < D_1$ ,  $D'_0 = D'_1$ .

The values assumed by the denominators Dy form a set of numbers identical with the set of numbers assumed by the denominators D'y. In Cases I and IT it follows that D; = D'; for all admissible values of 7. But this implies that the continued fraction developments of a(1-+ and @'(1-+ a') are identical. Consequently these members are equal and «= @.

In Case III it is clear that Dj,, = D'; for each non-negative integer 1. It follows that

$$\frac{\alpha}{1+\alpha} = [0, 1, d_2, d_3, \cdots],$$

$$\frac{\alpha'}{1+\alpha'} = [0, d_2+1, d_3, d_4, \cdots].$$

It is easily shown that a' 1. The proof in Case IV is similar to the proof in Case ITI.

11. The asymptotic behavior of R(n,a). We continue with the case of an irrational frequency « The constant y = «(1 -+ @)~ is then irrational and the denominators of y form an infinite sequence

$$(11.1) 1 = D_0 \le D_1 < D_2 < \cdots.$$

Given a positive integer n there exists a unique non-negative integer v such that Dy =n < Dy,; and according to (10.15), for these values of n

(11.2) 
$$R(n, \alpha) = D_{\nu+1} + D_{\nu} + n - 1, \qquad (D_{\nu} \leq n < D_{\nu+1}).$$

This implies that

d

(11.3) 
$$2 + \frac{D_{\nu}}{D_{\nu+1} - 1} \leq \frac{R(n, \alpha)}{n} \leq 2 + \frac{D_{\nu+1} - 1}{D_{\nu}}, \quad (D_{\nu} \leq n < D_{\nu+1}),$$

where the equalities on the left and right hold respectively when  $n = D_{\nu+1} - 1$  and  $n = D_{\nu}$ . Let

$$\limsup_{\nu\to\infty}\frac{D_{\nu+1}}{D_{\nu}}=\lambda(\alpha)\geq 1,$$

and recall that  $\lambda(\alpha)$  may be infinite. It follows from (11.3) that

(11.4) 
$$\limsup_{n\to\infty} \frac{R(n,\alpha)}{n} = 2 + \lambda(\alpha),$$

(11.5) 
$$\liminf_{n\to\infty} \frac{R(n,\alpha)}{n} = 2 + \lambda^{-1}(\alpha),$$

understanding that  $\lambda^{-1}(\alpha) = 0$  if  $\lambda(\alpha) = \infty$ . If  $\lambda(\alpha)$  is finite the closed interval

$$2 + \lambda^{-1}(\alpha) \leq x \leq 2 + \lambda(\alpha)$$

will be called the *limit range* of  $R(n,\alpha)/n$  corresponding to  $\alpha$ . If  $\lambda(\alpha)$  is infinite this limit range shall be  $2 \le \dot{x} < \infty$ .

THEOREM 11.1. The limit range corresponding to any irrational  $\alpha$  is of length at least 1 and on this range the numbers  $R(n,\alpha)/n$ ,  $(n=1,2,\cdots)$ , are everywhere dense.

It follows from (10.1) that

$$\frac{D_{\nu+1}}{D_{\nu}} - \frac{D_{\nu-1}}{D_{\nu}} = d_{\nu+1} \ge 1 \qquad (\nu \ge 0)$$

and hence if  $\lambda(\alpha)$  is finite

$$\limsup_{\nu\to\infty}\frac{D_{\nu+1}}{D_{\nu}}-\liminf_{\nu\to\infty}\frac{D_{\nu-1}}{D_{\nu}}=\lambda(\alpha)-\frac{1}{\lambda(\alpha)}\geq 1.$$

The length of the limit range in this case is least 1. If  $\lambda(\alpha) = \infty$ , the length of the limit range is evidently infinite.

To prove that the set  $R(n,\alpha)/n$  is everywhere dense on the limit range, let x be any point in the (open) interior of the limit range. It follows from (11.3) that there exist arbitrarily large values of  $\nu$  such that

$$2 + \frac{D_{\nu}}{D_{\nu+1}-1} < x < 2 + \frac{D_{\nu+1}-1}{D_{\nu}}$$
.

According to (11.2), if n is an integer such that  $D_{\nu} \leq n < n + 1 < D_{\nu+1}$ , then

$$\frac{R(n+1,\alpha)}{n+1} < \frac{R(n,\alpha)}{n}$$

and thus if n is a properly chosen integer

$$\frac{R(n+1,\alpha)}{n+1} \leq x \leq \frac{R(n,\alpha)}{n}, \quad (D_{\nu} \leq n < n+1 < D_{\nu+1}).$$

Since  $R(n+1,\alpha)$  exceeds  $R(n,\alpha)$  by 1, the length of this interval is

$$\frac{R(n,\alpha)}{n} - \frac{R(n+1,\alpha)}{n+1} = \frac{R(n+1,\alpha) - (n+1)}{n(n+1)} \leq \frac{x-1}{n}.$$

But n becomes infinite with  $\nu$  so that the length of this interval approaches zero. This implies that the set  $R(n,\alpha)/n$  is everywhere dense on the limit range, and the proof of the theorem is complete.

The Sturmian trajectories thus yield no example of a non-periodic Sturmian trajectory with recurrency function R(n) such that R(n)/n has a finite limit as n becomes infinite. Whether or not there exist more general non-periodic recurrent trajectories such that this limit exists is at the present unknown.

The numbers  $\alpha$  and  $\alpha'$  will be said to be equivalent if there exist integers a, b, c, d with  $ad - bc = \pm 1$  such that

$$\alpha' = \frac{a\alpha + b}{c\alpha + d}.$$

Theorem 11.2. The limit ranges corresponding to equivalent irrational values of  $\alpha$  are identical.

Let  $\alpha$  and  $\alpha'$  be equivalent irrational numbers. Then  $\alpha(1+\alpha)^{-1}$  and  $\alpha'(1+\alpha')^{-1}$  are irrational and can be represented by continued fractions

$$\alpha (1+\alpha)^{-1} = [d_0, d_1, d_2, \cdots],$$
  
 $\alpha'(1+\alpha')^{-1} = [d'_0, d'_1, d'_2, \cdots].$ 

It is readily shown that the equivalence of  $\alpha$  and  $\alpha'$  implies the equivalence of  $\alpha(1+\alpha)^{-1}$  and  $\alpha'(1+\alpha')^{-1}$  and consequently (Perron, p. 65) there exist integers k and j such that

$$d_{k+i} = d'_{j+i}, \qquad i \ge 1.$$

Let  $D_{\nu}$  be the denominator of the  $\nu$ -th convergent of  $\alpha(1+\alpha)^{-1}$  and let  $D'_{\nu}$  be the denominator of the  $\nu$ -th convergent of  $\alpha'(1+\alpha')^{-1}$ . Then (cf. Perron, p. 32)

$$\frac{D_{k+i}}{D_{k+i-1}} = [d_{k+i}, d_{k+i-1}, \cdots, d_{k+1}, d_k, \cdots, d_1], 
\frac{D_{j+i}}{D_{j+i-1}} = [d'_{j+i}, d'_{j+i-1}, \cdots, d'_{j+1}, d'_{j}, \cdots, d'_1] 
= [d_{k+i}, d_{k+i-1}, \cdots, d_{k+1}, d'_{j}, \cdots, d'_1].$$

It follows that

$$\lim_{i \to \infty} \left( \frac{D_{k+i}}{D_{k+i-1}} - \frac{D'_{j+i}}{D'_{j+i-1}} \right) = 0$$

and hence

$$\lambda(\alpha) = \lambda(\alpha').$$

The theorem follows directly.

THEOREM 11.3. The limit range corresponding to (V5 +1)/2 is the interval |

(11.6) 
$$\frac{3+\sqrt{5}}{2} \le x \le \frac{5+\sqrt{5}}{2}.$$

The limit range corresponding to any irrational « which is not equivalent to (V5 + 1)/2 contains the interval (11.6) in its interior.

If 
$$\alpha = (\sqrt{5} + 1)/2$$
,

$$\gamma = \frac{\alpha}{1+\alpha} = \frac{\sqrt{5}-1}{2} = [0, 1, 1, 1, \cdots] = [d_0, d_1, d_2, \cdots].$$

But then

$$\frac{D_{\nu_{+1}}}{D_{\nu}} = [d_{\nu_{+1}}, d_{\nu}, \cdots, d_{2}, d_{1}] = [1, 1, 1, \cdots, 1, 1]$$

and hence

$$\lambda(\alpha) = \lim_{\nu \to \infty} \frac{D_{\nu+1}}{D_{\nu}} = [1, 1, 1, \cdots] = \frac{\sqrt{5} + 1}{2}.$$

Thus the limit range corresponding to « = (V5 + 1)/2 is

$$\frac{3+\sqrt{5}}{2}=2+\lambda^{-1}(\alpha) \leq x \leq 2+\lambda(\alpha)=\frac{5+\sqrt{5}}{2}.$$

It follows from Theorem 11. 2 that the limit range corresponding to any | a which is equivalent to (V5 -+1)/2 is also the interval (11.6).

Suppose is not equivalent to (V5 + 1)/2. Let [do, represent the new value of y and let Cy/Dy be the v-th convergent of y. It follows from Perron, p. 65, that there exists no integer k such that

$$1 = d_k = d_{k+1} = \cdots$$

Consequently there exists an infinite sequence v,<v.<--- such that = 2, (1 = 1,2,---). But then

$$\frac{D_{\nu_{i+1}}}{D_{\nu_{i}}} = [d_{\nu_{i+1}}, d_{\nu_{i}}, \cdots, d_{2}, d_{1}] \ge 2,$$

and hence

|

$$\lambda(\alpha) = \limsup_{v \to \infty} \frac{D_{v+1}}{D_v} \ge 2.$$

It follows that the limit range of « contains the interval

$$\frac{5}{2} \le x \le 4$$

which includes (11.6) in its interior.

The proof of the theorem is complete.

THEOREM 11.4. If 
$$\alpha = (\sqrt{5} + 1)/2$$
,

$$\frac{3+\sqrt{5}}{2} < \frac{R(n,\alpha)}{n} < \frac{5+\sqrt{5}}{2}.$$

For the given value of «

|

$$\frac{\alpha}{1+\alpha} = \frac{1}{\alpha} = \alpha - 1 = \frac{\sqrt{5}-1}{2} = [0, 1, 1, 1, \cdots].$$

The relations (10.1) corresponding to the convergents Cv/Dy of «(1+ «)7? become

(11.7) 
$$\begin{cases}
C_{-1} = 1, & C_0 = 0, & C_{\nu+1} = C_{\nu} + C_{\nu-1}, \\
D_{-1} = 0, & D_0 = 1, & D_{\nu+1} = D_{\nu} + D_{\nu-1}, \\
\end{array} \qquad (\nu \ge 0), \\
(\nu \ge 0).$$

It is an easy consequence of these relations that

(11.8) 
$$C_{\nu} = D_{\nu-1}, \qquad (\nu \ge 0).$$

Since D, = D, = 1 each positive integer n lies on an interval of the form

$$D_{\nu} \leq n < D_{\nu+1}, \qquad (\nu > 0).$$

It follows from (11.3), (11.7) and (11.8) that

$$(11.9) \ \frac{R(n,\alpha)}{n} \leq 2 + \frac{D_{\nu+1}-1}{D_{\nu}} = 3 + \frac{C_{\nu}-1}{D_{\nu}} = 2 + \alpha + \frac{C_{\nu}}{D_{\nu}} - \frac{1}{\alpha} - \frac{1}{D_{\nu}}$$

By virtue of Perron, p. 48, the relation +

$$\frac{1}{D_{\nu}} > \frac{1}{D_{\nu}D_{\nu+1}} \ge \left| \frac{C_{\nu}}{D_{\nu}} - \frac{\alpha}{1+\alpha} \right| = \left| \frac{C_{\nu}}{D_{\nu}} - \frac{1}{\alpha} \right|, \quad (\nu > 0).$$

It follows that

$$\frac{C_{\nu}}{D_{\nu}} - \frac{1}{\alpha} - \frac{1}{D_{\nu}} < 0,$$
  $(\nu > 0),$ 

and upon using (11.9) that

$$\frac{R(n,\alpha)}{n} < 2 + \alpha = \frac{5 + \sqrt{5}}{2}.$$

Similarly it follows from (11.3) and (11.8) that

$$\frac{R(n,\alpha)}{n} \ge 2 + \frac{D_{\nu}}{D_{\nu+1}-1} = 1 + \alpha + \frac{C_{\nu+1}}{D_{\nu+1}} - \frac{1}{\alpha} + \frac{C_{\nu+1}}{(D_{\nu+1}-1)D_{\nu+1}}.$$

But

$$\left| \frac{C_{\nu_{+1}}}{D_{\nu_{+1}}} - \frac{1}{\alpha} \right| \le \frac{1}{D_{\nu_{+1}}D_{\nu_{+2}}} < \frac{C_{\nu_{+1}}}{(D_{\nu_{+1}} - 1)D_{\nu_{+1}}}, \quad (\nu > 0)$$

and hence

$$\frac{R(n,\alpha)}{n} > 1 + \alpha = \frac{3 + \sqrt{5}}{2}.$$

The proof of the theorem is complete.

It is clear that R(n, «) becomes infinite with n. For an irrational value

of « it follows from SD, p. 830, that R(n,«) = 2n without exception. The following theorem is concerned with a more precise description of the manner in which R(n,«) becomes infinite with n. It is natural in analysis of this character to be concerned with R(n,«) for "almost all values" of a rather than with the function R(n, «) for individual values of «.

Let ¢(x) be a function which is positive and non-decreasing for «= 0 and such that lim ¢(r) =+ o.

THEOREM 11.5. For almost all «

$$\limsup_{n\to\infty} \frac{R(n,\alpha)}{n\phi(\log n)}$$

is finite or infinite according as the series

$$\sum_{n=0}^{\infty} \frac{1}{\phi(n)}$$

is convergent or divergent.

Since the rational values of « form a set of measure zero, it is sufficient to prove the theorem for almost all irrational values of a.

Let

$$S(\alpha) = \limsup_{n \to \infty} \frac{R(n, \alpha)}{n\phi(\log n)}.$$

If @ is irrational, it follows from (11.3) that

$$S(\alpha) = \limsup_{\nu \to \infty} \frac{R(D_{\nu}, \alpha)}{D_{\nu} \phi(\log D_{\nu})} = \limsup_{\nu \to \infty} \frac{D_{\nu+1}}{D_{\nu} \phi(\log D_{\nu})},$$

where Dy is the v-th denominator of «(1 -+ @)-'=y. With the aid of (10.1) we infer that

(11.10) 
$$S(\alpha) = \limsup_{\nu \to \infty} \frac{d_{\nu+1}}{\phi(\log D_{\nu})}$$

where the integers dy are those appearing in the continued fraction [do, ] representing y.

But it is known (cf. Lévy, p. 289) that for almost all values of y and hence for almost all irrational values of «

(11.11) 
$$\lim_{\nu \to \infty} \sqrt[\nu]{D_{\nu}} = K,$$

where K is an absolute constant such that 3< K <4. On applying (11. 11) to (11.10) we infer that for almost all irrational values of

(11.12) 
$$\limsup_{\nu\to\infty} \frac{d_{\nu+1}}{\phi(\nu\log 4)} \leq S(\alpha) \leq \limsup_{\nu\to\infty} \frac{d_{\nu+1}}{\phi(\nu\log 3)}.$$

According to a theorem of Borel and Bernstein (cf. Koksma, p. 46,

]

Theorem 14), if  $\psi(x)$ ,  $x \ge 1$ , is a function which is positive and non-decreasing, the relation

$$b_{\nu} = O(\psi(\nu))$$

is true for almost all y or false for almost all y according as the series

$$\sum_{\nu=1}^{\infty} \frac{1}{\psi(\nu)}$$

is convergent or divergent. If the series

$$(11.13) \qquad \qquad \sum_{\nu=0}^{\infty} \frac{1}{\phi(\nu)}$$

is convergent, it follows that the series

$$\sum_{\nu=0}^{\infty} \frac{1}{\phi(\nu \log 3)}$$

is convergent. On setting  $\psi(x+1) = \phi(x \log 3)$ ,  $x \ge 0$ , we infer from the Borel-Bernstein theorem that for almost all  $\gamma$ 

$$d_{\nu+1} = O(\phi(\nu \log 3)).$$

It follows from (11.12) that  $S(\alpha)$  is finite for almost all  $\alpha$ .

If the series (11.13) is divergent, it is easily shown that due to the hypotheses on  $\phi(x)$  the series

$$\sum_{\nu=0}^{\infty} \frac{1}{\phi(\nu \log 4)}$$

is divergent. On setting  $\psi(x+1) = \phi(x \log 4)$ ,  $x \ge 0$ , we infer from the Borel-Bernstein theorem that for almost all  $\gamma$  the relation

$$d_{\nu+1} = O(\phi(\nu \log 4))$$

does not hold. It follows from (11.12) that for almost all  $\alpha$ ,  $S(\alpha)$  is not finite.

The proof of the theorem is complete.

If we set  $\phi(x) = x$ ,  $x \ge 1$ , and  $\phi(x) = 1$ ,  $0 \le x \le 1$ , the following corollary is an immediate consequence of Theorem 11.5.

COROLLARY 11.1. For almost all a

$$\limsup \frac{R(n,\alpha)}{n \log n} = + \infty.$$

This implies in particular that for almost all a

$$\limsup_{n\to\infty}\frac{R(n,\alpha)}{n}=+\infty.$$

If a > 1 and we set  $\phi(x) = x^a$ ,  $x \ge 1$ ,  $\phi(x) = 1$ ,  $0 \le x \le 1$ , in Theorem 11.5 we obtain the following corollary.

COROLLARY 11.2. If a > 1,

$$\limsup_{n\to\infty}\frac{R(n,\alpha)}{n(\log n)^a}=0,$$

except for a set of values of a of measure zero.

We have excluded the case in which  $\alpha$  is rational because for  $\alpha = q/p$  with (q, p) = 1 the periodic Sturmian trajectory with frequency  $\alpha$  has the period  $\omega = p + q$  and

(11.14) 
$$R(n,\alpha) = \omega + n - 1, \qquad n \ge \omega.$$

If  $\alpha$  is an integer, (11.14) holds for n > 0. If  $\alpha$  is rational but not an integer, (11.14) does not hold for all  $n < \omega$ , as we shall see. However, the values of  $R(n,\alpha)$  for  $n < \omega$  can be determined by methods similar to those applicable to the case when  $\alpha$  is irrational.

If  $\alpha = q/p$ , where (q, p) = 1 and  $\alpha$  is not an integer, and if we set

$$\gamma = \frac{\alpha}{1+\alpha} = \frac{q}{p+q}$$
,

 $\gamma$  is not an integer and admits a unique representation in the form of a continued fraction (cf. Perron, p. 30)

$$\gamma = [d_0, d_1, \cdots, d_{\mu}], \quad \mu \geq 1, \quad d_{\mu} \geq 2.$$

The recursion formulas (10.1) determining the successive convergents  $C_{\nu}/D_{\nu}$  of  $\gamma$  are valid for  $\nu \leq \mu$ . We state the following theorem without proof.

Theorem 11.6. If  $\alpha = q/p$  where (q, p) = 1 and  $p \neq 1$ , Theorem 10.1 holds for  $n < D_{\mu-1}$ . For  $n \geq D_{\mu-1}$ 

$$R(n, \alpha) = p + q - 1.$$

By means of this theorem it is easily shown that Theorem 10.2 is valid for positive rational as well as irrational values of  $\alpha$ .

12. Sturmian sequences in differential equation theory. We are concerned here with linear homogeneous second order differential equations with coefficients which are continuous in the independent variable x. We shall make use of the important canonical form

(12.1) 
$$y'' + \phi(x)y = 0.$$

We assume that  $\phi(x)$  has the period 1. Corresponding to an arbitrary solution u(x) of (12.1) with  $u \not\equiv 0$ , let T(u) and T'(u) be respectively cell-series

$$\cdots aB_{-1}aB_0aB_1a\cdots$$

in which  $B_n$  is the number of zeros of u on the intervals

$$n \le x < n+1, \qquad n < x \le n+1.$$

It follows from the well-known Sturmian separation theorem that T(u) and T'(u) are Sturmian in the sense of §2. Moreover the frequency  $\alpha$  of T(u) or of T'(u) depends only on  $\phi(x)$  and not upon the choice of the solution u. We may refer to  $\alpha$  as the frequency of (12.1).

The cell-series T(u) and T'(u) include all of the types which we met in the general study. Consider for example the equation

$$y'' + a^2y = 0$$

where a is a positive constant. The corresponding cell-series T(u) and T'(u) have the frequency  $a/\pi = \alpha$  and, as is easily seen, include all of the types  $T(c,\alpha)$  and  $T'(c,\alpha)$ , respectively, for suitable choices of a and of u. When a=0 we have the solution x. The series T(x) is skew Sturmian of the form S'(0,0). To obtain skew Sturmian series T(u) more general in form it is necessary to go somewhat deeper.

We recall a few facts in the classical theory of differential equations of the type (12.1). Let y(x) and w(x) be solutions of (12.1). Keeping x real we admit solutions of (12.1) of the form Ay(x) + Bw(x), where A and B are complex constants. Let p be an arbitrary positive integer. As is well known, there exists at least one solution u(x) of (12.1) such that

(12.2) 
$$u(x+p) \equiv \rho u(x), \qquad (\rho \neq 0),$$

where  $\rho$  is a real or complex constant. We term  $\rho$  a characteristic root of index p. The roots  $\rho$  satisfy a quadratic equation, the product of whose roots is 1. There are two principal cases according as the roots  $\rho$  are real and positive, or not real and complex. There is also the degenerate case in which the roots are equal. The equation (12.1) possesses a canonical pair of independent solutions whose properties depend upon the classification of the roots  $\rho$ . It would not be difficult to show the precise connection between these canonical forms and the types of trajectories T(u) and T'(u) defined by the solutions of (12.1). We shall not go into details beyond proving the following theorem.

Theorem 12.1. In case the differential equation (12.1) possesses two real positive unequal characteristic roots of index p, then for a suitable choice of the origin and of the solution u(x), the series T(u) and T'(u) are skew Sturmian trajectories with a frequency of the form q/p.

Let c be one of the roots of index p. The reciprocal of c is another such root. We set  $a = p^{-1} \log c$ . It is easy to prove that there are two independent solutions of (12.1) of the form

(12.3) 
$$\begin{cases} y(x) = e^{ax}A(x), \\ w(x) = e^{-ax}B(x), \end{cases}$$

where A(x) and B(x) have the period p. Moreover

$$y(x+p) \equiv cy(x),$$
  
 $w(x+p) \equiv \frac{1}{c}w(x),$ 

and the only solutions u(x) of (12.1) which satisfy a relation of the form (12.2) are the constant multiples of y(x) and w(x).

Suppose that A(x) vanishes q times on the interval  $0 \le x < p$ . The function B(x) likewise vanishes q times on  $0 \le x < p$  since the zeros of y(x) and w(x) mutually separate each other. The series T(y) has the frequency q/p as do the series T'(y), T(w), etc.

Let  $\omega$  be a point which is not a zero of y(x) nor of w(x), and let u(x) be a solution which vanishes at  $\omega$  without being identically zero. Then  $u(\omega + p) \neq 0$ . Otherwise for some constant  $\rho > 0$ 

$$u(x+p) \equiv \rho u(x)$$
.

As we have seen, u(x) would then be a constant multiple of y(x) or of w(x), contrary to the hypothesis that  $\omega$  is not a zero of y(x) or of w(x). The q-th zero  $\omega'$  of u(x) following  $\omega$  is such that  $\omega' - \omega \neq p$ . If  $\omega' - \omega < p$ , then after a suitable change of coördinates of the form  $x' = x + x_0$ , the interval 0 < x' < p will include both  $\omega$  and  $\omega'$  and T(u) will possess a p-chain of b-length q+1. If  $\omega' - \omega > p$  and x is suitably chosen, the interval  $0 \leq x' \leq p$  will include just q-1 zeros of u(x), and T(u) will possess a p-chain of b-length q-1. In either case the series T(u) as well as the series T'(u) is skew Sturmian, and the proof of the theorem is complete.

THE INSTITUTE FOR ADVANCED STUDY.

#### BIBLIOGRAPHY.

Birkhoff, G. D., Dynamical Systems, American Mathematical Society Colloquium Publications (1927).

Koksma, J. F., "Diophantische Approximationen," Ergebnisse der Mathematik und ihre Grenzgebiete, IV, 4 (1936).

Lévy, Paul, "Sur le développement en fraction continue d'un nombre choisi au hasard," Compositio Mathematica, vol. 3 (1936), pp. 286-303.

Morse, Marston and G. A. Hedlund, "Symbolic Dynamics," American Journal of Mathematics, vol. 60 (1938), pp. 815-866.

Perron, Oskar, Die Lehre von den Kettenbrüchen, Teubner (1929).