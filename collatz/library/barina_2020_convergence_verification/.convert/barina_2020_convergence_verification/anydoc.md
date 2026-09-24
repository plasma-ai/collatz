The Journal of Supercomputing manuscript No. (will be inserted by the editor)

# Convergence verication of the Collatz problem

## David Barina

Received: date / Accepted: date

Abstract This article presents a new algorithmic approach for computational convergence verication of the Collatz problem. The main contribution of the *N* paper is the replacement of huge precomputed tables containing *O*(2) entries with small look-up tables comprising just *O*(*N*) elements. Our single-threaded 9 CPU implementation can verify 4*:* 2 10 128-bit numbers per second on Intel Xeon Gold 5218 CPU computer and our parallel OpenCL implementation 11 reaches the speed of 2*:* 2 10 128-bit numbers per second on NVIDIA GeForce RTX 2080. Besides the convergence verication, our program also checks for path records during the convergence test.

Keywords Collatz conjecture Software optimization Parallel computing Number theory

## 1 Introduction

One of the most famous problems in mathematics that remains unsolved is the Collatz conjecture, which asserts that, for arbitrary positive integer *n*, a sequence dened by repeatedly applying the function *C*(*n*) = 3*n*+1 if *n* is odd, or *C*(*n*) = *n=*2 if *n* is even will always converge to the cycle passing through the number 1. The terms of such sequence typically rise and fall repeatedly, oscillate wildly, and grow at a dizzying pace. The conjecture has never been proven. There is however experimental evidence and heuristic arguments that support it. As of 2020, the conjecture has been checked by computer for all 20 starting values up to 10 [1]. There is also an extensive literature, [2, 3], on this question.

Centre of Excellence IT4Innovations Faculty of Information Technology Brno University of Technology Bozetechova 1/2, Brno, Czech Republic E-mail: ibarina@t.vutbr.cz

David Barina

The most striking thing about the Collatz conjecture is that it would shed a light on the relation between the prime factorizations of *n* and *n* + 1. The Collatz function consists of two multiplicative operations and adding 1 that has a huge eect on the factorization. Note that this problem has led directly to theoretical work showing that very similar questions are formally undecidable [4]. Another interesting relation is that the Collatz problem can be encoded as a simple Emil Post’s tag system [5]. The competitive (past and other ongoing) projects verifying the conver- gence of the Collatz problem use huge pre-computed sieves and lookup tables to calculate multiple iterates in a single step. For *k* steps, the tables have a size of 2 *k* entries, the entry comprises usually two 64, 96, or 128-bit numbers. Our approach is fundamentally dierent. We have realized that the additive step in the Collatz function can be technically avoided. Rather than tracking the tra- jectory directly on *n*, we track the same trajectory on *n*+ 1. The trick is that, when calculating the function iterates, we switch between *n* and *n*+1 domains in such a way that we always use only multiplicative operations. Considering the binary representation of the *n*, we only use the ctz (count trailing zeros) operation, right shift, and a small lookup table with precomputed powers of three (tens of bytes in total). The rest of the paper is organized as follows. Section 2 reviews related work, especially competitive projects and the results achieved so far. Section 3 presents a new algorithm for computing iterates of the Collatz function. Section 4 describes optimization techniques used in conjunction with this al- gorithm. Section 5 presents performance evaluation and results achieved using the algorithm. Finally, Section 6 concludes the paper.

## 2 Related Work

Several past or ongoing projects are trying to verify or disprove the Collatz conjecture. These projects can be divided into two groups according to the algorithm they use: (1) The rst group checks for the convergence of the prob- lem for all numbers up to some upper bound. The bottom line is that they calculate the Collatz function iterates, starting from the initial number *n*, and stopping once an iterate drops below *n*. This is also known as computing the stopping time [6], or glide. (2) The second group also checks all numbers up to some upper bound but searches for the highest number of iterates (steps) before reaching 1. This is known as computing the total stopping time [6], or delay. Importantly, algorithms used for this second group are at least one order of magnitude slower compared to the rst group. Our work targets the rst group. The question is how fast (in terms of numbers per second) are state-of- the-art methods in both these groups. The current upper bound under which the problem is veried is 2 66*:* 4 [1]. The ongoing project of Eric Roosendaal¹ asserts that their problem can check about 2 27*:* 3 numbers per second. By examining his program on our AMD 1[http://www.ericr.nl/wondrous/](http://www.ericr.nl/wondrous/)

Ryzen Threadripper 2990WX we have however found out the speed of 2 *:*

numbers per second. The algorithm belongs to the second group. All numbers up to 2 10 have been checked for convergence. We are also aware of the ongoing BOINC project. 2 But we are unable to nd how fast their program is, and which algorithm uses. Based on our personal correspondence with Eric Roosendaal, we found that this ongoing BOINC project is meant to disprove the Collatz conjecture by trying to nd a counter-example. The project started o at 2 71. It looks like they have reached roughly 2 72*:* 3. No information can be found regarding whether all numbers up to that limit have indeed be checked. In 2017, the yoyo@home project [1] checked for convergence all numbers up to 10 20 2 66*:* 4. The work of Honda et al. [7] claims that they can check 2 40*:* 25

numbers per second for the convergence (the rst group), or 2 29*:* 9 numbers per second for the delay, both on GPU. Their programs are however only able to verify 64-bit numbers (which have been known to converge due to the yoyo@home project). The paper by Tomas Oliveira e Silva [8] from 2010 claims that the author veried in 2009 the conjecture up to 2 62*:* 3 5*:* 76 10 18. According to information published on his website, the speed of his program was about 2*:* 25 10 9 numbers per second on computers of that time. Earlier, in 2008, Tomas Oliveira e Silva³ tested all numbers below 19 2 58. Much earlier, in 1992, Leavens and Vermeulen [9] veried the convergence for all numbers below 5*:* 6 10 13 2 45*:* 67. And as the rst tracked record, in 1973, Dunn [10] veried the convergence below ca. 2 24*:* 78. According to [8], there exist other unpublished records before the year 1992.

## 3 New Approach

Recall that the Collatz conjecture asserts that a sequence dened by repeatedly applying the function ( 3*n* + 1 if *n* is odd, or *C*(*n*) = (1) *n=*2 if *n* is even

will always converge to the cycle passing through the number 1 for arbitrary positive integer *n*. Note that the outcome of the odd branch in (1) is always even, and thus the next iteration must go through the even branch. Thus, the modied formulation ( (3*n* + 1)*=*2 if *n* 1 (mod 2), or *T* (*n*) = (2) *n=*2 if *n* 0 (mod 2)

is often [2] used. Multiplying by 3 and factoring out a power of 2 have only a small eect on the prime factorization of *n*. The question here is how does the prime factorization of *n* aect the prime factorization of *n* + 1. 2[https://boinc.thesonntags.com/collatz/](https://boinc.thesonntags.com/collatz/) 3[http://sweet.ua.pt/tos/3x+1.html](http://sweet.ua.pt/tos/3x+1.html)

David Barina

We have realized that the additive step in the *T* (*n*) can be technically avoided when computing the function iterates. Rather than dening the *T* (*n*) as in (2), and tracking the trajectory directly on *n*, we can track the same trajectory on *n* + 1 with the auxiliary function ( (*n* + 1)*=*2 if *n* 1 (mod 2), *T₁*(*n*) = (3) 3*n=*2 if *n* 0 (mod 2).

Thus the multiplying by 3 just moved to the even branch. The trick is that, when calculating the function iterates, we switch between *n* and *n*+ 1 in such a way that we always use only the even branch of either *T* or *T₁*. Therefore, the above functions can be expressed as ( *T₁*(*n* + 1) 1 if *n* 1 (mod 2), *T* (*n*) = (4) *n=*2 if *n* 0 (mod 2),

and ( *T* (*n* 1) + 1 if *n* 1 (mod 2), *T₁*(*n*) = (5) 3*n=*2 if *n* 0 (mod 2).

There is seemingly still an additive operation in each step. However, con- sidering the binary representation of the *n*, these additive operations can be almost avoided by merging several even steps into a single one. In other words, we use operation which counts the number of trailing zero bits following the least signicant non-zero bit (ctz operation) and then perform multiple di- visions by two (right shifts) at once. This also include performing multiple multiplications by three at once. However, the powers of three can be precom- puted in a small look-up table and also these multiplications can be performed using a single one. The size of the small look-up table can be arbitrarily small and correspond to the number of steps performed at once, thus the space complexity is *O*(*N*), where the *N* is the number of steps performed in a single step.

Algorithm 1 Convergence test Require: *n*0is positive integer 1: *n n*0 2: repeat 3: *n n* + 1 4: ctz(*n*) 5: *n n* 3 *=*2 6: *n n* 1 7: ctz(*n*) 8: *n n=*2 9: until *n < n*0

Algorithm 2 Convergence test Require: *n* is positive integer 1: repeat 2: *n n* + 1 3: ctz(*n*) 4: *n n* 3 *=*2 5: *n n* 1 6: ctz(*n*) 7: *n n=*2 8: until *n* = 1

Now we can formulate two convergence verication algorithms, in Algo- rithm 1 and 2, according to the division in Section 2. The rst algorithm checks for the convergence, maximum value reached during the progression, and glide. The second one is above that able to check for the delay. De- lay is computed as the sum of all alphas and betas before reaching num- ber 1. Given that Max(*n*) is maximum value reached during the progression *n;T*(*n*)*;T²*(*n*)*;:::;* 1, a positive integer *m* is called a path record if for all *n < m* the inequality Max(*m*) *>* Max(*n*) holds. We check for the convergence of the problem for all numbers starting from 1 up to some upper bound. Under this assumption, both above algorithms can check for path records (note that for Algorithm 1 the path record always occurs before *n < n₀*).

## 4 Sieve

The general form [11] of *T* *k*

(*n*) is
*T* *k* (2 *k* *nH*+ *nL*) = 3 odd(*nL*) *nH*+ *T* *k* (*nL*)*;* (6)

where odd(*nL*) is the number of odd steps of *T* (*n*) that were taken in the computation of *T* *k* (*nL*). Competitive programs use this equation to perform *k* steps at once (the tables have the size of 2 *k* entries, indices correspond to *nL*). The dierence between this and competitive algorithms lies in the fact that the competitive algorithms compute a xed number of iterates in a single step (using the equation above). On the contrary, the number of steps in our algorithm depends on the specic number tested. One can verify that for odd *n*, the average number of iterates computed in a single step for both Algorithm 1 and 2 is 4. Thus, using *k >* 4 in (6) leads to a higher number of iterations calculated in one step of the algorithm. However, even more important acceleration technique of the convergence test is the usage of a sieve (the sieve has the size of 2 *k* entries). Using the sieve we test only those numbers that do not either converge or join⁴ the path of a lower number in *k* steps. The acceleration obtained from this method is signicant. The disadvantage is a huge memory footprint of such sieves. For example, the sieve having the size of 2 34 occupies 2 34 bits which is exactly 2

4enhancement proposed by Eric Roosendaal

David Barina

gigabytes. We have however found that these convergence sieves (considering values stored in bits) are formed by constantly repeated bit patterns. Speci- cally, the 2 sieve may have a memory footprint of 256 megabytes. The reason is that this sieve is formed by only fty constantly repeated 64-bit patterns, so we can store only indices into a small look-up table. Here we consider 8-bit 24 indices. Similarly, the 2 sieve has a size of 256 kilobytes. The compression ratio can reach the value around 1:10 (64 bits represented by 6-bit index). We experimented with many sieve sizes and came to the conclusion that 34 the sieve size 2 is optimal for our CPU implementation, whereas the sieve 24 size 2 is optimal for GPUs. We are aware that other authors have used even larger sieves (and therefore have reached higher performance), e.g., the sieve 37 of the size 2 in [7]. However, such a sieve is absolutely impractical since it occupies 16 gigabytes of memory. To speed up the convergence verication even further, our CPU program 40 34 34 veries 2 numbers of the same congruence class modulo 2 concurrently. This particularly means that the program veries the work units having the 40 size of 2 numbers and solves the lowest 34 bits at once. Then the code 40 paths diverge, resulting in the verication of individual numbers up to 2. We are aware that Eric Roosendaal used a similar "interlaced" technique in 34 his convergence algorithm. Note that the size of congruence class 2 exactly matches the sieve size.

## 5 Performance Evaluation

Our CPU implementation (written in C), as well as GPU implementation 40 (OpenCL), can verify work units of 2 128-bit numbers. If the 128-bit arith- metic is not sucient, the program switches to multi-precision arithmetic for the necessary amount of time. Both of these programs implement Algorithm

1. Partial (per work unit) path records are stored during the verication. Ad- ditionally, the program sums all the s for all *n* inside a particular work unit as proof of work so that the results can be independently veried. This data was not collected in [7], whereas our program is focused on practical use. A comparison of our program with competing programs is given in Table 1. Note that all other programs can process only 64-bit numbers while our program natively operates on 128-bit arithmetic. Note also that the comparison is made on dierent hardware. Finally note that all other programs require tables of
*N* the size *O*(2), whereas our program only requires a small table of the size *O*(*N*). To allow other developers and scientists to benet from this work and build on it, the programs used in this article have been released as open-source 5 software. The program presented in this paper runs as a part of a distributed com- puting project to check the convergence of the Collatz problem. From Septem- ber 2019 to May 2020, the project managed to verify this conjecture for all

5[https://github.com/xbarin02/collatz/](https://github.com/xbarin02/collatz/)

hardware

|authors||sieve|numbers|speed||
|---|---|---|---|---|---|
|Honda et al.||2|64-bit|1:31 10|NVIDIA GeForce GTX TITAN X|
|Honda et al.||2|64-bit|5:25 10|Intel Core i7-4790|
|Roosendaal||2|64-bit|4:63 10|contemporary CPUs|
|Oliveira et al.||2|64-bit|2:25 10|CPUs of the 2004{2009 era|
|this paper||2|128-bit|4:21 10|Intel Xeon Gold 5218|
|this paper Table 1|Comparison with competitive programs. The speed is given in numbers per second.|2|128-bit|2:20 10|NVIDIA GeForce RTX 2080|

9 32 8 46 9 34 9 24 11

numbers below 2 68. Dene *t*(*n*) the highest number occurring in the sequence starting at *n*. The *n* is called the path record if for all *m < n* the inequality *t*(*m*) *< t*(*n*) holds. Lagarias and Weiss [12] predicted using the large deviation theory for random walks that

<u>logt(n)</u> lim sup = 2. (7) *n!1*log*n*

In other words, the highest number occurring in the sequence for a path record *n* grows like *n²*. The results recorded up to 2 68 conrm this predic- tion. The largest know path record below 2 68 occurs for the starting value *n* = 274133054632352106267 (previously unpublished).

## 6 Conclusion

This article presents a new method for computing iterates of the Collatz func- tion. The advantage over existing approaches is that it only requires a table of the size *O*(*N*) to compute *N* steps at once, whereas other approaches require tables of the size *O*(2 *N* ) to do the same. In addition, the article presents a new memory-saving method for representing a sieve that further accelerates the convergence test. Our programs can process 128-bit numbers, whereas com- petitive programs can only process 64-bit numbers. The programs used in this work have been released as open-source software.

Acknowledgement

Computational resources were supplied by the project "e-Infrastruktura CZ" (e-INFRA LM2018140) provided within the program Projects of Large Re- search, Development and Innovations Infrastructures. This work was sup- ported by The Ministry of Education, Youth and Sports from the Large In- frastructures for Research, Experimental Development and Innovations project "IT4Innovations National Supercomputing Center { LM2015070".

David Barina

References

1. Hercher C (2018) Uber die Lange nicht-trivialer Collatz-Zyklen. Die Wurzel 6 and 7
2. Lagarias JC (2003) The 3*x*+1 problem: An annotated bibliography (1963{
1999) (sorted by author). arXiv:math/0309224
3. Lagarias JC (2006) The 3*x* + 1 problem: An annotated bibliography, II (2000-2009). arXiv:math/0608208
4. Conway JH (1972) Unpredictable iterations. In: Proceedings of the 1972 Number Theory Conference, pp 49{52
5. Mol LD (2008) Tag systems and Collatz-like functions. Theoretical Com- puter Science 390(1):92{101, DOI 10.1016/j.tcs.2007.10.020
6. Lagarias JC (1985) The 3x + 1 problem and its generalizations. The Amer- ican Mathematical Monthly 92(1):3{23, DOI 10.2307/2322189
7. Honda T, Ito Y, Nakano K (2017) GPU-accelerated exhaustive verica- tion of the Collatz conjecture. International Journal of Networking and Computing 7(1):69{85
8. Oliveira e Silva T (2010) Empirical verication of the 3x+1 and related conjectures. In: Lagarias JC (ed) The Ultimate Challenge: The 3x+1 Prob- lem, American Mathematical Society, pp 189{207
9. Leavens GT, Vermeulen M (1992) 3x+1 search programs. Computers & Mathematics with Applications 24(11):79{99, DOI 10.1016/0898-1221(92) 90034-F
10. Dunn R (1973) On Ulam’s problem. Tech. rep., University of Colorado at Boulder
11. Oliveira e Silva T (1999) Maximum excursion and stopping time record- holders for the 3*x* + 1 problem: Computational results. Mathematics of Computation 68(225):371{384, DOI 10.1090/S0025-5718-99-01031-5
12. Lagarias JC, Weiss A (1992) The 3*x* + 1 problem: Two stochastic mod- els. Annals of Applied Probability 2(1):229{261, DOI 10.1214/aoap/ 1177005779
