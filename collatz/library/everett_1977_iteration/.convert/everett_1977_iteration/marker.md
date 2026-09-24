# Iteration of the Number-Theoretic Function fW) = n, f(2n + 1) = 3n + 2

### C. J. EVERETT

Los Alamos Scienti& Laboratory, Los Alamos, Nez Mexico 89745

It is a long-standing conjecture that, under iteration of the number-theoretic function,

$$f(2n) = n, f(2n + 1) = 3n + 2,$$

every integer m has an iterate f"(m) = 1. Since virtually nothing is known about the question, save that it seems to be true for m up to the millions, it may be of interest to know that almost every m has an iterate f"(m) < m, a result proved in the present report.

#### I. INTRODUCTION

Under iteration of the function

$$f(m) = \begin{cases} m/2; & m \text{ even,} \\ (3m+1)/2; & m \text{ odd,} \end{cases}$$
 (1)

every integer m > 0 gives rise to an infinite sequence of integers

$$m \to [m_0, m_1, m_2, ...],$$
 (2)

where m, = f"(m). Thus for m = 7, one finds that

$$7 \rightarrow [7, 11, 17, 26, 13, 20, 10, 5, 8, 4, 2, 1, 2, 1, 2, ...]$$

with f11(7) = 1. It has been conjectured that every m 3 1 has an iterate f"(m) = 1. It is shown here that, at any rate, almost every integer m has an iteratef"(m) < m.

#### II. THE PARITY SEQUENCE

The sequence (2) may be used to assign to every integer m > 0 a "parity sequence"

$$m \to \{x_0, x_1, x_2, ...\},$$
 (3)

42

Copyright Q 1977 by Academic Press, Inc. All rights of reproduction in any form reserved. ISSN 00014708 where x, = 0 if rnB = f"(m) is even, and s, = 1 if it is odd. For example, one sees from above that

$$7 \rightarrow \{1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, \dots\}.$$

Itistrivialthatm-+{O,0,O ,... }iffm=O.Similarlym-+(l,O,1,0 ,... }iffm-1, and hence the parity sequence for any m terminates in {xk , xlifl ,...} = (1, 0, 1, O,...> iff m, = f"(m) = 1. Thus the above conjecture asserts that ewery parity sequence not the zero sequence terminates in 1, 0, 1, O,.... If so, the list of parity sequences for m = 1, 2,... in (3) would be rather remarkable, in view of the following property, which it does indeed have; namely, the 2\* parity sequences for the integers m < 2\* have subsequences {x,, ,..., xN-r) ranging over the full set of 2\* 0, 1 vectors. Thus for N = 2, one sees that

$$0 \to [0, 0, \dots] \to \{0, 0, \dots\}$$

$$1 \to [1, 2, \dots] \to \{1, 0, \dots\}$$

$$2 \to [2, 1, \dots] \to \{0, 1, \dots\}$$

$$3 \to [3, 5, \dots] \to \{1, 1, \dots\}.$$

Moreover, all integers m = a + 2\*Q, Q = 0, 1, 2,... have identical parity sequences through component x,+,-~ . Th is is the substance of Theorem 1.

THEOREM 1. An arbitrary diadic sequence {x,, ,..., x&l} arises via (3) from a unique integer m < 2\*. Specifically, the x, determine m and mN to be of the forms

$$m = a_{N-1} + 2^N Q_N;$$
  $0 \le a_{N-1} < 2^N.$   $m_N = b_{N-1} + 3^x Q_N;$   $0 \le b_{N-1} < 3^x, X = \sum_{n=0}^{N-1} x_n.$  (4)

Hence the correspondence (3) is one to one.

Proof by induction on N = 1, 2,... . ForN=1,xo=Oimpliesm=2Q,, m, = Qr , whereas x0 = 1 implies m = 1 + 2Q,, m, = 2 + 3Q, . Assuming Eq. (4) for any N >, 1, we must consider two cases, depending on the parity of the current bNPI .

Case I. b,-, even.

- (4 xN = 0 implies QN = 2QN+1 , m = a\*--] + 2N+1QN+1 , mN = h-1 + 3x .~QN+I 7 mN+l = (h--1/2) + 3'Q~+l.
- @I XN = 1 implies QN = 1 + 2QNfl ) m = a&-l + 2\* + 2N+'QN+1, mN = (b,, + 3')+ 3x -~QN+I > mN+l = (:)(%--1 + 3X+1+ l)+3x+1Q~+, where ( {-)(3bNP1 + 3x+1 + 1) < (8)[3(3X - 1) + 3"+' + I] = 3x+1 - 1 < 3X".

Case II.  $b_{N-1}$  odd.

- (a)  $x_N = 0$  implies  $Q_N = 1 + 2Q_{N+1}$ ,  $m = a_{N-1} + 2^N + 2^{N+1}Q_{N+1}$ ,  $m_N = (b_{N-1} + 3^X) + 3^X \cdot 2Q_{N+1}$ ,  $m_{N+1} = (\frac{1}{2})(b_{N-1} + 3^X) + 3^XQ_{N+1}$ , where  $(\frac{1}{2})(b_{N-1} + 3^X) < (\frac{1}{2})(2 \cdot 3^X) = 3^X$ .
- (b)  $x_N=1$  implies  $Q_N=2Q_{N+1}$ ,  $m=a_{N-1}+2^{N+1}Q_{N+1}$ ,  $m_N=b_{N-1}+3^{\chi}\cdot 2Q_{N+1}$ ,  $m_{N+1}=(\frac{1}{2})(3b_{N-1}+1)+3^{\chi+1}Q_{N+1}$ , where  $(\frac{1}{2})(3b_{N-1}+1)<(\frac{1}{2})(3^{\chi+1}+1)<3^{\chi+1}$ . Hence Eq. (4) is true at stage N+1 in all cases.

COROLLARY. The correspondence

$$m \to [m_0, ..., m_{N-1}] \to \{x_0, ..., x_{N-1}\}$$

induces a one to one mapping of all positive integers  $m \leq 2^N$  on the set of all  $2^N$  diadic vectors  $\{x_0, ..., x_{N-1}\}$ .

## III. A DENSITY THEOREM

Let A(M) denote the number of positive integers  $m \leq M$  having some iterate  $f^k(m) < m$ . Our object is to show that the density A(M)/M approaches 1 as  $M \to \infty$ .

Consider first the case  $M = 2^N$ , for which we have the correspondence of the corollary

$$m \to [m_0, ..., m_{N-1}] \to \{x_0, ..., x_{N-1}\}.$$

Roughly, the idea is that most diadic sequences have nearly the same number of 0's and 1's if N is large. Moreover,  $x_n=0$  implies  $m_{n+1}/m_n=\frac{1}{2}$ , while  $x_n=1$  implies  $m_{n+1}/m_n=(3Q+2)/(2Q+1)\leqslant 5/3$  if  $m_n>1$ . Hence most integers  $m\leqslant 2^N$  should have  $m_N\simeq (\frac{1}{2})^{N/2}(\frac{5}{3})^{N/2}\,m_0< m_0$ . In fact, it follows from a well-known inequality of probability (Ref. 1) that the set  $H_N$  of all diadic sequences  $\{x_0,...,x_{N-1}\}$  such that

$$\frac{1}{2} - \epsilon < \frac{X}{N} < \frac{1}{2} + \epsilon, \tag{5}$$

where  $X \equiv \sum_{0}^{N-1} x_n$ ,  $\epsilon \equiv L - (\frac{1}{2})$ ,  $L \equiv \log 2/\log (10/3)$  satisfies the relation

$$\# H_N/2^N \geqslant 1 - 1/4 \epsilon^2 N. \tag{6}$$

Since condition (5) implies the inequality

$$X/N < L, \tag{7}$$

it is clear that the set  $D_N$  of diadic sequences satisfying Eq. (7) contains the set  $H_N$ , and hence

$$\# D_N \geqslant \# H_N. \tag{8}$$

Now except for the integer m = 1, the integers m < 2N whose parity sequences {x0 ,..., xN--l} satisfy (7) are of two kinds, those for which some m, -f"(m) = I(< m), n < N - 1, and the rest, for which no such m, = 1. But for the latter, the equivalence of (7) with

$$(1/2)^{N-X}(5/3)^X < 1$$

shows that

$$m_N = m_0(m_1/m_0)\cdots(m_N/m_{N-1}) \leqslant (1/2)^{N-X}(5/3)^X m_0 < m_0 = m.$$

It follows that Al >, # DN - 1 > # HN - 1, and hence by (6)

$$\lim_{N \to \infty} A(2^N)/2^N = 1. (9)$$

It remains to consider the case 2N < M < 2N+1. If we set A, = A(29 and define

$$n_N = 2^N + \{(2^{N+1} - 2^N) - (A_{N+1} - A_N)\} = A_N + (2^{N+1} - A_{N+1}) \ge 2^N, (10)$$

then for M = 2N + l,..., nN, it is obvious that

$$A(M)/M \geqslant A_N/n_N. \tag{11}$$

On the other hand, for M = nN + k, k = 1, 2 ,..., 2Ni1 - 1 - nN , one has

$$A(M)/M \geqslant (A_N + k)/(n_N + k) \geqslant A_N/n_N, \qquad (12)$$

since nN > 2N > AN. Now by Eqs. (9) and (10)

$$A_N/n_N = \frac{A_N/2^N}{A_N/2^N + 2(1 - A_{N+1}/2^{N+1})} \to 1,$$

and hence by (9), (11) and (12),

$$\lim_{M\to\infty} A(M)/M = 1.$$

In this way we are led to Theorem 2.

THEOREM 2. For the function f defined in Eq. (l), "almost evw" integer m has some iterate mk = f"(m) < m, in the sense that the density A(M)/M of such integers approaches unity.

#### REFERENCES

1. J. V. USPENSKY, "Introduction to Mathematical Probability," McGraw-Hill, New York (1937), p. 209.