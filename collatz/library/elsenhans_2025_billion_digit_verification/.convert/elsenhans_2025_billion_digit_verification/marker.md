# NUMERICAL VERIFICATION OF THE COLLATZ CONJECTURE FOR BILLION DIGIT RANDOM NUMBERS

#### ANDREAS-STEPHAN ELSENHANS

ABSTRACT. The Collatz conjecture, also known as the 3n + 1 problem, is one of the most popular open problems in number theory.

In this note, an algorithm for the verification of the Collatz conjecture is presented that works on a standard PC for numbers with up to ten billion decimal places.

### 1. Introduction

The Collatz conjecture asserts that, for any positive integer  $n_0$ , the sequence defined by the recurrence relation

$$n_{k+1} = \begin{cases} \frac{n_k}{2} & \text{if } n_k \text{ is even,} \\ \frac{3n_k+1}{2} & \text{if } n_k \text{ is odd,} \end{cases}$$

will always eventually reach the value 1, regardless of the initial value  $n_0$ . Despite its simple formulation, the conjecture has resisted all attempts of a general proof, though it has been verified in [1] for all integers up to  $2^{68}$ .

To check the conjecture for the numbers  $1, 2, 3, \ldots, N$ , one computes the sequence for all initial values  $n_0$  in the given range until a number smaller than  $n_0$  is reached. As this number has been checked before, the conjecture is verified for all numbers in the initial range.

At this point, a large number of optimisations are possible. First, starting with an even number n will lead to  $\frac{n}{2}$ . As this is smaller than the initial value, only odd numbers have to be checked. Next, an odd number  $n \equiv 1 \pmod{4}$  will lead to  $\frac{3n+1}{4}$  after two iterations. As this is smaller than n, for every n > 1, it remains to check the conjecture for all integers in the residue class (3 mod 4).

The above can be extended. For example, only the residue classes 7, 15, 27, and 31 modulo 32 need to be checked. In other words, only these residue classes do not lead to a smaller number within the first five steps.

Our algorithm will use the same approach. I.e., it will condense a large number of iterations into a single step. Using this, one can verify the Collatz conjecture for random numbers with up to ten billion decimal places.

Finally, some statistics on the number of iterations to reach 1 is given. It indicates that this number is about  $\log(n_0)/\log(2/\sqrt{3})$  and the distribution is similar to a normal distribution.

### 2. Collatz Polynomials

**Definition.** The function

$$T \colon \mathbb{N} \to \mathbb{N}, n \mapsto \begin{cases} \frac{n}{2} & \text{if } n \text{ is even,} \\ \frac{3n+1}{2} & \text{if } n \text{ is odd,} \end{cases}$$

is called the Collatz-T-function.

Key words and phrases. Numerical verification of the Collatz conjecture using fast arithmetic.

**Fact.** For every  $N := 2^k$ , there exist unique linear polynomials  $C_{k,r} \in \mathbb{Q}[X]$  (r = 0, ..., N-1) such that

$$C_{k,r}(n) = T^{(k)}(n)$$

for all  $n \equiv r \pmod{N}$ . Here,  $T^{(k)}$  denotes the k-th iteration of the Collatz-T-function.

**Definition.** The polynomials  $C_{k,r}$  are called *Collatz polynomials*.

Fact. The Collatz polynomials satisfy the relation

$$C_{k+l,r}(X) = C_{k,C_{l,r \mod 2^l}(r) \mod 2^k}(C_{l,r \mod 2^l}(X))$$

for all positive integers k, l and  $r \in \{0, \dots, 2^{k+l} - 1\}$ .

**Application.** For k = 2, the Collatz polynomials are

$$C_{2,0} = \frac{X}{4}, \ C_{2,1} = \frac{3X+1}{4}, \ C_{2,2} = \frac{3X+2}{4}, \ C_{2,3} = \frac{9X+5}{4}.$$

One can read off these polynomials once more that only the residue class (3 mod 4) contains integers larger than 4 that do not lead to a smaller value after two interations. Further, for k = 5, one has

$$C_{5,3} = \frac{9X+5}{32}, \ C_{5,7} = \frac{81X+73}{32}, \ C_{5,11} = \frac{27X+23}{32},$$
 
$$C_{5,15} = \frac{81X+65}{32}, \ C_{5,19} = \frac{27X+31}{32}, \ C_{5,23} = \frac{27X+19}{32},$$
 
$$C_{5,27} = \frac{81X+85}{32}, \ C_{5,31} = \frac{243X+211}{32}.$$

One can read off these polynomials that only the residue classes 7, 15, 27, and 31 modulo 32 do not lead to a smaller value within the first five interations.

One can extend this easily and determine the residue classes modulo  $2^k$  that do not lead to a smaller value within the first k iterations. The number of such classes are listed in the table below:

| Module   | Number of remaining | Module   | Number of remaining |
|----------|---------------------|----------|---------------------|
|          | residue classes     |          | residue classes     |
| 2        | 1                   | $2^{2}$  | 1                   |
| $2^{3}$  | 2                   | $2^{4}$  | 3                   |
| $2^{5}$  | 4                   | $2^{6}$  | 8                   |
| $2^{7}$  | 13                  | $2^{8}$  | 19                  |
| $2^{9}$  | 38                  | $2^{10}$ | 64                  |
| :        | :                   | :        | <u>:</u>            |
| $2^{25}$ | 573162              | $2^{26}$ | 1037374             |
| $2^{27}$ | 1762293             | $2^{28}$ | 3524586             |
| $2^{29}$ | 6385637             | $2^{30}$ | 12771274            |

This sequence is well known (https://oeis.org/A076227). Note that our computation gives the residue classes, not just their number.

## 3. An algorithm for large numbers

Introduction. It is well known that, when working with large numbers, special multiplication algorithms [6] have to be used. These are nowadays available in various computer algebra systems and the potential of such methods has to be utilised here. In this work, the computer algebra system magma [2] was used.

**Data structure and code.** As all Collatz polynomials are of the shape  $\frac{aX+b}{2c}$ , the triple  $\langle a,b,c\rangle$  was used to represent them. This leads to the following basic functions:

```
// Evaluate the polynomial pol (given as a triple) at the integer x
// assuming that the result is an integer
function MyEval(p,x)
return ShiftRight(x * p[1] + p[2], p[3]);
end function;
// Compute p(q(X)) for polynomials in triple representation
function MySubs(p,q)
 return <p[1]*q[1], p[1]*q[2] + ShiftLeft(p[2],q[3]), p[3]+q[3]>;
end function;
// Direct construction of the Collatz polynomial C_{1,r}
function PolyDirect(r,1)
 pol := \langle 1, 0, 0 \rangle;
 for j := 1 to 1 do
  if IsEven(r) then
   r := r \operatorname{div} 2;
                             pol[3] := pol[3] + 1;
  else
  r := (3*r+1) \text{ div } 2; pol := MySubs(<3,1,1>,pol);
 end if;
 end for;
return pol;
end function;
Using this, one can compute the Collatz polynomials for large modules by a binary
splitting method:
// Store the fist Collatz polynomials in a list for fast access
ColList := [[PolyDirect(i,1) : i in [0..2^1-1]] : 1 in [1..8]];
// Fast recursive construction of C_{1,r}
function PolyFast(r,1)
 if 1 le 8 then return ColList[1][(r mod 2^1) + 1]; end if;
 t1 := 1 \text{ div } 2;
                 t2 := 1 - t1;
 p1 := PolyFast(ModByPowerOf2(r,t1), t1);
 p2 := PolyFast(ModByPowerOf2(MyEval(p1,ModByPowerOf2(r, 1)),t2),t2);
 return MySubs(p2,p1);
end function:
  Now, one can check the Collatz conjecture for large random numbers by doing
```

Now, one can check the Collatz conjecture for large random numbers by doing  $\lfloor \log_2(n_k) \rfloor / 2$  iterations in one step. Larger steps would result in larger and more expensive Collatz polynomials, whereas smaller steps would result in a larger number of costly final evaluations.

```
len := 10^5;  n := Random(10^len); cnt := 0;
time repeat
  steps := Max(1,Ilog2(n) div 2);     cnt := cnt + steps;
  pol := PolyFast(n,steps);
```

**Results.** The code above was applied to random numbers with up to  $10^{10}$  decimal places. In all cases, the iteration ends up in 1. The run time for one number and

a statistic on the number of iterations to reach 1 are listed in the table below. All computations are performed on one core of an Intel i7-12700 processor running at 4.7 GHz.

| Number of      | Number of | Average Number      | Standard  | Time  |
|----------------|-----------|---------------------|-----------|-------|
| decimal places | examples  | of steps to reach 1 | Deviation |       |
| 10 000         | 10000     | 160 085             | 1531      | 0.02s |
| 100 000        | 10000     | 1 600 728           | 4838      | 0.25s |
| 1 000 000      | 10000     | 16 007 868          | 15177     | 2.72s |
| 10 000 000     | 10000     | 160 077 568         | 48567     | 31s   |
| 100 000 000    | 4000      | 1 600 785 302       | 152901    | 353s  |
| 1 000 000 000  | 400       | 16 007 826 613      | 516305    | 1.13h |
| 10 000 000 000 | 1         | 160 079 821 246     | −−−       | 14h   |

The statistics above indicates that the average number of steps to reach 1 is about log(n0)/ log(2/ √ 3). Further, the observed skewness is between −0.022 and 0.054 and the observed kurtosis is between 2.967 and 3.075. An application of the Kolmogorov–Smirnov test does not detect a significant difference between the observed distribution and a normal distribution.

Complexity. The table above suggests that the run time of the algorithm presented is O(N1+<sup>ǫ</sup> ), for any ǫ > 0. Here, N denotes the bit length of the input. A proof of such a statement would require an upper bound for the total stopping time of the Collatz sequence. Assuming that such a bound is of the form C · N, one can apply the standard techniques to analyse algorithms using fast multiplication [\[3\]](#page-3-3) to prove the complexity statement.

Conclusion. The investigation shows that the Collatz conjecture can be efficiently verified for random numbers with ten billion decimal places. This does not prove the conjecture. But it does illustrate what is possible using modern computer algebra systems. The interested reader may consult [\[4\]](#page-3-4) and [\[5\]](#page-3-5) for other attempts to verify the Collatz conjecture for large numbers.

# References

- <span id="page-3-0"></span>[1] Barina, D.: Convergence verification of the Collatz problem, The Journal of Supercomputing, Volume 77, Issue 3 , (2021), 2681 – 2688
- <span id="page-3-2"></span>[2] W. Bosma, J. Cannon, C. Playoust: The Magma algebra system. I. The user language, J. Symbolic Comput. 24 (1997), 235 – 265.
- <span id="page-3-3"></span>[3] J. von zur Gathen and J. Gerhard, Modern computer algebra, Cambridge Univ. Press, New York, 1999
- <span id="page-3-4"></span>[4] W. Ren, S. Li, R. Xiao and W. Bi: Collatz Conjecture for 2 b100000-1 Is True - Algorithms for Verifying Extremely Large Numbers, in: 2018 IEEE SmartWorld, Ubiquitous Intelligence & Computing, Advanced & Trusted Computing, Scalable Computing & Communications, Cloud & Big Data Computing, Internet of People and Smart City Innovation (SmartWorld/SCALCOM/UIC/ATC/CBDCom/IOP/SCI), Guangzhou, China (2018), pp. 411–416
- <span id="page-3-5"></span>[5] W. Ren: Collatz Computation Sequence for Sufficient Large Integers is Random, Preprint: https://eprint.iacr.org/2023/648.pdf
- <span id="page-3-1"></span>[6] Sch¨onhage, A.; Strassen, V.: Schnelle Multiplikation großer Zahlen. Computing (Arch. Elektron. Rechnen) 7 (1971), 281 – 292.

School of Mathematics and Statistics, University of Syndey NSW 2006, Australia

Institut fur Mathematik, Universit ¨ at W ¨ urzburg, Emil-Fischer-Straße 30, D-97074 ¨ Wurzburg, German y ¨

Email address: stephan.elsenhans@mathematik.uni-wuerzburg.de URL: https://www.mathematik.uni-wuerzburg.de/institut/personal/elsenhans.html