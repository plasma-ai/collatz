## SYMBOLIC DYNAMICS II. STURMIAN TRAJECTORIES.\*

By MARSTON MORSE and GUSTAV A. HEDLUND.

**1. Introduction.** In a recent paper<sup>1</sup> we initiated a theory of symbolic dynamics. In this theory we consider unending sequences of symbols or *symbolic trajectories* and devote attention to those properties of symbolic trajectories which are suggested by dynamical considerations. A symbolic trajectory is formed from symbols taken from a finite set of generating symbols subject to certain rules of admissibility. In SD admissibility conditions were formulated of such generality that the resulting symbolic trajectories include in particular those which arise in the geodesic problem on surfaces which satisfy the condition of uniform geodesic instability.

However, no surface of the topological type of a torus satisfies the condition of uniform geodesic instability and the admissibility conditions of SD do not include those which arise in the case of the torus.

In the present paper we consider a class of symbolic trajectories formed from two generating symbols subject to admissibility conditions defined by a simple comparison property. These are the symbolic trajectories which characterize the geodesics on a flat torus. They may be used to characterize the distribution of the zeros of the solutions of a differential equation of the form  $y'' + f(x)y = 0$ , where  $f(x)$  is a periodic function of  $x$ . We term the trajectories of this class *Sturmian*. A first fundamental result is as follows:

*Sturmian trajectories possess certain numerical characteristics, namely, a frequency, a pole, and a type index, and admit mechanical constructions uniquely determined by these characteristics.*

There are three types of Sturmian trajectories,—irrational, skew and periodic. The trajectories of irrational type are recurrent but not periodic; those of skew type are not recurrent. The recurrency function of a recurrent Sturmian trajectory is completely determined by the frequency  $\alpha$  of the trajectory and may be denoted by  $R(n, \alpha)$ . We introduce the variable  $\gamma = \alpha(1 + \alpha)^{-1}$ . Let  $C_v/D_v$  be the convergents in a continued fraction representation of  $\gamma$ . We have the following fundamental theorem:

\*Received June 19, 1939.

<sup>1</sup> Cf. Morse and Hedlund. (References will be found in the bibliography at the end of the paper.) This paper will hereafter be referred to as SD. Numerous references will be found in the bibliography at the end of SD.

When  $\alpha$  is irrational,  $R(n, \alpha)$  increases by unity when  $n$  increases from  $n-1$  to  $n$  except when  $n = D_v$ ,  $v = 0, 1, \dots$ . For these exceptional values of  $n$  we have the relation

$$R(D_v, \alpha) = D_{v+1} + 2D_v - 1 \quad (v = 0, 1, 2, \dots)$$

starting with  $v = 1$  in the special case  $D_0 = D_1$ .

The preceding theorem thus gives a simple mode of evaluating  $R(n, \alpha)$  when  $\alpha$  is irrational. Previous to this the only non-periodic recurrent trajectory of which the recurrency function had been determined was the Morse recurrent trajectory (cf. SD § 8).

The evaluation of  $R(n, \alpha)$  permits various extensions of our knowledge of recurrency functions. In particular we are able to solve one of the problems posed at the end of SD. We had shown in SD § 7 that if  $R(n)$  is the recurrency function of a general non-periodic recurrent trajectory,  $\liminf_{n \rightarrow \infty} R(n)/n \geq 2$ . The results of the present paper show that the constant 2 cannot be replaced by a greater constant.

The proper choice of  $\alpha$  yields a recurrency function  $R(n, \alpha)$  such that

$$R(n, \alpha) < \frac{5 + \sqrt{5}}{2} n$$

with  $R(n, \alpha)$  becoming infinite more slowly than for any other previously known non-periodic trajectory. A final result on the asymptotic behavior of  $R(n, \alpha)$  is as follows. Let  $\phi(x)$  be a positive monotonically increasing function of  $x$  defined for  $x > 0$ . As  $n$  becomes infinite the lim. sup. of

$$\frac{R(n, \alpha)}{n\phi(\log n)}$$

is finite or infinite for almost all values of  $\alpha$  according as the series

$$\sum_{n=1}^{\infty} \frac{1}{\phi(n)}$$

converges or diverges. In particular the lim. sup. of

$$\frac{R(n, \alpha)}{n \log n}$$

is infinite for almost all values of  $n$  while the lim. sup. of

$$\frac{R(n, \alpha)}{n(\log n)^c} \quad (c > 1)$$

is zero for almost all values of  $\alpha$ .

The results of this paper and its predecessor will presently be given its appropriate dynamical setting (cf. G. D. Birkhoff) in terms of trajectories on a space form.

### I. CLASSIFICATION AND REPRESENTATION.

**2. The comparison condition and general theorems.** We shall consider sequences  $X$  of two symbols  $a$  and  $b$  of the forms

$$(2.1) \quad \cdots aB_{-1}aB_0aB_1a \cdots,$$

$$(2.2)' \quad aB_raB_{r+1}a \cdots,$$

$$(2.2)'' \quad \cdots aB_{r-1}aB_ra,$$

$$(2.3) \quad aB_ra \cdots aB_sa \quad (r \leq s),$$

in which  $B_n$  is a finite block of  $b$ 's. We admit that  $B_n$  may be the null set. We term  $B_n$  the *cell* of  $X$  of index  $n$ , and term  $X$  a *cell-sequence*. A cell-sequence  $X$  of the form (2.1), (2.2) or (2.3) will be respectively termed a *cell-series*, a *cell-beam* or a *chain*. A chain which contains  $n$  cells will be termed an *n-chain*. If the chain (2.3) appears in  $X$  it will be termed the chain  $[r, s]$  of  $X$ .

Two cell-series (cell-beams)  $X$  and  $Y$  will be regarded as *identical* if and only if the cells of  $X$  and  $Y$  have the same index range and if cells with the same index are identical. On the other hand, two  $n$ -chains of the form

$$aB_{p+1}a \cdots aB_{p+n}a, \\ aB'_{q+1}a \cdots aB'_{q+n}a,$$

will be regarded as *identical* if and only if

$$B_{p+i} = B'_{q+i} \quad (i, = 1, 2, \cdots, n).$$

The number of symbols  $b$  in an  $n$ -chain  $x$  will be called the *b-length* of  $x$ . We shall be concerned with cell-sequences  $X$  which satisfy the following condition.

**C. Under Condition C** the *b-lengths* of any two  $n$ -chains of  $X$  with the same  $n$  shall differ by at most one.

We term this condition the *comparison condition*. Cell-sequences which satisfy the comparison condition will be called *Sturmian*. As we shall see, Sturmian sequences appear in the theory of linear second order differential equations.

**THEOREM 2.1.** The *b-lengths*  $b_m$  and  $b_n$  of arbitrary  $m$ - and  $n$ -chains of a Sturmian chain satisfy the relation

$$(2.4) \quad n(b_m + 1) > m(b_n - 1).$$

We shall give an inductive proof of the theorem, first noting that (2.4) holds when  $m = n = 1$ . Let  $N$  be any positive integer at most the maximum of  $m$  and  $n$  in the theorem. We assume the truth of (2.4) for  $n$  and  $m$  both less than  $N$ , and shall prove that (2.4) holds when  $m$  and  $n$  are at most  $N$ . Since (2.4) holds for  $m = n$ , there remain two cases to consider.

*Case I.*  $N = m > n$ . We here set  $m = pn + q$  with  $0 \leq q < n$ . An  $m$ -chain  $x$  may be regarded as a sequence of  $p$  successive  $n$ -chains followed by a  $q$ -chain, two successive chains having a symbol  $a$  in common. The  $b$ -lengths of our  $p$   $n$ -chains are each at least  $b_n - 1$  so that

$$(2.5) \quad b_m \equiv p(b_n - 1) + b_q$$

where  $b_q$  is the  $b$ -length of the final  $q$ -chain of  $x$ . We are assuming that (2.4) holds when  $m$  and  $n$  are both less than  $N$ , so that

$$(2.6) \quad n(b_q + 1) > q(b_n - 1).$$

Adding 1 to both members of (2.5) and multiplying by  $n$  we find that

$$(2.7) \quad n(b_m + 1) \equiv np(b_n - 1) + n(b_q + 1).$$

Upon using (2.6), (2.7) takes the form (2.4) and the proof is complete in Case I.

*Case II.*  $N = n > m$ . Set  $n = pm + q$  with  $0 \leq q < m$ . Essentially as in Case I we find that

$$(2.8) \quad b_n \equiv p(b_m + 1) + b_q,$$

where  $b_n$  is the  $b$ -length of an arbitrary  $n$ -chain  $y$  and  $b_q$  is the  $b$ -length of the final  $q$ -chain of  $y$ . By virtue of our inductive hypothesis

$$(2.9) \quad m(b_q - 1) < q(b_m + 1).$$

Subtracting 1 from both members of (2.8), then multiplying by  $m$  and using (2.9), relation (2.4) results again as in Case I.

The proof of the theorem is complete.

**THEOREM 2.2.** *If  $b_n$  is the  $b$ -length of an arbitrary  $n$ -chain of a Sturmian beam or series, then  $b_n/n$  tends to a finite limit  $\alpha$  as  $n$  becomes infinite.*

It follows from (2.4) that

$$\left| \frac{b_n}{n} - \frac{b_m}{m} \right| < \frac{1}{m} + \frac{1}{n},$$

and the theorem follows directly.

We term  $\alpha$  the *frequency* of the Sturmian beam or series. When  $\alpha \neq 0$  we set  $\beta = 1/\alpha$  and term  $\beta$  the corresponding *rotation number*. When  $\alpha = 0$ ,  $\beta$  shall be  $\infty$  by convention.

When  $X$  is a Sturmian chain we shall set

$$(2.10) \quad \alpha' = \max \left[ \frac{b_m}{m} - \frac{1}{m} \right], \quad \alpha'' = \min \left[ \frac{b_m}{m} + \frac{1}{m} \right],$$

 $b_m$  ranging over all  $b$ -lengths of  $m$ -chains of  $X$ .

**THEOREM 2.3.** (a) *A necessary and sufficient condition that a cell-sequence  $T$  be Sturmian is that there exist a constant  $\alpha \geq 0$  such that the  $b$ -lengths  $b_n$  of  $n$ -chains of  $T$  satisfy one of the two following sets of conditions for each  $n$ :*

$$(2.11)' \quad n\alpha - 1 < b_n \leq n\alpha + 1,$$

$$(2.11)'' \quad n\alpha - 1 \leq b_n < n\alpha + 1.$$

(b) *If  $T$  is a Sturmian chain, conditions (2.11) are satisfied if and only if  $\alpha$  is on the interval  $\alpha' \leq \alpha \leq \alpha''$ , the right and left equalities prevailing in (2.11) at most when  $\alpha = \alpha''$  and  $\alpha'$  respectively. (c) If  $T$  is a Sturmian beam or series, (2.11) is satisfied if and only if  $\alpha$  is the frequency.*

The conditions (2.11)' or the conditions (2.11)'' are sufficient that  $T$  be Sturmian since there are at most two integral values of  $b_n$  which satisfy (2.11)' or (2.11)'' respectively for a given  $n$ , and these integral values differ by at most one.

To prove the conditions (2.11) necessary we suppose  $T$  Sturmian.

We begin with the case in which  $T$  is a chain. It follows from (2.4) that

$$(2.12) \quad \frac{b_m}{m} - \frac{1}{m} < \frac{b_n}{n} + \frac{1}{n},$$

so that  $\alpha' < \alpha''$ . Moreover  $\alpha' \geq 0$  except in the trivial case in which  $b_m = 0$  for each  $m$ . It is easily seen that (2.11) holds for  $\alpha' < \alpha < \alpha''$ . For in such a case

$$(2.13) \quad n\alpha + 1 > n\alpha' + 1 \geq n \left[ \frac{b_n}{n} - \frac{1}{n} \right] + 1 = b_n.$$

Similarly

$$(2.14) \quad n\alpha - 1 < n\alpha'' - 1 \leq n \left[ \frac{b_n}{n} + \frac{1}{n} \right] - 1 = b_n.$$

For  $\alpha' < \alpha < \alpha''$ , (2.11) thus holds with the equalities excluded. It is also clear from (2.13) and (2.14) that (2.11)' holds when  $\alpha = \alpha'$  and (2.11)'' when  $\alpha = \alpha''$  but that (2.11)' does not hold in general when  $\alpha = \alpha''$  nor (2.11)'' when  $\alpha = \alpha'$ .

The preceding analysis includes a proof of (b), as well as a proof of the necessity of (2.11) when  $T$  is a finite chain.

We come to the case in which  $T$  is a Sturmian beam or series with frequency  $\alpha$ . That  $b_m \leq m\alpha + 1$  follows at once from (2.12) upon letting  $n$  become infinite. Similarly we see from (2.12) that  $b_n \geq n\alpha - 1$  upon letting  $m$  become infinite. The conditions (2.11) taken as a whole are accordingly satisfied by  $T$ . But it is impossible that  $b_m = m\alpha + 1$  and  $b_n = n\alpha - 1$  for the same beam or cell-series  $T$ . For in such a case we find that

$$m(b_n + 1) = n(b_m - 1),$$

contrary to (2.4). Thus conditions (2.11) are necessary in one of the two forms.

That (2.11) holds at most when  $\alpha$  is the frequency follows upon dividing the respective members of (2.11) by  $n$  and letting  $n$  become infinite.

The proof of the theorem is complete.

**3. The classification of Sturmian beams and series according to frequencies.** Let  $R$  be a Sturmian beam with a rational frequency  $\alpha$ . When  $\alpha > 0$  we set  $\alpha = q/p$  where  $q$  and  $p$  are relatively prime integers. When  $\alpha = 0$  we understand that  $q = 0$  and  $p = 1$ .

**LEMMA 3.1.** *In a Sturmian beam  $R$  with a rational frequency  $q/p$ , there cannot exist two  $p$ -chains with  $b$ -lengths different from  $q$ , with different cell indices.*

The lemma is illustrated by the Sturmian series

$$(3.1) \quad \cdots \cdot aB_{-1}aB_0aB_1a \cdots$$

in which the cell-series obtained by omitting  $B_0a$  is periodic with cell lengths alternatingly 2 and 3, starting with  $b(B_1) = 3$ . The  $b$ -length of  $B_0$  shall be 3. Here  $p = 2$ ,  $q = 5$ . The 2-chains in general have the  $b$ -length  $q = 5$ . But the 2-chain  $aB_0aB_1a$  has the  $b$ -length 6.

We come to the proof of the lemma.

The  $b$ -lengths  $b_p$  of  $p$ -chains of  $R$  satisfy (2.11)' or (2.11)''. We consider the case in which (2.11)' is satisfied. Then  $b_p$  must be  $q$  or  $q + 1$ .

We suppose the lemma false. There then exist two  $p$ -chains  $x$  and  $y$  of  $R$  with  $b$ -lengths  $q + 1$  and with different cell indices. Without loss of generality we can suppose that  $x$  precedes  $y$  in  $R$ . Let  $w$  be the  $m$ -chain of  $R$  with  $x$  as its initial  $p$ -chain and  $y$  its terminal  $p$ -chain. We distinguish two cases: Case I.  $m \geq 3p$ ; Case II.  $p < m < 2p$ .

**Case I.** Let  $z$  be the subchain of  $w$  whose cells are not cells of  $x$  or  $y$ , and suppose that  $z$  is an  $r$ -chain. We understand that  $r$  may be zero. Let  $b_r$  and  $b_m$  be the  $b$ -lengths of  $z$  and  $w$  respectively. We have  $m = 2p + r$  and

 $b_m = b_r + 2q + 2$ . Upon applying (2.11)' to  $b_r$  and to  $b_m$  respectively, we find that

$$(3.2) \quad \frac{rq}{p} - 1 < b_r \leq \frac{rq}{p} + 1,$$

$$(3.3) \quad (2p + r) \frac{q}{p} - 1 < b_r + 2q + 2 \leq (2p + r) \frac{q}{p} + 1.$$

Upon subtracting  $2q$  from each member of (3.3) we see that (3.2) is satisfied with  $b_r$  replaced by  $b_r + 2$ . Since this is impossible we infer that Case I is impossible.

*Case II.* Let  $z$  be the subchain of  $w$  whose cells occur in both  $x$  and  $y$ , and suppose that  $z$  is an  $r$ -chain. Let  $b_r$  and  $b_m$  be the  $b$ -lengths of  $z$  and  $w$  respectively. We have  $m = 2p - r$  and  $b_m = 2q + 2 - b_r$ . Upon applying (2.11)' to  $b_r$  and  $b_m$  respectively, we obtain (3.2) and the relation

$$(3.3)' \quad (2p - r) \frac{q}{p} - 1 < 2q + 2 - b_r \leq (2p - r) \frac{q}{p} + 1.$$

Upon formally adding the respective members of (3.2) and (3.3)' we obtain the relation

$$-2 < 2 \leq 2,$$

from which we infer that the equality holds in (3.2). Hence  $r$  must be a multiple of  $p$ . But this is impossible if  $p < r < 2p$ . Thus Case II is equally impossible.

The case where (2.11)'' holds is similarly treated, and the proof is complete.

A Sturmian beam or series will be said to have the *cell-period*  $p$  if its cells satisfy the relation

$$(3.4) \quad B_{i+p} = B_i$$

for each admissible  $i$ .

**THEOREM 3.1.** A periodic Sturmian series  $T$  or beam  $R$  with rational frequency  $\alpha = q/p$ , where  $^2$   $(q, p) = 1$ , has the minimum cell-period  $p$ . The  $b$ -lengths  $b_n$  of its  $n$ -chains satisfy the condition

$$(3.5) \quad n\alpha - 1 < b_n < n\alpha + 1,$$

assuming each integral value  $b_n$  which satisfies (3.5).

The  $p$ -chains of  $T$  have the constant  $b$ -length  $q$ . Otherwise there would be infinitely many  $p$ -chains with different cell-indices and with  $b$ -lengths different from  $q$  contrary to Lemma 3.1. Hence  $T$  has the cell-period  $p$ .

<sup>2</sup> The notation  $(q, p) = 1$  shall mean that  $q$  and  $p$  are relatively prime integers.

Let  $s$  be an arbitrary cell-period of  $T$  and let  $r$  be the  $b$ -length of an  $s$ -chain of  $T$ . Then

$$\alpha = \frac{r}{s} = \frac{q}{p}.$$

This is possible only if  $s$  is a multiple of  $p$ . Hence  $p$  is the minimum cell-period of  $T$ .

That (3.5) is satisfied will follow from (2.11) once the equality signs are excluded from (2.11). But an equality can hold in (2.11) only if  $n\alpha$  is an integer or zero, and this implies that  $n$  is a multiple of  $p$ . When  $n = rp$ ,  $b_n = rq$  since a  $p$ -chain of  $T$  has the  $b$ -length  $q$ , and we conclude that  $b_n = n\alpha$ . Hence the equality never prevails in (2.11) and (3.5) holds as stated.

To see that  $b_n$  assumes each integral value which satisfies (3.5) we first note that when  $n$  is a multiple of  $p$ ,  $n\alpha$  is the only value of  $b_n$  which satisfies (3.5). There remains the case where  $n$  is not a multiple of  $p$ . But if for the given  $n$ ,  $b_n$  had but one value,  $n$  would be a period of  $T$ , and hence a multiple of  $p$ , contrary to hypothesis. Hence  $b_n$  assumes each integral value which satisfies (3.5).

A similar proof applies to beams.

The proof of the theorem is complete.

Sturmian series with irrational frequencies will be termed *irrational*.

**THEOREM 3.2.** *The  $b$ -lengths  $b_n$  of the  $n$ -chain of an irrational Sturmian series with frequency  $\alpha$  satisfy the condition*

$$(3.6) \quad n\alpha - 1 < b_n < n\alpha + 1,$$

assuming each integral value  $b_n$  which satisfies (3.6).

The numbers  $b_n$  satisfy (2.11)' or (2.11)'' as we have seen. But when  $\alpha$  is irrational the equality can never prevail in (2.11). Moreover, for each  $n$ ,  $b_n$  assumes the two values defined by (3.6). Otherwise  $T$  would have the cell-period  $n$ , and hence a rational frequency.

The proof of the theorem is complete.

Sturmian series which have rational frequencies but which are not periodic will be termed *skew*. The appropriateness of the term will appear later. An example of a skew Sturmian series has already been given in (3.1). Another example  $T^*$  will be given here. To define  $T^*$  we first define a cell-series  $Z$ . The beam of  $Z$  whose first cell is  $B_m$  shall have the cell-period 5. The  $b$ -lengths of its cells shall have a period block 21211. The beam of  $Z$  whose final cell is  $B_{m-1}$  shall also have the cell-period 5. The  $b$ -lengths of its cells shall have a period block 11212. The  $b$ -lengths of cells of  $Z$  thus form a sequence

$$\cdots (11212)(11212)(21211)(21211) \cdots$$

To obtain  $T^*$  from  $Z$  we replace  $B_m$  in  $Z$  by a cell of  $b$ -length 1. The series  $T^*$  is seen to be Sturmian. Its frequency is  $7/5$ .

To analyze skew Sturmian series we introduce several terms. An  $n$ -chain of a Sturmian series  $T$  whose  $b$ -length is the maximum or minimum among  $b$ -lengths of  $n$ -chains of  $T$  will be said to be of  $\max$  or  $\min$  type respectively. A cell  $B_r$  of  $T$  will be said to be of  $\max$  or  $\min$  type if the chain  $aB_r a$  is of  $\max$  or  $\min$  type respectively.

It follows from Lemma 3.1 that in any skew Sturmian series  $T$  with frequency  $q/p$  there exists one and only one  $p$ -chain whose  $b$ -length is different from  $q$ . This chain will be called the *critical chain* of  $T$ .

**THEOREM 3.3.** *Let  $T$  be a skew Sturmian series with critical  $p$ -chain  $C$ . The beam following (preceding) the initial (final) cell of  $C$  has the cell-period  $p$ . The initial cell  $B$  of  $C$  is identical with the final cell of  $C$  while the cells immediately preceding and following  $C$  are identical and opposite in type to  $B$ .*

Let  $X$  and  $Y$  be respectively the beams preceding the final and following the initial cell of  $C$ . The beams  $X$  and  $Y$  have the cell-period  $p$  since each of their  $p$ -chains has the  $b$ -length  $q$ .

Suppose for simplicity that  $C$  is of  $\max$  type. Let  $B'$  be the terminal cell of  $C$ . The beams

$$(3.7) \quad aBX, \quad YB'a$$

are not periodic for their terminal  $p$ -chains  $C$  have  $b$ -length  $q + 1$ . All the  $p$ -chains in the two beams (3.7) will have the  $b$ -length  $q$  provided their terminal cells are reduced by a unit in  $b$ -length, following which reduction both beams have the cell-period  $p$ . The cells thereby replacing  $B$  and  $B'$  have copies in  $T$  and must be of minimum type. Hence  $B$  and  $B'$  are of maximum type and identical.

That the cell preceding (following)  $C$  in  $T$  is of type opposite to  $B$  follows from the fact that the beams (3.7) are not periodic.

The case where  $C$  is of minimum type is similarly treated.

**THEOREM 3.4.** *The  $b$ -length  $b_n$  of the  $n$ -chains of a skew Sturmian series  $T$  with frequency  $\alpha$  satisfy one of the conditions (2.11). Condition (2.11)'  $\{(2.11)'\}$  is satisfied if the critical chain is of  $\max$  type  $\{\min \text{ type}\}$ . The integers  $b_n$  assume all integral values satisfying (2.11)'  $\{(2.11)'\}$ .*

That the numbers  $b_n$  satisfy one of the conditions (2.11)' or (2.11)'' follows from Theorem 2.3. Let us suppose that the conditions (2.11)' are satisfied. Since  $T$  is not periodic,  $b_n$  must assume two distinct values for each

positive integer  $n$ . Corresponding to a given integer  $n$  there are only two integral values which satisfy (2.11)' and it follows that  $b_n$  must assume all integral values which satisfy (2.11)'. If  $\alpha = q/p$ , where  $(q, p) = 1$ , then  $b_p = q$  or  $q + 1$ . The critical  $p$ -chain of  $T$  must have  $b$ -length  $q + 1$  and hence is of max type.

Analogous arguments hold if the integers  $b_n$  satisfy (2.11)'' and the proof of the theorem is complete.

CONDITION A. A set of  $m$ -chains will be said to satisfy Condition A if,  $n$  being any positive integer not exceeding  $m$ , the  $b$ -lengths of the sub  $n$ -chains of the given set of  $m$ -chains assume at most two values.

LEMMA 3.2. If a set of  $m$ -chains satisfies Condition A, the number of chains in the set cannot exceed  $m + 1$ .

If  $X$  and  $Y$  are  $m$ - and  $n$ -chains respectively,  $XY$  shall mean the  $(m + n)$ -chain whose first  $m$ -chain and last  $n$ -chain are  $X$  and  $Y$  respectively.

The lemma is obviously true if  $m = 1$ . We assume the lemma true for integers not exceeding  $m - 1$  and prove that the lemma holds for the integer  $m > 1$ . If the lemma were not true there would exist a set of  $m + 2$  different  $m$ -chains satisfying Condition A. Let us denote such a set by

$$C_1, C_2, \dots, C_{m+2}.$$

By the hypothesis of the induction, this set contains at most two different 1-chains  $B$  and  $B^*$  and therefore the set can be written in the form

$$(C) \quad C_1 = D_1 B_1, \dots, C_{m+2} = D_{m+2} B_{m+2},$$

where  $B_i, i = 1, 2, \dots, m + 2$ , is either  $B$  or  $B^*$  and the chains of the set

$$(D) \quad D_1, D_2, \dots, D_{m+2}$$

are  $(m - 1)$ -chains. By the hypothesis of the induction, there can be at most  $m$  different  $(m - 1)$ -chains in the set (D). Since the members of the set (C) are assumed to be all different, there cannot be three identical  $(m - 1)$ -chains in the set (D). It follows that there are at least two pairs in the set (D) such that members of the same pair are identical. We can assume the notation so chosen that

$$\begin{aligned} D_1 &= D_2, & D_3 &= D_4, \\ C_1 &= D_1 B, & C_2 &= D_1 B^*, & C_3 &= D_3 B, & C_4 &= D_3 B^*. \end{aligned}$$

Since the members of the set (C) are all different, it follows that  $D_1$  and  $D_3$  must differ in some cell and can be written in the form

$$D_1 = E_1 B_1 F_1, \quad D_3 = E_3 B_3 F_1,$$

where  $E_1, F_1, E_3$  are chains, while one of the pair  $B_1, B_3$  is  $B$  and the other is  $B^*$ . The chains

$$B_1 F_1 B, B_1 F_1 B^*, B_3 F_1 B, B_3 F_1 B^*$$

are subchains of the given set of  $m$ -chains. These four chains contain the same number of cells and their  $b$ -lengths assume three different values. From this contradiction we infer the truth of the lemma.

**LEMMA 3.3.** *Corresponding to a given constant  $\alpha \geq 0$  the set of Sturmian chains satisfying (2.11)'  $\{(2.11)''\}$  contains at most  $n + 1$  different  $n$ -chains.*

For the set of Sturmian  $n$ -chains satisfying (2.11)'  $\{(2.11)''\}$  is a set satisfying Condition A and it follows from Lemma 3.2 that there can be at most  $n + 1$  different  $n$ -chains in the set.

Let  $T$  be a Sturmian series and  $r$  an integer, positive, negative or zero. The Sturmian series  $T'$  which results upon adding  $r$  to the index of each cell of  $T$  will be said to be *similar* to  $T$ . We write  $T' \sim T$ .

**THEOREM 3.5.** *A periodic Sturmian series  $T$   $\{\text{beam } R\}$  with frequency  $\alpha = q/p$ , where  $(q, p) = 1$ , contains  $n + 1$  different  $n$ -chains if  $0 < n < p$  and  $p$  different  $n$ -chains if  $n \geq p$ . Two periodic Sturmian series with the same frequency are similar.*

The series  $T$  has the minimum cell-period  $p$  (cf. Theorem 3.1). It follows that if  $n < p$ ,  $T$  must contain at least  $n + 1$  different  $n$ -chains, for otherwise (cf. SD § 7; the arguments given in SD concern blocks, but similar arguments apply to chains)  $T$  would have a cell-period less than  $p$ . The  $b$ -lengths of the  $n$ -chains of  $T$  satisfy one of the conditions (2.11) and we infer from Lemma 3.3 that  $T$  contains at most  $n + 1$  different  $n$ -chains. Thus  $T$  contains  $n + 1$  different  $n$ -chains if  $0 < n < p$ . Since the number of different  $n$ -chains of  $T$  is a non-decreasing function of  $n$ ,  $T$  contains at least  $p$  different  $n$ -chains if  $n \geq p$ . The periodicity of  $T$  implies that  $T$  contains at most  $p$  different  $n$ -chains.

Let  $T$  and  $T'$  be periodic Sturmian series with the same frequency  $\alpha = q/p$ ,  $(q, p) = 1$ . The  $b$ -lengths of the  $n$ -chains of  $T$  and  $T'$  satisfy (3.5) and hence (2.11)'. It follows from Lemma 3.3 that the totality of  $(p-1)$ -chains in  $T$  and  $T'$  form a set containing at most  $p$  different  $(p-1)$ -chains. But it has been shown that each of the cell-series  $T$  and  $T'$  contains  $p$  different  $(p-1)$ -chains and we infer that  $T$  and  $T'$  contain the same  $(p-1)$ -chains. In particular,  $T$  and  $T'$  contain identical  $(p-1)$ -chains and since the  $b$ -length of any  $p$ -chain of  $T$  or  $T'$  is  $q$ , it follows that  $T$  and  $T'$  contain

identical  $p$ -chains. Since  $T$  and  $T'$  are periodic with cell-period  $p$ , they are similar.

The proof of the theorem is complete.

**THEOREM 3.6.** *A skew Sturmian series  $U$  contains  $n + 1$  different  $n$ -chains for every positive integer  $n$ . Two skew Sturmian series with the same frequency and with critical chains of the same  $b$ -length are similar.*

Let  $n$  be a positive integer. Since  $U$  is not periodic it must contain at least  $n + 1$  different  $n$ -chains and it follows from Theorem 3.4 and Lemma 3.3 that  $U$  contains exactly  $n + 1$  different  $n$ -chains.

Let  $U$  and  $V$  be skew Sturmian series with the same frequency  $\alpha = q/p$ , where  $(q, p) = 1$ , and with critical  $p$ -chains of the same length. The critical  $p$ -chains of  $U$  and  $V$  are either both of  $b$ -length  $q + 1$  or both of  $b$ -length  $q - 1$ . In the former case  $U$  and  $V$  satisfy (2.11)' and in the latter (2.11)''. It follows from Lemma 3.3 that  $U$  and  $V$  contain the same  $n$ -chains and in particular the same critical  $p$ -chains. By virtue of the relation of a skew Sturmian trajectory to its critical chain, as given in Theorem 3.3, we infer that  $U$  and  $V$  are similar.

Let  $X$  be a cell-series and let  $Y$  be the cell-series obtained from  $X$  by inverting the order of the indices of the cells of  $X$ . We term  $Y$  the *inverse* of  $X$ . If  $X$  is a Sturmian series, the inverse of  $Y$  satisfies Condition C and hence is Sturmian. If the inverse  $Y$  of a Sturmian series  $X$  is similar to  $X$ , we term  $X$  *symmetric*.

**COROLLARY.** *A skew Sturmian series is symmetric.*

For if  $X$  is a skew Sturmian series, its inverse  $Y$  is evidently skew Sturmian with frequency equal to that of  $X$  and with critical chain of  $b$ -length equal to that of the critical chain of  $X$ . It follows from Theorem 3.6 that  $Y$  is similar to  $X$  and hence  $X$  is symmetric.

**THEOREM 3.7.** *Two irrational Sturmian trajectories with the same frequency contain the same  $n + 1$  different  $n$ -chains for each positive integer  $n$ .*

Let  $T$  and  $T'$  be irrational Sturmian trajectories with the same frequency  $\alpha$ . Since neither  $T$  nor  $T'$  is periodic, each must contain at least  $n + 1$  different  $n$ -chains for each positive integer  $n$ . Since  $T$  and  $T'$  have the same frequency  $\alpha$  the  $b$ -lengths of the  $n$ -chains of both  $T$  and  $T'$  satisfy (3.6) and hence (2.11)'. We infer from Lemma 3.3 that the totality of  $n$ -chains in both  $T$  and  $T'$  cannot consist of more than  $n + 1$  different  $n$ -chains. It follows that  $T$  and  $T'$  contain the same  $n + 1$  different  $n$ -chains. The proof of the theorem is complete.

**4. Mechanical sequences.** Let  $\alpha$  be a positive real number and  $c$  an arbitrary real number. On the real axis  $-\infty < x < +\infty$  we introduce the set of points

$$(4.0) \quad \cdots, c - 2\beta, c - \beta, c, c + \beta, c + 2\beta, \cdots \quad (\beta = 1/\alpha).$$

We term  $c$  the *pole* of this set of points.

Let  $T(c, \alpha)$   $\{T'(c, \alpha)\}$  denote the cell-series of the form (2.1) in which the  $i$ -th cell  $B_i$  contains as many  $b$ 's as there are points (4.0) in the interval  $i \leq x < i+1$   $\{i < x \leq i+1\}$ . The  $b$ -length of an  $n$ -chain of  $T(c, \alpha)$  or  $T'(c, \alpha)$  is either  $s_n$  or  $s_n + 1$ , where

$$(4.1) \quad n = s_n\beta + r_n \quad (0 \leq r_n < \beta).$$

It follows that  $T(c, \alpha)$  and  $T'(c, \alpha)$  are Sturmian series. Observe that

$$\alpha = \frac{1}{\beta} = \lim_{n \rightarrow \infty} \left( \frac{s_n}{n} + \frac{r_n}{n\beta} \right) = \lim_{n \rightarrow \infty} \frac{s_n}{n},$$

so that  $\alpha$  is the frequency of both  $T(c, \alpha)$  and  $T'(c, \alpha)$ .

When  $\alpha = 0$  we understand that (4.0) is a null set of points. The corresponding cell-series contains no  $b$ 's and will be denoted by either  $T(c, 0)$  or  $T'(c, 0)$ .

If  $c_1 \equiv c_2 \pmod{\beta}$  the corresponding sets (4.0) are identical and  $T(c_1, \alpha) \equiv T(c_2, \alpha)$ ,  $T'(c_1, \alpha) \equiv T'(c_2, \alpha)$ . The set of points congruent to  $x \pmod{\beta}$  will be denoted by  $P(x)$ . The domain of  $P(x)$  will be regarded as a circle  $\Gamma$ . The function  $P(x)$  maps the  $x$ -axis onto the circle  $\Gamma$ . In this map the image on  $\Gamma$  of a neighborhood of a point  $c$  on the  $x$ -axis will be regarded as a neighborhood of  $P(c)$  on  $\Gamma$ . The circle  $\Gamma$  will be taken in the sense which corresponds locally to the sense of increasing  $c$ . The *interval*  $PQ$  on  $\Gamma$ ,  $P \neq Q$ , shall mean the segment of  $\Gamma$  which begins with  $P$  and ends with  $Q$ , taking  $\Gamma$  in its positive sense, and including  $P$  but not  $Q$ . When  $P = Q$ , the interval  $PQ$  shall be the whole of  $\Gamma$ . We term  $\Gamma$  the  $\beta$ -circle.

**LEMMA 4.1.** *If  $P(r) \neq P(n+1)$  and  $\alpha > 0$ , an  $m$ -chain  $[r, n]$  of  $T(c, \alpha)$  is of max or min type respectively according as  $P(c)$  is on the interval  $P(r)P(n+1)$  or the complementary interval  $P(n+1)P(r)$  of the  $\beta$ -circle. If  $P(r) = P(n+1)$  all  $m$ -chains have the same  $b$ -length.*

This follows at once from the conventions upon noting that the type of an  $m$ -chain  $[r, n]$  of  $T(c, \alpha)$  decreases when  $P(c)$  leaves the interval  $P(r)P(n+1)$  and remains invariant as  $P(c)$  varies on this interval, or its complement. In particular, suppose  $s$  is an integer between  $r$  and  $n+1$  inclusive. Suppose  $P(r) \neq P(n+1)$ . Then  $P(s) \neq P(s+1)$  whatever

the integer  $s$ . As  $P(c)$  enters an interval beginning with  $P(s)$ ,  $P(c)$  varying in the positive sense on  $\Gamma$  the cells  $B_{s-1}$  and  $B_s$  change their types to min and max, respectively.

We define the *alternate interval*  $PQ$ ,  $P \neq Q$ , of  $\Gamma$  as the segment of  $\Gamma$  which begins with  $P$  and ends with  $Q$ , taking  $\Gamma$  in its positive sense, and including  $Q$  but not  $P$ . When  $P = Q$ , the alternate interval  $PQ$  shall be the whole of  $\Gamma$ . The proof of the following lemma is analogous to that of Lemma 4.1.

LEMMA 4.1'. *Read Lemma 4.1 with  $T(c, \alpha)$  replaced by  $T'(c, \alpha)$  and with the term interval replaced by alternate interval.*

THEOREM 4.1. *If  $\alpha$  is irrational, two series  $T(c, \alpha)$  and  $T(a, \alpha)$   $\{T'(c, \alpha) \text{ and } T'(a, \alpha)\}$  are identical if and only if  $c \equiv a \pmod{\beta}$ .*

If  $\alpha$  is irrational, the points  $P(n)$ ,  $(n = 1, 2, \dots)$ , are everywhere dense on the  $\beta$ -circle  $\Gamma$ . If  $c \not\equiv a \pmod{\beta}$ ,  $P(c) \neq P(a)$ . There accordingly exist integers  $r$  and  $n$  with  $r < n$  such that  $P(c)$  lies on the interval  $P(r)P(n+1)$  of  $\Gamma$  while  $P(a)$  lies on the complementary interval. It follows from Lemma 4.1 that the chains  $[r, n]$  of  $T(c, \alpha)$  and  $T(a, \alpha)$  are different. If  $a \equiv c \pmod{\beta}$ ,  $T(a, \alpha) \equiv T(c, \alpha)$ . The proof of the theorem is complete for the Sturmian series  $T(c, \alpha)$  and  $T(a, \alpha)$ .

The proof of the theorem for the series  $T'(c, \alpha)$  and  $T'(a, \alpha)$  is similar.

*The residue intervals.* Suppose  $\alpha = q/p$  with  $q > 0$ ,  $p > 0$ , and  $(q, p) = 1$ . Let  $m$  be an arbitrary integer. Then

$$qm = sp + r, \quad 0 \leq r < p,$$

where  $s$  and  $r$  are integers. Hence

$$m = s \frac{p}{q} + \frac{r}{q}.$$

It follows that the numbers  $r/q$  with  $r = 0, 1, \dots, p-1$ , form a complete set of residues  $\pmod{\beta}$  of the rational integers, and the point set  $P(n)$  on the  $\beta$ -circle  $\Gamma$  reduces to the set of  $p$  points  $P(r/q)$ . The latter set is identical with the set of points

$$(4.2) \quad P(0), P(1), \dots, P(p-1)$$

since no two integers for which  $0 \leq n \leq p-1$  are congruent  $\pmod{\beta}$ .

The points (4.2) divide the  $\beta$ -circle  $\Gamma$  into  $p$  successive intervals termed *residue intervals* if the initial but not the terminal point is included in an interval, and the *alternate residue intervals* if the terminal but not the initial point is included in an interval.

The following theorem is an easy consequence of Lemmas 4.1 and 4.1'.

**THEOREM 4.2.** When  $\alpha$  is positive and rational, two cell-series  $T(c, \alpha)$   $\{T'(c, \alpha)\}$  are identical if and only if the corresponding points  $P(c)$  lie on the same residue interval  $\{\text{alternate residue interval}\}$ .

**THEOREM 4.3.** When  $\alpha$  is irrational,  $T(a, \alpha) \equiv T'(c, \alpha)$  if and only if  $a \equiv c \pmod{\beta}$  and  $c \not\equiv m \pmod{\beta}$  where  $m$  is an integer. If  $a \equiv c \equiv m \pmod{\beta}$ ,  $m$  an integer, the corresponding cells of  $T(a, \alpha)$  and  $T'(c, \alpha)$  are equal except that  $B_m$  and  $B_{m-1}$  are of max and min type respectively in  $T(a, \alpha)$  and of opposite types in  $T'(c, \alpha)$ .

If  $c \not\equiv m \pmod{\beta}$ , where  $m$  is an integer, the number of points of the set (4.0) in the interval  $i \leq x < i+1$  is identical with the number in the interval  $i < x \leq i+1$ . Thus the cell  $B_i$  of  $T(c, \alpha)$  is identical with the cell  $B_i$  of  $T'(c, \alpha)$  and  $T(c, \alpha) \equiv T'(c, \alpha)$ . If  $a \equiv c \pmod{\beta}$  it follows from Theorem 4.1 that  $T(a, \alpha) \equiv T(c, \alpha)$  and hence  $T(a, \alpha) \equiv T'(c, \alpha)$ .

Conversely, let us assume that  $T(a, \alpha) \equiv T'(c, \alpha)$ . Since  $\alpha$  is irrational the points  $P(n)$ ,  $n = 1, 2, \dots$ , are everywhere dense on the  $\beta$ -circle  $\Gamma$  and by arguments similar to those given in the proof of Theorem 4.1, it is easily shown that  $a \equiv c \pmod{\beta}$ . If  $c \equiv m \pmod{\beta}$ , the interval  $m-1 < x \leq m$  contains one more point of the set (4.0) than does the interval  $m-1 \leq x < m$ , namely the point  $m$ . It follows that the cell  $B_{m-1}$  is of min type in  $T(a, \alpha)$  and of max type in  $T'(c, \alpha)$ . Similarly, the cell  $B_m$  is of max type in  $T(a, \alpha)$  and of min type in  $T'(c, \alpha)$ . Thus if  $T(a, \alpha) \equiv T(c, \alpha)$  we must have  $a \equiv c \not\equiv m \pmod{\beta}$ .

The second statement of the theorem follows readily.

The following theorem is easily derived with the aid of Theorem 4.2.

**THEOREM 4.4.** When  $\alpha$  is positive and rational, the cell-series  $T(a, \alpha)$  and  $T'(c, \alpha)$  are identical if and only if the residue interval in which  $P(a)$  lies, coincides, except for end points, with the alternate residue interval in which  $P(c)$  lies.

**THEOREM 4.5.** If  $\alpha$  is irrational,  $T(c, \alpha) \sim T(a, \alpha)$   $\{T'(c, \alpha) \sim T'(a, \alpha)\}$  if and only if  $c = a + p\beta + q$ , where  $p$  and  $q$  are integers.

If  $c = a + p\beta + q$  it follows from Theorem 4.1 that  $T(c, \alpha) \equiv T(a + q, \alpha)$ . But the chain  $[r, s]$  of  $T(a, \alpha)$  is identical with the chain  $[r + q, s + q]$  of  $T(a + q, \alpha)$ , independently of the values of  $r$  and  $s$ , and hence  $T(a, \alpha) \sim T(a + q, \alpha) \equiv T(c, \alpha)$ .

To prove the converse we assume that  $T(c, \alpha) \sim T(a, \alpha)$ . It follows that there exists an integer  $q$  such that the cell  $B_i$  of  $T(c, \alpha)$  is identical with the cell  $B_{i-q}$  of  $T(a, \alpha)$  for all integral values of  $i$ . The cell  $B_i$  of

 $T(a+q, \alpha)$  is identical with the cell  $B_i$  of  $T(c, \alpha)$ . Thus  $T(c, \alpha) \equiv T(a+q, \alpha)$  and we infer from Theorem 4.1 that  $c \equiv a+q \pmod{\beta}$ , or  $c = a+p\beta+q$ , where  $p$  and  $q$  are integers.

A similar proof applies to the pair  $T'(c, \alpha)$  and  $T'(a, \alpha)$ . The proof of the theorem is complete.

**THEOREM 4.6.** *If  $\alpha$  is rational the cell-series  $T(c, \alpha)$  and  $T'(c, \alpha)$  are periodic and any two of these cell-series are similar, whatever the value of  $c$ .*

The periodicity of these cell-series is evident. They are all Sturmian series with the same rational frequency  $\alpha$ . It follows from Theorem 3.5 that any two of these cell-series are similar. The proof of the theorem is complete.

If  $\alpha$  is irrational and  $c \not\equiv m \pmod{\beta}$  where  $m$  is an integer, the cell-series  $T(c, \alpha)$  and  $T'(c, \alpha)$  are identical. Thus the class of cell-series  $T(c, \alpha)$  corresponding to a given value of  $\alpha$  includes most of the cell-series  $T'(c, \alpha)$ . However, as stated in the following theorem, there are exceptions.

**THEOREM 4.7.** *If  $\alpha$  is irrational and  $c \equiv m \pmod{\beta}$ , where  $m$  is an integer, the cell-series  $T'(c, \alpha)$  is not similar to any cell-series  $T(a, \alpha)$ .*

Let us suppose that  $T'(c, \alpha)$  and  $T(a, \alpha)$  are similar. It follows that there exists an integer  $q$  such that  $T(a+q, \alpha) \equiv T'(c, \alpha)$ . We infer from Theorem 4.3 that  $c \not\equiv m \pmod{\beta}$ , where  $m$  is an integer. From this contradiction we infer the truth of the theorem.

*The cell-series  $S(m, \alpha)$  and  $S'(m, \alpha)$ .* The preceding cell-series  $T(c, \alpha)$  and  $T'(c, \alpha)$  include no skew Sturmian series. To obtain such cell-series we introduce new mechanical sequences as follows. Let  $c$  be a rational integer  $m$  and  $\alpha$  positive and rational. In  $S(m, \alpha)$  the number of  $b$ 's in  $B_n$  shall equal the number of points of the set  $(4, 0)$  on the intervals

$$n < x \leq n+1, \quad m < x < m+1, \quad n \leq x < n+1,$$

according as  $n < m$ ,  $n = m$ , or  $n > m$ . In  $S'(m, \alpha)$  the number of  $b$ 's in  $B_n$  shall equal the number of points of the set  $(4, 0)$  on the intervals

$$n < x \leq n+1, \quad m \leq x \leq m+1, \quad n < x \leq n+1,$$

according as  $n < m$ ,  $n = m$ , or  $n > m$ . As a special convention we understand that  $S'(m, 0)$  shall consist of null cells except that  $B_m$  shall be  $b$ .  $S(m, 0)$  will not be defined.

**THEOREM 4.8.** *The cell-sequences  $S(m, \alpha)$  and  $S'(m, \alpha)$  are skew Sturmian with a critical chain of min and max type respectively. The cell  $B_m$  is the initial cell of the critical chain of  $S(m, \alpha)$   $\{S'(m, \alpha)\}$ .*

In case  $\alpha = 0$ , all the cells of  $S'(m, \alpha)$  are null save  $B_m$  and the theorem is obvious. We accordingly assume that  $\alpha > 0$ .

To establish the theorem it is sufficient to show that  $S \{S'\}$  is Sturmian. To that end let  $\theta$  be the  $b$ -length of an  $n$ -chain of  $S \{S'\}$  whose initial cell is  $B_r$ . Then  $\theta$  is the number of points of the set  $(4.0)$  on an interval  $I(S) \{I(S')\}$  of length  $n$  beginning at the point  $x = r$ . Various cases arise according to the nature of  $n$  according as  $I$  includes one, both, or neither of its end points. We represent  $n$  in the form

$$n = s_n \beta + r_n, \quad 0 \leq r_n < \beta,$$

and distinguish between the two following cases.

*Case I.*  $r_n \neq 0$ . Here  $I$  contains at most one of the points  $(4.0)$  as an end point and  $\theta = s_n$  or  $s_n + 1$ . The comparison Condition C is accordingly satisfied.

*Case II.*  $r_n = 0$ . When  $r \not\equiv m \pmod{\beta}$ , no point of  $(4.0)$  is at an end point of  $I$  and  $\theta = s_n$ . When  $r \equiv m \pmod{\beta}$ , there are points of  $(4.0)$  at both points of  $I(S) \{I(S')\}$ . We see that  $\theta = s_n$  or  $s_n - 1$  in  $S$  and  $s_n$  or  $s_n + 1$  in  $S'$ . The Condition C is accordingly satisfied.

Thus  $S$  and  $S'$  are Sturmian. They have the frequency  $\alpha$ . They are not periodic by virtue of the definition of  $B_m$ . Moreover  $S$  and  $S'$  are skew Sturmian with critical  $p$ -chain  $[m, m + p - 1]$ . For the  $b$ -lengths of this  $p$ -chain in  $S(m, \alpha)$  or  $S'(m, \alpha)$ , respectively, are the number of points of the set  $(4.0)$  on the intervals

$$m < x < m + q\beta, \quad m \leq x \leq m + q\beta, \quad (p = q\beta),$$

and in either case are different from  $q$ , the length of every other  $p$ -chain. Hence  $B_m$  is the initial cell of the critical chain of  $S$  or  $S'$ .

**5. On the representation of Sturmian series by mechanical sequences.** The mechanical sequences are Sturmian. We show conversely that any Sturmian series is identical with a properly chosen mechanical sequence.

**THEOREM 5.1.** *A periodic Sturmian series  $U$  with frequency  $\alpha$  is identical with  $T(c, \alpha)$  for suitable choice of  $c$ .*

If  $\alpha = 0$  the only symbol appearing in  $U$  and  $T(c, 0)$  is  $a$  and the theorem is evident.

We assume  $\alpha = q/p > 0$ , where  $(q, p) = 1$ . According to Theorem 4.6,  $T(c, \alpha)$  is a periodic Sturmian series. Since  $U$  and  $T(c, \alpha)$  are periodic Sturmian series with the same frequency, we infer from Theorem 3.5 that  $U$ 

and  $T(c, \alpha)$  are similar. The series  $U$  has the cell-period  $p$  and thus there are at most  $p$  different Sturmian series which are similar to  $U$  and such that no two are identical. According to Theorem 4.2, the cell-series  $T(c, \alpha)$  and  $T(a, \alpha)$  are identical only if the points  $P(c)$  and  $P(a)$  lie on the same residue interval. Since there are  $p$  residue intervals corresponding to  $\alpha = q/p$  it follows that there are  $p$  cell-series  $T(c, \alpha)$ , no two of which are identical. Since all of these cell-series are similar to  $U$ , we infer that one of them is identical with  $U$ . The proof of the theorem is complete.

**THEOREM 5.2.** *A skew Sturmian series  $U$  with frequency  $\alpha$  is identical with one of the cell-series  $S(n, \alpha)$  or  $S'(n, \alpha)$  for suitable choice of the integer  $n$ .*

In the case  $\alpha = 0$  the cell-series  $U$  is evidently identical with  $S'(m, 0)$ .

We assume  $\alpha = q/p > 0$ , where  $(q, p) = 1$ . Let  $U$  be a skew Sturmian series with frequency  $\alpha$ , with critical chain of min type and with  $B_m$  as the initial cell of its critical chain. Then  $U$  and  $S(m, \alpha)$  are skew Sturmian series with the same frequency and with critical chains of the same  $b$ -lengths. It follows from Theorem 3.6 that  $U$  and  $S(m, \alpha)$  are similar. According to Theorem 4.8,  $B_m$  is the initial cell of the critical chain of  $S(m, \alpha)$ . It follows from Theorem 3.3 that  $S(m, \alpha)$  and  $U$  are identical.

Similar arguments show that if the critical chain of  $U$  is of max type,  $U$  is identical with  $S'(m, \alpha)$  for suitable choice of  $m$ .

**LEMMA 5.1.** *An  $m$ -chain  $B$  whose  $n$ -chains satisfy the condition*

$$(5.1) \quad n\alpha - 1 < b_n < n\alpha + 1$$

for some  $\alpha \geq 0$  has a copy in the cell-series  $T(c, \alpha)$  for each value of  $c$ .

The case  $\alpha = 0$  is trivial since  $b_n = 0$  for each  $n$  when  $\alpha = 0$ .

If  $\alpha$  is irrational the cell series  $T(c, \alpha)$  contains  $m + 1$  different  $m$ -chains (cf. Theorem 3.7) whose  $n$ -chains satisfy (5.1) (cf. Theorem 3.2). If the  $n$ -chains of a set of  $m$ -chains satisfy (5.1), they satisfy (2.11)' and are Sturmian. It follows from Lemma 3.3 that the number of different  $m$ -chains in such a set cannot exceed  $m + 1$ . Thus  $T(c, \alpha)$  contains all  $m$ -chains whose  $n$ -chains satisfy (5.1) and in particular  $T(c, \alpha)$  contains  $B$ .

If  $\alpha = q/p \neq 0$ , where  $(q, p) = 1$ , arguments similar to those of the irrational case apply if  $m < p$ . It follows from (5.1) that all  $p$ -chains of  $B$  have  $b$ -length  $q$ ;  $B$  is periodic with cell-period  $p$  and is completely determined by its initial  $(p-1)$ -chain  $B^*$  and the integer  $q$ . Since  $T(c, q/p)$  contains all the  $p$  possible  $(p-1)$ -chains whose  $n$ -chains satisfy (5.1) (cf. Theorem 3.5 and proof) it contains  $B^*$ . But  $T(c, q/p)$  is periodic with cell-

period  $p$  and each of its  $p$ -chains is of  $b$ -length  $q$ . It follows that  $T(c, q/p)$  contains  $B$ .

The proof of the lemma is complete.

**THEOREM 5.3.** *A Sturmian series  $U$  with irrational frequency  $\alpha$  is identical with  $T(c, \alpha)$  or  $T'(c, \alpha)$  for at least one value of  $c$ .*

Let  $[r, s: a]$  denote the chain  $[r, s]$  of  $T(a, \alpha)$  and let  $[r, s: a]'$  denote the chain  $[r, s]$  of  $T'(a, \alpha)$ . If  $n$  is any positive integer it follows from Lemma 5.1 that the chain  $[-n, n]$  of  $U$  is identical with a chain  $[-n + p_n, n + p_n: c]$  of  $T(c, \alpha)$  and hence that  $[-n, n]$  is identical with the chain  $[-n, n: a_n]$  of  $T(a_n, \alpha)$  where  $a_n = c - p_n$ . The points  $P(a_n)$  of  $\Gamma$  have a cluster point  $P(a)$  and we can assume the sequence  $n_i$ , ( $i = 1, 2, \dots$ ), so chosen that the points  $a_{n_1}, a_{n_2}, \dots$  vary in one sense on the  $x$ -axis and approach  $x = a$  as a limit point. With increasing  $i$ , the points

$$(5.2) \quad a_{n_i} - m\beta, \dots, a_{n_i} - \beta, a_{n_i}, a_{n_i} + \beta, \dots, a_{n_i} + m\beta,$$

approach the points

$$(5.3) \quad a - m\beta, \dots, a - \beta, a, a + \beta, \dots, a + m\beta,$$

respectively, either from the right or from the left. If  $a \equiv k \pmod{\beta}$  for no integer  $k$ , no point of the set (5.3) is integral. For a given  $m$  and  $i$  sufficiently large the chain  $[-m, m: a_{n_i}]$  is identical with the chain  $[-m, m: a]$ . If  $i$  is also chosen so large that  $m \leq n_i$ , the chain  $[-m, m]$  of  $U$  and the chain  $[-m, m: a_{n_i}]$  are identical. It follows that the chain  $[-m, m]$  of  $U$  is identical with the chain  $[-m, m: a]$  of  $T(a, \alpha)$  for every positive integer  $m$  and hence  $U$  is identical with  $T(a, \alpha)$ .

If  $a \equiv k \pmod{\beta}$ , where  $k$  is an integer, and the points (5.2) approach the points (5.3) from the right, the chains  $[-m, m: a_{n_i}]$  and  $[-m, m: a]$  are again identical for fixed  $m$  and for sufficiently large  $i$ . Again  $U$  is identical with  $T(a, \alpha)$ .

If  $a \equiv k, \pmod{\beta}$ , where  $k$  is an integer and the points (5.2) approach the points (5.3) from the left it is easily seen that the chain  $[-m, m: a_{n_i}]$  and the chain  $[-m, m: a]$  of  $T'(a, \alpha)$  are identical for fixed  $m$  and for  $i$  sufficiently large. In this case the chain  $[-m, m]$  of  $U$  is identical with the chain  $[-m, m: a]$  of  $T'(a, \alpha)$  for every positive integer  $m$ . But this implies the identity of  $U$  and  $T'(a, \alpha)$ .

The proof of the theorem is complete.

**6. The continuation of Sturmian series.** A Sturmian  $n$ -chain which appears as a subchain of a Sturmian series  $T$  will be said to admit  $T$  as a Sturmian continuation.

**THEOREM 6.1.** *Each Sturmian chain  $x$  admits aleph continuations.*

By virtue of Theorem 2.3 there exists an open interval of values of  $\alpha$  such that the  $n$ -chains of  $x$  satisfy the relations (5.1). It follows from Lemma 5.1 that for each such value of  $\alpha$  there exists a constant  $c$  such that  $T(c, \alpha)$  contains a copy of  $x$ . If  $\alpha \neq \alpha'$  the cell series  $T(c, \alpha)$  and  $T(a, \alpha')$  are not identical so that there are aleph Sturmian continuations of  $x$ .

A Sturmian beam whose cells  $B_i$  are respectively identical with the cells  $B'_i$  with the same index in a Sturmian series  $T$  will be said to admit  $T$  as a *Sturmian continuation*.

**THEOREM 6.2.** *Each Sturmian beam  $R$  with irrational frequency  $\alpha$  admits at least one and at most two Sturmian continuations. In the case where  $R$  admits different continuations these continuations are identical respectively with the cell-series  $T(m, \alpha)$  and  $T'(m, \alpha)$  for a suitable choice of the integer  $m$ .*

If the Sturmian beam  $R$  with irrational frequency admits a Sturmian continuation, we infer from Theorem 5.3 that this continuation is identical with one of the cell series  $T(c, \alpha)$  or  $T'(c, \alpha)$  for a suitable choice of  $c$ . The Sturmian beam  $R$  does not admit two distinct Sturmian continuations of the form  $T(c, \alpha)$  and  $T(a, \alpha)$ . For  $T(c, \alpha)$  and  $T(a, \alpha)$  would then have a common beam and it would follow as in the proof of Theorem 4.1 that  $c \equiv a \pmod{\beta}$ , and hence  $T(c, \alpha) \equiv T(a, \alpha)$ . Similarly  $R$  admits at most one Sturmian continuation of the form  $T'(c, \alpha)$ .

Essentially as in the proof of Theorem 5.3, so here it follows that  $R$  possesses at least one continuation of the form  $T(c, \alpha)$  or  $T'(c, \alpha)$ . If  $T(c, \alpha)$  and  $T'(a, \alpha)$  are different Sturmian continuations of  $R$ , it would follow as in the proof of Theorem 4.1 that  $a \equiv c \pmod{\beta}$ . But since  $T(c, \alpha) \not\equiv T'(a, \alpha)$  we conclude from Theorem 4.3 that  $c \equiv m \pmod{\beta}$  where  $m$  is a suitably chosen integer. But then  $T(c, \alpha)$  and  $T'(a, \alpha)$  are identical with  $T(m, \alpha)$  and  $T'(m, \alpha)$  respectively. The proof of the theorem is complete.

**THEOREM 6.3.** *A non-periodic Sturmian beam  $R$  with rational frequency  $\alpha$  admits a unique Sturmian continuation.*

Without loss of generality we can assume that  $R$  is of the form

$$aB'_k aB'_{k+1} a \cdots$$

If  $\alpha = q/p$ , where  $(q, p) = 1$ , it follows from Lemma 3.1 that there exists one and only one  $p$ -chain of  $R$  whose  $b$ -length is different from  $q$ . We term this chain the *critical chain  $C$*  of  $R$ . Exactly as in the proof of Theorem 3.3, so here it follows that the beam following the initial cell  $B'_m$  of  $C$  and the chain preceding the terminal cell of  $C$  are periodic with cell-period  $p$ .

The  $b$ -length of the  $n$ -chains of  $R$  satisfy one of the conditions (2.11), say (2.11)". The  $b$ -lengths of the  $n$ -chains of  $S(m, \alpha)$  also satisfy (2.11)" and it follows as in the proof of Theorem 3.6 that the critical  $p$ -chains of  $R$  and  $S(m, \alpha)$  are identical. That their cells have the same indices follows from our choice of  $m$ . In view of the relation of  $S(m, \alpha)$  to its critical  $p$ -chain as disclosed in Theorem 3.3 and the relation of  $R$  to its critical  $p$ -chain, we can affirm that  $R$  appears as a beam of  $S(m, \alpha)$  and of no other skew Sturmian series.

In the case where  $R$  satisfies (2.11)' similar arguments apply and show that  $S'(m, \alpha)$  is the unique continuation of  $R$ .

The proof of the theorem is complete.

**THEOREM 6.4.** *A periodic Sturmian beam  $R$  with rational frequency  $\alpha = q/p > 0$  admits three dissimilar Sturmian continuations of which one is periodic, and two are skew with critical chains of different type. If  $\alpha = 0$ ,  $R$  admits two Sturmian continuations of which one is periodic and the other is skew.*

The proof of Theorem 3.5 shows that if two periodic Sturmian beams have the same frequency  $\alpha = q/p$  where  $(q, p) = 1$ , they have the same cell-period  $p$  and contain the same  $p$ -chains. If  $\alpha > 0$ , each of the cell-series  $T(c, \alpha)$ ,  $S(m, \alpha)$  and  $S'(m, \alpha)$  contains a periodic beam similar to  $R$ . If  $c$  and  $m$  are suitably chosen, each of these cell-series will be a continuation of  $R$ . The cell-series  $T(c, \alpha)$ ,  $S(m, \alpha)$  and  $S'(m, \alpha)$  are dissimilar and it follows from Theorems 3.5 and 3.6 that any other Sturmian series with frequency  $\alpha$  is similar to one of these.

If  $\alpha = 0$  it is easily seen that  $T(c, 0)$  and  $S'(m, 0)$ , where  $m$  is a suitably chosen integer, are the only dissimilar Sturmian continuations of  $R$ .

The proof of the theorem is complete.

We distinguish between  $T(c, \alpha)$  and  $T'(c, \alpha)$  by assigning a *type-index*  $+1$  or  $-1$  respectively to these series. We can similarly assign a *type-index*  $1$  or  $-1$  to the series  $S(m, \alpha)$  and  $S'(m, \alpha)$  respectively. Thus every Sturmian series  $T$  possesses a frequency, at least one pole and a type-index. As we have seen,  $T$  admits a mechanical continuation uniquely determined by these numerical characteristics.

In Part II a class of similar Sturmian series will be called a Sturmian trajectory. We note that the members of such a class admit the same numerical characteristics.

## II. THE RECURRENCY FUNCTION.

**7. Sturmian trajectories and rays.** We return to the concept of trajectories and I-trajectories of SD, using the preceding symbols  $a$  and  $b$  as

generating symbols. Recall that an I-trajectory  $\Lambda$  is an indexed sequence of the form

$$(7.1) \quad \cdots c_{-2}c_{-1}c_0c_1c_2 \cdots$$

in which the symbol  $c_i$  is  $a$  or  $b$ . The class of I-trajectories "similar" to  $\Lambda$  is a trajectory  $\Omega$  represented by  $\Lambda$ .

Let  $x$  be an  $m$ -block of  $\Omega$ . The number of symbols  $a$  or  $b$  in  $x$  will be termed the  $a$ -length or  $b$ -length respectively of  $x$  and written  $a(x)$  or  $b(x)$ . Corresponding to the comparison condition of § 2 we here introduce the following condition.

S. Under Condition S the  $a$ -lengths ( $b$ -lengths) of two  $m$ -blocks with the same  $m$  shall differ by at most one.

A trajectory whose blocks satisfy Condition S will be termed a *Sturmian trajectory*.

Prior to the present section we have been considering Sturmian series. Such series are sequences in which the cells are indexed rather than the symbols  $a$  and  $b$ . They are accordingly logically distinct from indexed trajectories. In the latter the individual symbols  $a$  and  $b$  are indexed. Each Sturmian series  $T$  however defines a trajectory  $\Omega$  consisting of the symbols  $a$  and  $b$  appearing in  $T$  ordered as in  $T$ . We shall say that  $\Omega$  is *represented* by  $T$ .

In any Sturmian trajectory at least one of the symbols  $a$  or  $b$  appears infinitely many times preceding and following any given symbol. If in particular the symbol  $a$  does not so appear, the trajectory  $T$  must have one of the two following *special* forms:

$$(7.2) \quad \cdots b b b b b \cdots,$$

$$(7.3) \quad \cdots b b a b b \cdots.$$

These trajectories will be called  $b$ -trajectories.

The trajectories defined by Sturmian series always include infinitely many  $a$ 's and so never include the  $b$ -trajectories. More precisely, we have the following theorem.

**THEOREM 7.1.** *The trajectories defined by Sturmian series satisfy Condition S and include all such trajectories except the  $b$ -trajectories.*

Let  $T$  be a Sturmian series and let  $\Omega$  be the trajectory defined by  $T$ . Let  $x$  and  $y$  be arbitrary  $m$ -blocks of  $\Omega$ . Let  $u$  be the chain of maximum  $a$ -length in  $x$ , and  $v$  a chain of minimum  $a$ -length in  $T$  containing  $y$ . We see that  $a(v) \leq a(y) + 2$ , and that  $a(u) = a(x)$ . If it were true that

$$(7.4) \quad a(y) + 2 \leq a(x),$$

it would follow that  $a(v) \leq a(u)$  and there would be a subchain of  $u$  with the  $a$ -length of  $v$ . We could then infer from Condition C that

$$(7.5) \quad b(v) \leq b(u) + 1.$$

From (7.4) and (7.5) we find that

$$a(y) + b(v) \leq a(x) + b(u) - 1.$$

But this is impossible since

$$m \leq a(y) + b(v), \quad a(x) + b(u) \leq m.$$

Relation (7.4) is accordingly false. We infer  $|a(x) - a(y)| \leq 1$ . Upon recalling that  $x$  and  $y$  have the same length  $m$  we conclude that  $|b(x) - b(y)| \leq 1$ . The trajectory  $\Omega$  thus satisfies S.

Conversely, let  $\Omega$  be an arbitrary Sturmian trajectory which is not a  $b$ -trajectory. It is clear that there are no unending sequences of  $b$ 's in  $\Omega$ . The symbols  $b$  of  $\Omega$  can therefore be grouped into maximal blocks of symbols  $b$  each preceded and followed by a symbol  $a$ . There accordingly exists a cell-sequence  $T$  whose symbols  $a$  and  $b$  appear in  $T$  in their order in  $\Omega$ . It remains to prove that the chains of  $T$  satisfy Condition C.

Let  $x$  and  $y$  be two  $s$ -chains of  $T$ . If  $b(y) < b(x) - 1$ , the subblock of  $x$  obtained by dropping the two terminal  $a$ 's of  $x$  would contain a subblock  $z$  of the length of  $y$ . Then  $a(y) - a(z) \geq 2$ , contrary to the fact that  $\Omega$  satisfies Condition S. Hence  $b(y) \geq b(x) - 1$ . Similarly  $b(x) \geq b(y) - 1$ . Thus  $T$  satisfies Condition C.

We have seen that a Sturmian trajectory  $\Omega$  which is not a  $b$ -trajectory is representable by a Sturmian series  $T$ . The  $n$ -chains of  $T$  will be termed  $n$ -chains of  $\Omega$ . It is clear that the class of  $n$ -chains of  $\Omega$  is independent of the choice of the Sturmian series  $T$  representing  $\Omega$ .

A non-special Sturmian trajectory  $\Omega$  will be said to have the frequency  $\alpha$  of any Sturmian series  $T$  representing  $\Omega$ . It is clear that  $\alpha$  is independent of the choice of Sturmian series  $T$  representing  $\Omega$ . A special Sturmian trajectory will be said to have the frequency  $\alpha = \infty$ .

A Sturmian trajectory  $\Omega$  defined by an irrational or skew Sturmian series, respectively, will be termed *irrational* or *skew*. The special trajectory (7.3) will also be termed skew Sturmian. Sturmian trajectories defined by periodic Sturmian series are periodic in the sense of SD. They include all periodic Sturmian trajectories except (7.2).

A trajectory  $\Omega$  is recurrent if corresponding to any positive integer  $n$  there exists an integer  $m$  such that each  $m$ -block of  $\Omega$  contains a copy of every  $n$ -block of  $\Omega$ . The least such value of  $m$  is called the  $n$ -th *recurrency index*

 $R(n)$  of  $\Omega$  and the function  $R(n)$  is termed the recurrency function of  $\Omega$  (cf. SD, p. 827). It is clear that a skew Sturmian trajectory is not recurrent. We shall show that all other Sturmian trajectories are recurrent.

The Sturmian trajectory  $\cdots bbb\cdots$  has the recurrency function  $R(n) = n$ . Any other periodic Sturmian trajectory has a finite rational frequency  $\alpha$  and is represented by  $T(0, \alpha)$ . It is clear that  $\Omega$  is recurrent. The recurrency function of  $\Omega$  depends merely on  $\alpha$  and will be denoted by  $R(n, \alpha)$ .

To show that irrational Sturmian trajectories are recurrent we shall need the following lemma.

**LEMMA 7.1.** *If  $\Omega$  is a Sturmian trajectory with frequency  $\alpha$  and  $\Omega'$  is a limit trajectory of  $\Omega$ , then  $\Omega'$  is a Sturmian trajectory with frequency  $\alpha$ .*

Since  $\Omega'$  is a limit trajectory of  $\Omega$ , every block of  $\Omega'$  appears in  $\Omega$ . Hence  $\Omega'$  satisfies Condition S and is Sturmian. Every  $n$ -chain of  $\Omega'$  appears in  $\Omega$ , and since the definition of the frequency  $\alpha$  leaves the choice of  $n$ -chains arbitrary subject to the condition that  $n$  become infinite, it appears that  $\Omega$  and  $\Omega'$  have the same frequency. The proof of the lemma is complete.

Now consider a Sturmian trajectory  $\Omega$  with irrational frequency  $\alpha$ . Any limit trajectory  $\Omega'$  of  $\Omega$  is Sturmian and has the frequency  $\alpha$ . It follows from Theorem 3.7 that  $\Omega$  and  $\Omega'$  contain the same chains and hence the same blocks. The permutation number  $P(n)$  of  $\Omega$  (cf. SD, § 6) is accordingly identical with that of  $\Omega'$ , so that  $\Omega$  is a minimal trajectory. A minimal trajectory is recurrent as stated in Theorem 7.2 of SD. Finally, the recurrency function of  $\Omega$  depends only on  $\alpha$ . For the chains and blocks of  $\Omega$  are exactly those of  $T(0, \alpha)$  so that the recurrency function of  $\Omega$  is that of  $T(0, \alpha)$ . We thus have the following theorem.

**THEOREM 7.2.** *Any Sturmian trajectory with irrational frequency is recurrent with a recurrency function  $R(n, \alpha)$  uniquely determined by  $\alpha$ .*

**8. The derivation of Sturmian trajectories.** Let  $\Omega$  be a Sturmian trajectory represented by a cell-sequence

$$(8.1) \quad \cdots aB_{-1}aB_0aB_1a \cdots$$

Corresponding to  $\Omega$  we introduce a new trajectory  $\Omega'$  with an indexed representation

$$(8.2) \quad \cdots c_{-2}c_{-1}c_0c_1c_2 \cdots$$

defined as follows. Let  $c_i = a$  if  $B_i$  is of minimum type, and let  $c_i = b$  if  $B_i$  is of maximum type. If all cells  $B_i$  are of the same type let  $c_i = a$  for all  $i$ . The trajectory  $\Omega'$  will be said to be *derived* from  $\Omega$  and the I-representation

(8.2) of  $\Omega'$  will be said to *correspond* to the representation (8.1) of  $\Omega$ . We proceed with a proof of the following theorem.

**THEOREM 8.1.** *Let  $\Omega'$  be a trajectory derived from a recurrent Sturmian trajectory  $\Omega$  with a frequency  $\alpha$ . The trajectory  $\Omega'$  is Sturmian and has a frequency*

$$(8.3) \quad \alpha' = \frac{\omega}{1 - \omega}$$

where  $^3 \omega = \alpha - [\alpha]$ .

Let  $k$  be the number of  $b$ 's in a cell of  $\Omega$  of minimum type. Suppose  $\Omega$  represented by (8.1). Let  $x$  be an arbitrary  $n$ -chain of (8.1) and let  $y$  be the corresponding  $n$ -block of (8.2). Let  $b_n$  denote the  $b$ -length of  $x$  and let  $n_a$  and  $n_b$  denote the  $a$ -length and  $b$ -length respectively of  $y$ . Each symbol  $a$  in (8.2) corresponds to a cell of (8.1) of  $b$ -length  $k$ , and each symbol  $b$  of (8.2) corresponds to a cell of (8.1) of  $b$ -length  $k + 1$ . Hence

$$b_n = kn_a + (k + 1)n_b.$$

But  $n_a + n_b = n$  so that  $b_n$  may be given the forms

$$(8.4) \quad b_n = (k + 1)n - n_a = kn + n_b.$$

Since (8.1) is a Sturmian series,  $b_n$  varies by at most one for different  $n$ -chains  $x$  of (8.1). Hence the values of  $n_a$   $\{n_b\}$  differ by at most one for different  $n$ -blocks  $y$  of (8.2). Thus  $\Omega'$  is Sturmian.

It remains to evaluate the frequency  $\alpha'$  of  $\Omega'$ . First observe that the symbol  $a$  occurs infinitely many times preceding and following each symbol of (8.2) since  $\Omega$  is recurrent. Suppose the block  $y$  of (8.2) is an  $m$ -chain. Then  $m = n_a - 1$  and

$$\alpha' = \lim_{m \rightarrow \infty} \frac{n_b}{m} = \lim_{n \rightarrow \infty} \frac{n_b}{n_a - 1} = \lim_{n \rightarrow \infty} \frac{n_b}{n_a}.$$

Upon making use of (8.4) we see that

$$\alpha' = \lim_{n \rightarrow \infty} \frac{b_n - kn}{(k + 1)n - b_n} = \frac{\alpha - k}{(k + 1) - \alpha}.$$

If  $\alpha$  is not an integer it follows from (2.11) that  $k$  is the least integer such that

$$\alpha - 1 < k < \alpha + 1.$$

Hence  $k = [\alpha]$ . If  $\alpha$  is an integer each cell of  $\Omega$  has the  $b$ -length  $\alpha$  and  $k = \alpha = [\alpha]$ . Hence (8.3) holds as stated.

<sup>3</sup>  $[\alpha]$  is the maximum integer not exceeding  $\alpha$ .

**COROLLARY.** *If  $\Omega$  is periodic or irrational, then  $\Omega'$  is respectively periodic or irrational.*

For  $\Omega'$  is recurrent and  $\alpha'$  is rational or irrational according as  $\alpha$  is rational or irrational.

Let  $\Omega$  be a recurrent Sturmian trajectory with frequency  $\alpha$  and let  $\Omega'$  be the trajectory derived from  $\Omega$ . Since  $\Omega$  is recurrent it has the following property of *chain recurrence*. Given any positive integer  $n$  there exists an integer  $m$  such that every  $m$ -chain of  $\Omega$  contains a copy of every  $n$ -chain of  $\Omega$ . The least such integer  $m$  will be denoted by  $\rho(n, \alpha)$  and termed the *chain recurrency function* of  $\Omega$ . If  $\alpha'$  is the frequency of  $\Omega'$  it is clear that

$$\rho(n, \alpha) = R(n, \alpha') = R\left(n, \frac{\omega}{1-\omega}\right)$$

where  $\omega = \alpha - [\alpha]$ . In particular, if  $0 \leq \alpha < 1$ , then  $[\alpha] = 0$  and  $\omega = \alpha$  so that

$$(8.5) \quad \rho(n, \alpha) = R\left(n, \frac{\alpha}{1-\alpha}\right), \quad (0 \leq \alpha < 1).$$

Upon setting

$$\delta = \frac{\alpha}{1-\alpha}, \quad (0 \leq \alpha < 1)$$

we find that

$$\alpha = \frac{\delta}{1+\delta}, \quad (0 \leq \delta < \infty)$$

so that (8.5) takes the form

$$(8.6) \quad R(n, \delta) = \rho\left(n, \frac{\delta}{1+\delta}\right), \quad (0 \leq \delta < \infty).$$

The recurrency function  $R(n, \delta)$  of recurrent Sturmian trajectories will accordingly be known once we have determined the chain recurrency function  $\rho(n, \alpha)$  for  $0 \leq \alpha < 1$ . We proceed with a study of chain recurrency functions.

**9. The determination of  $\rho(n, \alpha)$  in terms of the functions  $E(\epsilon, \alpha)$  and  $l(n, \alpha)$ .** The function  $\rho(n, \alpha)$  is the chain recurrency function of  $T(c, \alpha)$  and is independent of  $c$ . We shall suppose that  $\alpha$  is irrational inasmuch as the recurrency function of a trajectory with period  $\omega$  is  $\omega + n - 1$  for  $n \geq \omega$ .

We introduce the points

$$(9.0) \quad P(c+1), P(c+2), \dots, P(c+n), \quad (n \geq 1)$$

on the  $\beta$ -circle  $\Gamma$ . These points are all distinct since  $\alpha$  is irrational. They determine  $n$  non-overlapping intervals  $PQ$  on  $\Gamma$ , where in the special case  $n=1$ ,  $P=Q$  and  $PQ$  is the whole of  $\Gamma$ . (For the conventions concerning intervals  $PQ$  see §4.) Let this set of intervals be denoted by  $I(c, n, \alpha)$ .

Since the set (9.0) can be obtained from a similar set with  $c$  replaced by  $c'$  by a rotation of  $\Gamma$  into itself, the lengths of the shortest and longest intervals of  $I(c, n, \alpha)$  are independent of  $c$  and will be denoted by  $l(n, \alpha)$  and  $L(n, \alpha)$  respectively. When  $n$  is infinite in (9.0) the points (9.0) are everywhere dense on  $\Gamma$  and it follows that

$$\lim_{n \rightarrow \infty} l(n, \alpha) = \lim_{n \rightarrow \infty} L(n, \alpha) = 0.$$

Let  $\epsilon$  be a constant such that  $0 < \epsilon \leq \beta$ . Let  $E(\epsilon, \alpha)$  be the least integer  $m$  such that the maximum of the lengths of intervals of  $I(c, m, \alpha)$  is at most  $\epsilon$ . It is clear that  $E(\epsilon, \alpha)$  is independent of  $c$  in (9.0). We term  $E(\epsilon, \alpha)$  the *ergodic function belonging to  $\alpha$* .

Recall that  $[r, s: c]$  denotes the chain  $[r, s]$  of  $T(c, \alpha)$ .

**LEMMA 9.1.** *A set of  $n$ -chains*

$$[1, n : a_i], \quad (i = 1, 2, \dots, k),$$

contains all  $n$ -chains of  $T(c, \alpha)$  if and only if there is a point of the set  $P(a_i)$ ,  $(i = 1, \dots, k)$ , in each of the intervals of the set  $I(0, n + 1, \alpha)$ .

An arbitrary  $n$ -chain  $[r, s]$  of  $T(c, \alpha)$  is identical with the chain  $[1, n]$  of  $T(c - r, \alpha)$ . Hence the  $n$ -chains of  $T(c, \alpha)$  are found among the chains  $[1, n]$  of  $T(a, \alpha)$  for suitable choices of  $a$ . Observe that two  $n$ -chains  $[1, n]$  of  $T(a, \alpha)$  and  $T(a', \alpha)$  will be identical if corresponding subchains have the same type. Lemma 4.1 gives the conditions under which two such subchains are of the same type, stating these conditions in terms of the intervals of  $\Gamma$  defined by the points

$$P(1), \dots, P(n + 1).$$

Lemma 9.1 follows from Lemma 4.1.

**THEOREM 9.1.** *The chain recurrency function  $\rho(n, \alpha)$  of a recurrent Sturmian trajectory has the value*

$$(9.1) \quad \rho(n, \alpha) = E[l(n + 1, \alpha), \alpha] + n - 1.$$

We shall begin by proving the following:

(a) *If  $m$  is an integer which equals the right member of (9.1), then any  $m$ -chain  $x$  of  $T(c, \alpha)$  contains every  $n$ -chain of  $T(c, \alpha)$ .*

The  $m$ -chain  $x$  is identical with an  $m$ -chain  $[1, m: a]$  for a suitable choice of  $a$ . Since  $m \geq n$ , the chain  $[1, m: a]$  contains the  $n$ -chains

$$[1, n: a], [2, n + 1: a], \dots, [m - n + 1, m: a].$$

These chains are respectively identical with the chains

$$(9.2) \quad [1, n: a], [1, n: a - 1], \dots, [1, n: a - m + n].$$

According to Lemma 9.1, the set (9.2) contains all  $n$ -chains of  $T(c, \alpha)$  provided there is a point of the set

$$(9.3) \quad P(a), P(a-1), \dots, P(a-m+n)$$

in each of the intervals of  $I(0, n+1, \alpha)$ .

By hypothesis in (a)

$$m-n+1 = E[l(n+1, \alpha), \alpha]$$

and it follows from the definition of  $E(\epsilon, \alpha)$  that the maximum length of the non-overlapping intervals on  $\Gamma$  defined by the points (9.3) is at most  $l(n+1, \alpha)$ . But the length of the shortest of the intervals  $I(0, n+1, \alpha)$  is  $l(n+1, \alpha)$  and we conclude that there is a point of the set (9.3) in each of the intervals of  $I(0, n+1, \alpha)$ . The set (9.2) and hence  $[1, m:a]$  and  $x$  contain each  $n$ -chain of  $T(c, \alpha)$ . The proof of (a) is complete.

It follows from (a) that when  $m$  equals the right member of (9.1)  $\rho(n, \alpha) \leq m$ . Hence

$$(9.4) \quad \rho(n, \alpha) \leq E[l(n+1, \alpha), \alpha] + n - 1.$$

We shall now suppose that  $m$  is an integer such that

$$(9.5) \quad 0 < m - n + 1 < E[l(n+1, \alpha), \alpha]$$

and show that there exists an  $m$ -chain of  $T(c, \alpha)$  which does not contain every  $n$ -chain of  $T(c, \alpha)$ .

When (9.5) holds there is an interval  $\Delta(a)$  of  $\Gamma$  of length  $l(n+1, \alpha)$  containing none of the points (9.3). By choosing  $a$  properly, the interval  $\Delta(a)$  can be brought into coincidence with any given interval of length  $l(n+1, \alpha)$  of  $\Gamma$ . There is an interval  $\Delta^*$  of length  $l(n+1, \alpha)$  in the set  $I(0, n+1, \alpha)$  and we can assume  $a$  so chosen that the interval  $\Delta(a)$  coincides with  $\Delta^*$ . But then the set (9.2) of  $n$ -chains does not contain all  $n$ -chains of  $T(c, \alpha)$  so that the  $m$ -chain  $[1, m:a]$  does not contain all  $n$ -chains of  $T(c, \alpha)$ . But the chain  $[1, m:a]$  is identical with an  $m$ -chain of  $T(c, \alpha)$ , for the cell-series  $T(c, \alpha)$  and  $T(a, \alpha)$  contain the same set of  $m$ -chains. Thus, if (9.5) holds, there is an  $m$ -chain of  $T(c, \alpha)$  which does not contain all  $n$ -chains of  $T(c, \alpha)$ . We conclude that

$$(9.6) \quad \rho(n, \alpha) \geq E[l(n+1, \alpha), \alpha] + n - 1.$$

The theorem follows from (9.4) and (9.6).

**10. The evaluation of the recurrency function of Sturmian trajectories.** According to (8.6) the recurrency function  $R(n, \alpha)$  of a recurrent Sturmian trajectory with frequency  $\alpha > 0$  is the chain recurrency function of a Sturmian trajectory with frequency  $\alpha(1 + \alpha)^{-1} = \gamma$ . As given by (9.1),

the chain recurrency function  $\rho(n, \gamma)$  is completely determined by the function  $E[l(n+1, \gamma), \gamma]$ . We shall show that the latter function bears a simple relation to the denominators  $D_v$  of the successive convergents of the continued fraction representing  $\gamma$ .

According to its definition  $l(n, \alpha)$ ,  $n \geq 1$ ,  $\alpha$  irrational, is the length of the shortest of the intervals of  $\Gamma$  determined by the points

$$(10.0) \quad P(c+1), P(c+2), \dots, P(c+n).$$

Thus  $l(n+1, \alpha)$ , where  $n \geq 1$ , is the length of an interval  $P(c+i)P(c+j)$  of  $\Gamma$  where  $i \neq j$  and  $i$  and  $j$  lie between 1 and  $n+1$  inclusive. But the length of such an interval is  $|s - r\beta| \neq 0$ , where  $s = |i - j|$  and  $r$  is a properly chosen integer. Thus

$$l(n+1, \alpha) = |s - r\beta|$$

where  $s$  is an integer such that  $0 < s \leq n$ . Conversely, if  $s$  is an integer such that  $0 < s \leq n$  and  $r$  is any integer, then either the length of the interval  $P(c+1)P(c+s+1)$  or that of its complement on  $\Gamma$  does not exceed  $|s - r\beta|$  and hence

$$l(n+1, \alpha) \leq |s - r\beta|.$$

Hence we have the following lemma.

LEMMA 10.0. *The function  $l(n+1, \alpha)$  is the least positive value of*

$$|s - r\beta| = \frac{1}{\alpha} |s\alpha - r| \quad (\alpha > 0)$$

as  $r$  ranges over all integral values and  $s$  assumes the values  $1, 2, \dots, n$ .

We are concerned with the behavior of  $R(n, \alpha)$  for large values of  $n$ . If  $\alpha = q/p$  where  $(p, q) = 1$ , the Sturmian trajectory has the period  $p+q$  and

$$R(n, \alpha) = p + q + n - 1, \quad n \geq p+q.$$

We turn to the case in which  $\alpha$  is irrational. Let

$$\alpha = [b_0, b_1, b_2, \dots]$$

be the development of  $\alpha$  as a continued fraction (cf. Perron, p. 39). The integers  $b_i$  are uniquely determined by  $\alpha$  and with the possible exception of  $b_0$  are positive. The successive convergents  $A_v/B_v$ ,  $v \geq 0$ , of  $\alpha$  are determined recursively by the formulas

$$(10.1) \quad \begin{cases} A_{-1} = 1, & A_0 = b_0, & A_v = b_v A_{v-1} + A_{v-2}, & (v \geq 1), \\ B_{-1} = 0, & B_0 = 1, & B_v = b_v B_{v-1} + B_{v-2}, & (v \geq 1). \end{cases}$$

As is well known, the integers  $A_v$  and  $B_v$  are relatively prime and

(10.2)

$$1 = B_0 \leq B_1 < B_2 < \dots$$

Set

$$M_v = B_v - A_v \beta.$$

LEMMA 10.1. *Corresponding to a given irrational  $\alpha, l(n+1, \alpha)$  is constant on each interval of the form  $B_{v-1} \leq n < B_v$ , ( $v > 0$ ) and there has the value  $|M_{v-1}|$ .*

If  $n$  is an integer satisfying the conditions of the lemma and  $s$  is an integer such that  $0 < s \leq n$ , it follows that  $0 < s < B_v$ . Recall that  $(A_v, B_v) = 1$ , so that  $r/s \neq A_v/B_v$  no matter what the integral choice of  $r$ . It follows from a theorem of Lagrange (cf. Perron, p. 52) that

$$(10.3) \quad \frac{1}{\alpha} |s\alpha - r| \geq \frac{1}{\alpha} |B_{v-1}\alpha - A_{v-1}| = |M_{v-1}|.$$

It follows from Lemma 10.0 that

$$l(n+1, \alpha) \geq |M_{v-1}|.$$

The function  $l(n+1, \alpha)$  decreases monotonically with  $n$  so that for  $n \geq B_{v-1}$ ,

$$l(n+1, \alpha) \leq l(B_{v-1} + 1, \alpha).$$

By virtue of Lemma 10.0,  $l(B_{v-1} + 1, \alpha)$  does not exceed the value of  $|s - r\beta|$  when  $s = B_{v-1}$  and  $r = A_{v-1}$  so that

$$l(n+1, \alpha) \leq |B_{v-1} - A_{v-1}\beta| = |M_{v-1}|.$$

The proof of the lemma is complete.

Recall that  $L(n, \alpha)$  is the maximum length of the non-overlapping intervals of  $\Gamma$  determined by the points (10.0), and that it is independent of  $c$  in (10.0).

LEMMA 10.2. *For  $\alpha$  irrational and  $v > 0$* 

$$(10.5) \quad L(B_{v-1} + B_v, \alpha) \leq |M_{v-1}|,$$

$$(10.5)' \quad L(B_{v-1} + B_v - 1, \alpha) > |M_{v-1}|,$$

except when  $v = 1$  and  $B_0 = B_1$ .

The left member of (10.5) is the maximum length of the non-overlapping intervals of  $\Gamma$  determined by the points

$$(10.6) \quad P(1), P(2), \dots, P(B_{v-1} + B_v).$$

To prove (10.5) it is sufficient to show that each point of the set (10.6) is followed on  $\Gamma$  by a point of (10.6) at a distance not exceeding  $|M_{v-1}|$ . We distinguish two cases according to the sign of  $M_{v-1}$ .

Case I.  $M_{v-1} > 0$ . It follows from Perron, p. 42, th, that

$$0 < M_{v-1} = \frac{1}{\alpha} (B_{v-1}\alpha - A_{v-1}) < \frac{1}{\alpha} |B_{-1}\alpha - A_{-1}| = \beta.$$

On the axis of reals the point  $B_{v-1} + i$  follows the point  $i$  at a distance  $B_{v-1}$ . But  $B_{v-1} \equiv M_{v-1} \pmod{\beta}$  and  $M_{v-1}$  lies between 0 and  $\beta$  so that  $P(B_{v-1} + i)$  follows  $P(i)$  on  $\Gamma$  at a distance equal to  $M_{v-1}$ . Since  $M_{v-1} > 0$ , it follows from Perron, p. 42, that  $M_v$  lies between 0 and  $-\beta$  so that the point  $P(i)$  follows  $P(B_v + i)$  on  $\Gamma$  at a distance equal to  $|M_v| < M_{v-1}$ . Thus each point of the set (10.6) is followed on  $\Gamma$  by a point of (10.6) at a distance not exceeding  $M_{v-1}$ . The proof of (10.5) is complete in Case I.

*Case II.*  $M_{v-1} < 0$ . Arguments similar to those given in Case I show that each point of the set (10.6) is preceded (and hence followed) by a point of (10.6) at a distance not exceeding  $|M_{v-1}|$ .

The proof of (10.5) is complete.

We turn to the proof of (10.5)'. It follows from Lemma 10.1 that

$$l(B_v, \alpha) = |M_{v-1}| = l(B_{v-1} + 1, \alpha)$$

so that there is no point of the set

$$(10.7) \quad P(1), P(2), \dots, P(B_v - 1)$$

in the interior of an interval  $I$  of length  $2|M_{v-1}|$  with  $P(B_v)$  as midpoint. Both end points of  $I$  cannot belong to the set (10.7). For if this were the case and these end points were  $P(i)$  and  $P(j)$  where  $1 \leq i < j \leq B_v - 1$ , then

$$B_v - i \equiv j - B_v \pmod{\beta}.$$

But this is impossible if  $\alpha$  and hence  $\beta$  is irrational. Thus it is clear that there is an interval  $I^*$  of  $\Gamma$  of length exceeding  $|M_{v-1}|$ , with  $P(B_v)$  as one of its end points, and with no point of the set (10.7) or  $P(B_v)$  in its interior.

Consider the set

$$(10.8) \quad P(B_v), P(B_v + 1), \dots, P(B_{v-1} + B_v - 1).$$

There are  $B_{v-1}$  points in this set and if  $v = 1$ , or if  $v = 2$  and  $B_0 = B_1 = 1$ , the set consists of the single point  $P(B_v)$  which is not in the interior of  $I^*$ . In any other case it follows from Lemma 10.1 that the shortest distance on  $\Gamma$  between points of the set (10.8) is  $|M_{v-2}| > |M_{v-1}|$ . But then a suitably chosen subinterval  $I^{**}$  of  $I^*$  contains no points of the set (10.8) in its interior and has a length exceeding  $|M_{v-1}|$ . There are no points of the sets (10.7) or (10.8) in  $I^{**}$ . This implies (10.5)'.

The proof of the lemma is complete.

LEMMA 10.3. If  $v > 0$  and  $B_{v-1} \leq n < B_v$ ,

$$(10.9) \quad E\{l(n + 1, \alpha), \alpha\} = B_{v-1} + B_v.$$

For if  $B_{v-1} \leq n < B_v$ , it follows from Lemma 10.1 that

$$l(n+1, \alpha) = |M_{v-1}|.$$

According to (10.5)' there exists an interval of  $\Gamma$  of length exceeding  $|M_{v-1}|$  which contains none of the points

$$(10.10) \quad P(1), P(2), \dots, P(B_{v-1} + B_v - 1)$$

and hence

$$(10.11) \quad E\{l(n+1, \alpha), \alpha\} > B_{v-1} + B_v - 1.$$

It follows from (10.5) that every interval of  $\Gamma$  of length  $|M_{v-1}|$  contains a point of the set (10.6) and thus

$$(10.12) \quad E\{l(n+1, \alpha), \alpha\} \leq B_{v-1} + B_v.$$

The equality (10.9) is implied by (10.11) and (10.12).

Recall that  $\gamma = \alpha(1 + \alpha)^{-1}$ . Let  $\gamma = [d_0, d_1, d_2, \dots]$  be the continued fraction representation of  $\gamma$  and let  $C_v/D_v$  be the corresponding  $v$ -th convergent.

**THEOREM 10.1.** *The recurrency function  $R(n, \alpha)$  increases by unity when  $n$  increases from  $n-1$  to  $n$  except when  $n$  is a denominator  $D_v$  of  $\gamma = \alpha(1 + \alpha)^{-1}$ . For these exceptional values of  $n$ ,*

$$(10.13) \quad R(D_v, \alpha) = D_{v+1} + 2D_v - 1 \quad (v \geq 0)$$

*starting with  $D_1$  when  $D_0 = D_1$ .  $R(n, \alpha)$  is thereby uniquely determined for all positive integers  $n$ .*

According to (8.6) and (9.1)

$$(10.14) \quad R(n, \alpha) = \rho(n, \gamma) = E\{l(n+1, \gamma), \gamma\} + n - 1.$$

If  $D_{v-1} \leq n < D_v$ , it follows from (10.14) and (10.9) that

$$(10.15) \quad R(n, \alpha) = D_v + D_{v-1} + n - 1$$

and consequently if  $D_{v-1} < n < D_v$ ,

$$(10.16) \quad R(n, \alpha) = D_v + D_{v-1} + n - 1 = R(n-1, \alpha) + 1.$$

But when  $\alpha$  and hence  $\gamma$  is irrational, each positive integer  $n$  not a denominator of  $\gamma$  lies between two successive denominators of  $\gamma$ . Thus (10.16) holds if  $n$  is not a denominator of  $\gamma$ . Upon setting  $n = D_{v-1}$  in (10.15) we find that

$$R(D_{v-1}, \alpha) = D_v + 2D_{v-1} - 1$$

excepting the case where  $D_{v-1} = D_0 = D_1$ .

We infer the truth of the theorem.

**THEOREM 10.2.** *For irrational  $\alpha$  the recurrency functions  $R(n, \alpha)$  and  $R(n, 1/\alpha)$  are identical; conversely if  $R(n, \alpha)$  and  $R(n, \alpha')$  are equal for all values of  $n$ , either  $\alpha' = \alpha$  or  $\alpha' = \alpha^{-1}$ .*

Let  $\Omega$  be the Sturmian trajectory defined by  $T(c, \alpha)$ . The function  $R(n, \alpha)$  is the recurrency function of  $\Omega$ . The trajectory  $\Omega^*$  obtained from  $T(c, \alpha)$  by replacing  $a$  by  $b$  and  $b$  by  $a$  has the frequency  $\alpha^{-1}$ . But the definition of the recurrency function of a Sturmian trajectory is symmetric with respect to  $a$  and  $b$  and it follows that the recurrency function  $R(n, \alpha^{-1})$  of  $\Omega^*$  is identical with  $R(n, \alpha)$ .

To prove the converse let us assume that  $R(n, \alpha)$  and  $R(n, \alpha')$  are equal for all values of  $n$ . It follows from Theorem 10.1 that the denominators of  $\alpha(1 + \alpha)^{-1}$  and of  $\alpha'(1 + \alpha')^{-1}$  are identical as sets of numbers. Let  $D_v$  and  $D'_v$  be respectively the  $v$ -th denominators of  $\alpha(1 + \alpha)^{-1}$  and of  $\alpha'(1 + \alpha')^{-1}$  with  $v \geq 0$ . We distinguish between four cases:

Case I.  $D_0 < D_1$ ,  $D'_0 < D'_1$ .

Case II.  $D_0 = D_1$ ,  $D'_0 = D'_1$ .

Case III.  $D_0 = D_1$ ,  $D'_0 < D'_1$ .

Case IV.  $D_0 < D_1$ ,  $D'_0 = D'_1$ .

The values assumed by the denominators  $D_v$  form a set of numbers identical with the set of numbers assumed by the denominators  $D'_v$ . In Cases I and II it follows that  $D_i = D'_i$  for all admissible values of  $i$ . But this implies that the continued fraction developments of  $\alpha(1 + \alpha)^{-1}$  and  $\alpha'(1 + \alpha')^{-1}$  are identical. Consequently these members are equal and  $\alpha = \alpha'$ .

In Case III it is clear that  $D_{i+1} = D'_i$  for each non-negative integer  $i$ . It follows that

$$\frac{\alpha}{1 + \alpha} = [0, 1, d_2, d_3, \dots],$$

$$\frac{\alpha'}{1 + \alpha'} = [0, d_2 + 1, d_3, d_4, \dots].$$

It is easily shown that  $\alpha\alpha' = 1$ . The proof in Case IV is similar to the proof in Case III.

**11. The asymptotic behavior of  $R(n, \alpha)$ .** We continue with the case of an irrational frequency  $\alpha$ . The constant  $\gamma = \alpha(1 + \alpha)^{-1}$  is then irrational and the denominators of  $\gamma$  form an infinite sequence

$$(11.1) \quad 1 = D_0 \leq D_1 < D_2 < \dots$$

Given a positive integer  $n$  there exists a unique non-negative integer  $v$  such that  $D_v \leq n < D_{v+1}$  and according to (10.15), for these values of  $n$ 

$$(11.2) \quad R(n, \alpha) = D_{v+1} + D_v + n - 1, \quad (D_v \leq n < D_{v+1}).$$

This implies that

$$(11.3) \quad 2 + \frac{D_v}{D_{v+1} - 1} \leq \frac{R(n, \alpha)}{n} \leq 2 + \frac{D_{v+1} - 1}{D_v}, \quad (D_v \leq n < D_{v+1}),$$

where the equalities on the left and right hold respectively when  $n = D_{v+1} - 1$  and  $n = D_v$ . Let

$$\limsup_{v \rightarrow \infty} \frac{D_{v+1}}{D_v} = \lambda(\alpha) \cong 1,$$

and recall that  $\lambda(\alpha)$  may be infinite. It follows from (11.3) that

$$(11.4) \quad \limsup_{n \rightarrow \infty} \frac{R(n, \alpha)}{n} = 2 + \lambda(\alpha),$$

$$(11.5) \quad \liminf_{n \rightarrow \infty} \frac{R(n, \alpha)}{n} = 2 + \lambda^{-1}(\alpha),$$

understanding that  $\lambda^{-1}(\alpha) = 0$  if  $\lambda(\alpha) = \infty$ . If  $\lambda(\alpha)$  is finite the closed interval

$$2 + \lambda^{-1}(\alpha) \leq x \leq 2 + \lambda(\alpha)$$

will be called the *limit range* of  $R(n, \alpha)/n$  corresponding to  $\alpha$ . If  $\lambda(\alpha)$  is infinite this limit range shall be  $2 \leq x < \infty$ .

**THEOREM 11.1.** *The limit range corresponding to any irrational  $\alpha$  is of length at least 1 and on this range the numbers  $R(n, \alpha)/n$ , ( $n = 1, 2, \dots$ ), are everywhere dense.*

It follows from (10.1) that

$$\frac{D_{v+1}}{D_v} - \frac{D_{v-1}}{D_v} = d_{v+1} \cong 1 \quad (v \geq 0)$$

and hence if  $\lambda(\alpha)$  is finite

$$\limsup_{v \rightarrow \infty} \frac{D_{v+1}}{D_v} - \liminf_{v \rightarrow \infty} \frac{D_{v-1}}{D_v} = \lambda(\alpha) - \frac{1}{\lambda(\alpha)} \cong 1.$$

The length of the limit range in this case is least 1. If  $\lambda(\alpha) = \infty$ , the length of the limit range is evidently infinite.

To prove that the set  $R(n, \alpha)/n$  is everywhere dense on the limit range, let  $x$  be any point in the (open) interior of the limit range. It follows from (11.3) that there exist arbitrarily large values of  $v$  such that

$$2 + \frac{D_v}{D_{v+1} - 1} < x < 2 + \frac{D_{v+1} - 1}{D_v}.$$

According to (11.2), if  $n$  is an integer such that  $D_v \leq n < n + 1 < D_{v+1}$ , then

$$\frac{R(n+1, \alpha)}{n+1} < \frac{R(n, \alpha)}{n}$$

and thus if  $n$  is a properly chosen integer

$$\frac{R(n+1, \alpha)}{n+1} \leq x \leq \frac{R(n, \alpha)}{n}, \quad (D_v \leq n < n + 1 < D_{v+1}).$$

Since  $R(n+1, \alpha)$  exceeds  $R(n, \alpha)$  by 1, the length of this interval is

$$\frac{R(n, \alpha)}{n} - \frac{R(n+1, \alpha)}{n+1} = \frac{R(n+1, \alpha) - (n+1)}{n(n+1)} \leq \frac{x-1}{n}.$$

But  $n$  becomes infinite with  $v$  so that the length of this interval approaches zero. This implies that the set  $R(n, \alpha)/n$  is everywhere dense on the limit range, and the proof of the theorem is complete.

The Sturmian trajectories thus yield no example of a non-periodic Sturmian trajectory with recurrency function  $R(n)$  such that  $R(n)/n$  has a finite limit as  $n$  becomes infinite. Whether or not there exist more general non-periodic recurrent trajectories such that this limit exists is at the present unknown.

The numbers  $\alpha$  and  $\alpha'$  will be said to be *equivalent* if there exist integers  $a, b, c, d$  with  $ad - bc = \pm 1$  such that

$$\alpha' = \frac{a\alpha + b}{c\alpha + d}.$$

THEOREM 11.2. *The limit ranges corresponding to equivalent irrational values of  $\alpha$  are identical.*

Let  $\alpha$  and  $\alpha'$  be equivalent irrational numbers. Then  $\alpha(1+\alpha)^{-1}$  and  $\alpha'(1+\alpha')^{-1}$  are irrational and can be represented by continued fractions

$$\begin{aligned} \alpha(1+\alpha)^{-1} &= [d_0, d_1, d_2, \dots], \\ \alpha'(1+\alpha')^{-1} &= [d'_0, d'_1, d'_2, \dots]. \end{aligned}$$

It is readily shown that the equivalence of  $\alpha$  and  $\alpha'$  implies the equivalence of  $\alpha(1+\alpha)^{-1}$  and  $\alpha'(1+\alpha')^{-1}$  and consequently (Perron, p. 65) there exist integers  $k$  and  $j$  such that

$$d_{k+i} = d'_{j+i}, \quad i \geq 1.$$

Let  $D_v$  be the denominator of the  $v$ -th convergent of  $\alpha(1+\alpha)^{-1}$  and let  $D'_v$  be the denominator of the  $v$ -th convergent of  $\alpha'(1+\alpha')^{-1}$ . Then (cf. Perron, p. 32)

$$\begin{aligned} \frac{D_{k+i}}{D_{k+i-1}} &= [d_{k+i}, d_{k+i-1}, \dots, d_{k+1}, d_k, \dots, d_1], \\ \frac{D_{j+i}}{D_{j+i-1}} &= [d'_{j+i}, d'_{j+i-1}, \dots, d'_{j+1}, d'_j, \dots, d'_1] \\ &= [d_{k+i}, d_{k+i-1}, \dots, d_{k+1}, d'_j, \dots, d'_1]. \end{aligned}$$

It follows that

$$\lim_{i \rightarrow \infty} \left( \frac{D_{k+i}}{D_{k+i-1}} - \frac{D'_{j+i}}{D'_{j+i-1}} \right) = 0$$

and hence

$$\lambda(\alpha) = \lambda(\alpha').$$

The theorem follows directly.

**THEOREM 11.3.** *The limit range corresponding to  $(\sqrt{5} + 1)/2$  is the interval*

$$(11.6) \quad \frac{3 + \sqrt{5}}{2} \leq x \leq \frac{5 + \sqrt{5}}{2}.$$

*The limit range corresponding to any irrational  $\alpha$  which is not equivalent to  $(\sqrt{5} + 1)/2$  contains the interval (11.6) in its interior.*

If  $\alpha = (\sqrt{5} + 1)/2$ ,

$$\gamma = \frac{\alpha}{1 + \alpha} = \frac{\sqrt{5} - 1}{2} = [0, 1, 1, 1, \dots] = [d_0, d_1, d_2, \dots].$$

But then

$$\frac{D_{v+1}}{D_v} = [d_{v+1}, d_v, \dots, d_2, d_1] = [1, 1, 1, \dots, 1, 1]$$

and hence

$$\lambda(\alpha) = \lim_{v \rightarrow \infty} \frac{D_{v+1}}{D_v} = [1, 1, 1, \dots] = \frac{\sqrt{5} + 1}{2}.$$

Thus the limit range corresponding to  $\alpha = (\sqrt{5} + 1)/2$  is

$$\frac{3 + \sqrt{5}}{2} = 2 + \lambda^{-1}(\alpha) \leq x \leq 2 + \lambda(\alpha) = \frac{5 + \sqrt{5}}{2}.$$

It follows from Theorem 11.2 that the limit range corresponding to any  $\alpha$  which is equivalent to  $(\sqrt{5} + 1)/2$  is also the interval (11.6).

Suppose  $\alpha$  is not equivalent to  $(\sqrt{5} + 1)/2$ . Let  $[d_0, d_1, \dots]$  represent the new value of  $\gamma$  and let  $C_v/D_v$  be the  $v$ -th convergent of  $\gamma$ . It follows from Perron, p. 65, that there exists no integer  $k$  such that

$$1 = d_k = d_{k+1} = \dots$$

Consequently there exists an infinite sequence  $v_1 < v_2 < \dots$  such that  $d_{v_{i+1}} \geq 2$ , ( $i = 1, 2, \dots$ ). But then

$$\frac{D_{v_{i+1}}}{D_{v_i}} = [d_{v_{i+1}}, d_{v_i}, \dots, d_2, d_1] \geq 2,$$

and hence

$$\lambda(\alpha) = \limsup_{v \rightarrow \infty} \frac{D_{v+1}}{D_v} \geq 2.$$

It follows that the limit range of  $\alpha$  contains the interval

$$\frac{5}{2} \leq x \leq 4$$

which includes (11.6) in its interior.

The proof of the theorem is complete.

**THEOREM 11.4.** *If  $\alpha = (\sqrt{5} + 1)/2$ ,*

$$\frac{3 + \sqrt{5}}{2} < \frac{R(n, \alpha)}{n} < \frac{5 + \sqrt{5}}{2}.$$

For the given value of  $\alpha$ 

$$\frac{\alpha}{1 + \alpha} = \frac{1}{\alpha} = \alpha - 1 = \frac{\sqrt{5} - 1}{2} = [0, 1, 1, 1, \dots].$$

The relations (10.1) corresponding to the convergents  $C_v/D_v$  of  $\alpha(1 + \alpha)^{-1}$  become

$$(11.7) \quad \begin{cases} C_{-1} = 1, \quad C_0 = 0, \quad C_{v+1} = C_v + C_{v-1}, & (v \geq 0), \\ D_{-1} = 0, \quad D_0 = 1, \quad D_{v+1} = D_v + D_{v-1}, & (v \geq 0). \end{cases}$$

It is an easy consequence of these relations that

$$(11.8) \quad C_v = D_{v-1}, \quad (v \geq 0).$$

Since  $D_0 = D_1 = 1$  each positive integer  $n$  lies on an interval of the form

$$D_v \leq n < D_{v+1}, \quad (v > 0).$$

It follows from (11.3), (11.7) and (11.8) that

$$(11.9) \quad \frac{R(n, \alpha)}{n} \leq 2 + \frac{D_{v+1} - 1}{D_v} = 3 + \frac{C_v - 1}{D_v} = 2 + \alpha + \frac{C_v}{D_v} - \frac{1}{\alpha} - \frac{1}{D_v}.$$

By virtue of Perron, p. 43, and the relation  $\alpha(1 + \alpha)^{-1} = \alpha^{-1}$ ,

$$\frac{1}{D_v} > \frac{1}{D_v D_{v+1}} \geq \left| \frac{C_v}{D_v} - \frac{\alpha}{1 + \alpha} \right| = \left| \frac{C_v}{D_v} - \frac{1}{\alpha} \right|, \quad (v > 0).$$

It follows that

$$\frac{C_v}{D_v} - \frac{1}{\alpha} - \frac{1}{D_v} < 0, \quad (v > 0),$$

and upon using (11.9) that

$$\frac{R(n, \alpha)}{n} < 2 + \alpha = \frac{5 + \sqrt{5}}{2}.$$

Similarly it follows from (11.3) and (11.8) that

$$\frac{R(n, \alpha)}{n} \geq 2 + \frac{D_v}{D_{v+1} - 1} = 1 + \alpha + \frac{C_{v+1}}{D_{v+1}} - \frac{1}{\alpha} + \frac{C_{v+1}}{(D_{v+1} - 1) D_{v+1}}.$$

But

$$\left| \frac{C_{v+1}}{D_{v+1}} - \frac{1}{\alpha} \right| \leq \frac{1}{D_{v+1} D_{v+2}} < \frac{C_{v+1}}{(D_{v+1} - 1) D_{v+1}}, \quad (v > 0),$$

and hence

$$\frac{R(n, \alpha)}{n} > 1 + \alpha = \frac{3 + \sqrt{5}}{2}.$$

The proof of the theorem is complete.

It is clear that  $R(n, \alpha)$  becomes infinite with  $n$ . For an irrational value

of  $\alpha$  it follows from SD, p. 330, that  $R(n, \alpha) \geq 2n$  without exception. The following theorem is concerned with a more precise description of the manner in which  $R(n, \alpha)$  becomes infinite with  $n$ . It is natural in analysis of this character to be concerned with  $R(n, \alpha)$  for "almost all values" of  $\alpha$  rather than with the function  $R(n, \alpha)$  for individual values of  $\alpha$ .

Let  $\phi(x)$  be a function which is positive and non-decreasing for  $x \geq 0$  and such that  $\lim_{x \rightarrow \infty} \phi(x) = + \infty$ .

**THEOREM 11.5.** *For almost all  $\alpha$* 

$$\limsup_{n \rightarrow \infty} \frac{R(n, \alpha)}{n\phi(\log n)}$$

*is finite or infinite according as the series*

$$\sum_{n=0}^{\infty} \frac{1}{\phi(n)}$$

*is convergent or divergent.*

Since the rational values of  $\alpha$  form a set of measure zero, it is sufficient to prove the theorem for almost all irrational values of  $\alpha$ .

Let

$$S(\alpha) = \limsup_{n \rightarrow \infty} \frac{R(n, \alpha)}{n\phi(\log n)}.$$

If  $\alpha$  is irrational, it follows from (11.3) that

$$S(\alpha) = \limsup_{\nu \rightarrow \infty} \frac{R(D_\nu, \alpha)}{D_\nu \phi(\log D_\nu)} = \limsup_{\nu \rightarrow \infty} \frac{D_{\nu+1}}{D_\nu \phi(\log D_\nu)},$$

where  $D_\nu$  is the  $\nu$ -th denominator of  $\alpha(1 + \alpha)^{-1} = \gamma$ . With the aid of (10.1) we infer that

$$(11.10) \quad S(\alpha) = \limsup_{\nu \rightarrow \infty} \frac{d_{\nu+1}}{\phi(\log D_\nu)}$$

where the integers  $d_\nu$  are those appearing in the continued fraction  $[d_0, d_1, \dots]$  representing  $\gamma$ .

But it is known (cf. Lévy, p. 289) that for almost all values of  $\gamma$  and hence for almost all irrational values of  $\alpha$ 

$$(11.11) \quad \lim_{\nu \rightarrow \infty} \sqrt[\nu]{D_\nu} = K,$$

where  $K$  is an absolute constant such that  $3 < K < 4$ . On applying (11.11) to (11.10) we infer that for almost all irrational values of

$$(11.12) \quad \limsup_{\nu \rightarrow \infty} \frac{d_{\nu+1}}{\phi(\nu \log 4)} \leq S(\alpha) \leq \limsup_{\nu \rightarrow \infty} \frac{d_{\nu+1}}{\phi(\nu \log 3)}.$$

According to a theorem of Borel and Bernstein (cf. Koksma, p. 46,

Theorem 14), if  $\psi(x), x \geq 1$ , is a function which is positive and non-decreasing, the relation

$$b_v = O(\psi(v))$$

is true for almost all  $\gamma$  or false for almost all  $\gamma$  according as the series

$$\sum_{v=1}^{\infty} \frac{1}{\psi(v)}$$

is convergent or divergent. If the series

$$(11.13) \quad \sum_{v=0}^{\infty} \frac{1}{\phi(v)}$$

is convergent, it follows that the series

$$\sum_{v=0}^{\infty} \frac{1}{\phi(v \log 3)}$$

is convergent. On setting  $\psi(x+1) = \phi(x \log 3)$ ,  $x \geq 0$ , we infer from the Borel-Bernstein theorem that for almost all  $\gamma$ 

$$d_{v+1} = O(\phi(v \log 3)).$$

It follows from (11.12) that  $S(\alpha)$  is finite for almost all  $\alpha$ .

If the series (11.13) is divergent, it is easily shown that due to the hypotheses on  $\phi(x)$  the series

$$\sum_{v=0}^{\infty} \frac{1}{\phi(v \log 4)}$$

is divergent. On setting  $\psi(x+1) = \phi(x \log 4)$ ,  $x \geq 0$ , we infer from the Borel-Bernstein theorem that for almost all  $\gamma$  the relation

$$d_{v+1} = O(\phi(v \log 4))$$

does not hold. It follows from (11.12) that for almost all  $\alpha$ ,  $S(\alpha)$  is not finite.

The proof of the theorem is complete.

If we set  $\phi(x) = x$ ,  $x \geq 1$ , and  $\phi(x) = 1$ ,  $0 \leq x \leq 1$ , the following corollary is an immediate consequence of Theorem 11.5.

COROLLARY 11.1. *For almost all  $\alpha$* 

$$\limsup \frac{R(n, \alpha)}{n \log n} = + \infty.$$

This implies in particular that for almost all  $\alpha$ 

$$\limsup_{n \rightarrow \infty} \frac{R(n, \alpha)}{n} = + \infty.$$

If  $a > 1$  and we set  $\phi(x) = x^a$ ,  $x \geq 1$ ,  $\phi(x) = 1$ ,  $0 \leq x \leq 1$ , in Theorem 11.5 we obtain the following corollary.

COROLLARY 11.2. If  $a > 1$ ,

$$\limsup_{n \rightarrow \infty} \frac{R(n, \alpha)}{n(\log n)^a} = 0,$$

except for a set of values of  $\alpha$  of measure zero.

We have excluded the case in which  $\alpha$  is rational because for  $\alpha = q/p$  with  $(q, p) = 1$  the periodic Sturmian trajectory with frequency  $\alpha$  has the period  $\omega = p + q$  and

$$(11.14) \quad R(n, \alpha) = \omega + n - 1, \quad n \geq \omega.$$

If  $\alpha$  is an integer, (11.14) holds for  $n > 0$ . If  $\alpha$  is rational but not an integer, (11.14) does not hold for all  $n < \omega$ , as we shall see. However, the values of  $R(n, \alpha)$  for  $n < \omega$  can be determined by methods similar to those applicable to the case when  $\alpha$  is irrational.

If  $\alpha = q/p$ , where  $(q, p) = 1$  and  $\alpha$  is not an integer, and if we set

$$\gamma = \frac{\alpha}{1 + \alpha} = \frac{q}{p + q},$$

 $\gamma$  is not an integer and admits a unique representation in the form of a continued fraction (cf. Perron, p. 30)

$$\gamma = [d_0, d_1, \dots, d_\mu], \quad \mu \geq 1, \quad d_\mu \geq 2.$$

The recursion formulas (10.1) determining the successive convergents  $C_v/D_v$  of  $\gamma$  are valid for  $v \leq \mu$ . We state the following theorem without proof.

THEOREM 11.6. If  $\alpha = q/p$  where  $(q, p) = 1$  and  $p \neq 1$ , Theorem 10.1 holds for  $n < D_{\mu-1}$ . For  $n \geq D_{\mu-1}$ 

$$R(n, \alpha) = p + q - 1.$$

By means of this theorem it is easily shown that Theorem 10.2 is valid for positive rational as well as irrational values of  $\alpha$ .

**12. Sturmian sequences in differential equation theory.** We are concerned here with linear homogeneous second order differential equations with coefficients which are continuous in the independent variable  $x$ . We shall make use of the important canonical form

$$(12.1) \quad y'' + \phi(x)y = 0.$$

We assume that  $\phi(x)$  has the period 1. Corresponding to an arbitrary solution  $u(x)$  of (12.1) with  $u \neq 0$ , let  $T(u)$  and  $T'(u)$  be respectively cell-series

$$\dots aB_{-1}aB_0aB_1a \dots$$

in which  $B_n$  is the number of zeros of  $u$  on the intervals

$$n \leq x < n + 1, \quad n < x \leq n + 1.$$

It follows from the well-known Sturmian separation theorem that  $T(u)$  and  $T'(u)$  are Sturmian in the sense of §2. Moreover the frequency  $\alpha$  of  $T(u)$  or of  $T'(u)$  depends only on  $\phi(x)$  and not upon the choice of the solution  $u$ . We may refer to  $\alpha$  as the frequency of (12.1).

The cell-series  $T(u)$  and  $T'(u)$  include all of the types which we met in the general study. Consider for example the equation

$$y'' + a^2y = 0$$

where  $a$  is a positive constant. The corresponding cell-series  $T(u)$  and  $T'(u)$  have the frequency  $a/\pi = \alpha$  and, as is easily seen, include all of the types  $T(c, \alpha)$  and  $T'(c, \alpha)$ , respectively, for suitable choices of  $a$  and of  $u$ . When  $a = 0$  we have the solution  $x$ . The series  $T(x)$  is skew Sturmian of the form  $S'(0, 0)$ . To obtain skew Sturmian series  $T(u)$  more general in form it is necessary to go somewhat deeper.

We recall a few facts in the classical theory of differential equations of the type (12.1). Let  $y(x)$  and  $w(x)$  be solutions of (12.1). Keeping  $x$  real we admit solutions of (12.1) of the form  $Ay(x) + Bw(x)$ , where  $A$  and  $B$  are complex constants. Let  $p$  be an arbitrary positive integer. As is well known, there exists at least one solution  $u(x)$  of (12.1) such that

$$(12.2) \quad u(x + p) \equiv \rho u(x), \quad (\rho \neq 0),$$

where  $\rho$  is a real or complex constant. We term  $\rho$  a *characteristic root of index  $p$* . The roots  $\rho$  satisfy a quadratic equation, the product of whose roots is 1. There are two principal cases according as the roots  $\rho$  are real and positive, or not real and complex. There is also the degenerate case in which the roots are equal. The equation (12.1) possesses a canonical pair of independent solutions whose properties depend upon the classification of the roots  $\rho$ . It would not be difficult to show the precise connection between these canonical forms and the types of trajectories  $T(u)$  and  $T'(u)$  defined by the solutions of (12.1). We shall not go into details beyond proving the following theorem.

**THEOREM 12.1.** *In case the differential equation (12.1) possesses two real positive unequal characteristic roots of index  $p$ , then for a suitable choice of the origin and of the solution  $u(x)$ , the series  $T(u)$  and  $T'(u)$  are skew Sturmian trajectories with a frequency of the form  $q/p$ .*

Let  $c$  be one of the roots of index  $p$ . The reciprocal of  $c$  is another such root. We set  $a = p^{-1} \log c$ . It is easy to prove that there are two independent solutions of (12.1) of the form

$$(12.3) \quad \begin{cases} y(x) = e^{ax}A(x), \\ w(x) = e^{-ax}B(x), \end{cases}$$

where  $A(x)$  and  $B(x)$  have the period  $p$ . Moreover

$$y(x+p) \equiv cy(x),$$

$$w(x+p) \equiv \frac{1}{c}w(x),$$

and the only solutions  $u(x)$  of (12.1) which satisfy a relation of the form (12.2) are the constant multiples of  $y(x)$  and  $w(x)$ .

Suppose that  $A(x)$  vanishes  $q$  times on the interval  $0 \leq x < p$ . The function  $B(x)$  likewise vanishes  $q$  times on  $0 \leq x < p$  since the zeros of  $y(x)$  and  $w(x)$  mutually separate each other. The series  $T(y)$  has the frequency  $q/p$  as do the series  $T'(y)$ ,  $T(w)$ , etc.

Let  $\omega$  be a point which is not a zero of  $y(x)$  nor of  $w(x)$ , and let  $u(x)$  be a solution which vanishes at  $\omega$  without being identically zero. Then  $u(\omega+p) \neq 0$ . Otherwise for some constant  $\rho > 0$ 

$$u(x+p) \equiv \rho u(x).$$

As we have seen,  $u(x)$  would then be a constant multiple of  $y(x)$  or of  $w(x)$ , contrary to the hypothesis that  $\omega$  is not a zero of  $y(x)$  or of  $w(x)$ . The  $q$ -th zero  $\omega'$  of  $u(x)$  following  $\omega$  is such that  $\omega' - \omega \neq p$ . If  $\omega' - \omega < p$ , then after a suitable change of coordinates of the form  $x' = x + x_0$ , the interval  $0 < x' < p$  will include both  $\omega$  and  $\omega'$  and  $T(u)$  will possess a  $p$ -chain of  $b$ -length  $q+1$ . If  $\omega' - \omega > p$  and  $x$  is suitably chosen, the interval  $0 \leq x' \leq p$  will include just  $q-1$  zeros of  $u(x)$ , and  $T(u)$  will possess a  $p$ -chain of  $b$ -length  $q-1$ . In either case the series  $T(u)$  as well as the series  $T'(u)$  is skew Sturmian, and the proof of the theorem is complete.

THE INSTITUTE FOR ADVANCED STUDY.

---

BIBLIOGRAPHY.

---

Birkhoff, G. D., *Dynamical Systems*, American Mathematical Society Colloquium Publications (1927).

Koksma, J. F., "Diophantische Approximationen," *Ergebnisse der Mathematik und ihre Grenzgebiete*, IV, 4 (1936).

Lévy, Paul, "Sur le développement en fraction continue d'un nombre choisi au hasard," *Compositio Mathematica*, vol. 3 (1936), pp. 286-303.

Morse, Marston and G. A. Hedlund, "Symbolic Dynamics," *American Journal of Mathematics*, vol. 60 (1938), pp. 815-866.

Perron, Oskar, *Die Lehre von den Kettenbrüchen*, Teubner (1929).