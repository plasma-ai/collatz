# FUNCTIONAL EQUATIONS CONNECTED WITH THE COLLATZ PROBLEM

# Lothar Berg and Günter Meinardus

Abstract. In this paper, some aspects of the famous 3n + 1 problem, due to L. Collatz, are studied. Introducing generating functions for the iterated mappings, we derive certain linear recursion formulae and investigate their properties. For the still unproved conjecture of L. Collatz we state two equivalent analytic versions, concerning the rational character of some generating functions, and the set of solutions of a linear functional equation, respectively.

Math. Subject Classification: 11B37, 39B32

**Keywords:** 3n + 1 problem, Collatz Conjecture, generating functions

#### 1 Preliminaries

The mapping  $\tau: \mathbb{N} \to \mathbb{N}$ , defined, for  $n \in \mathbb{N}$ , by

$$\tau(n) = \left\{ \begin{array}{ll} \frac{1}{2}n & \text{for} & n \equiv 0 \mod 2 \\ 3n+1 & \text{for} & n \equiv 1 \mod 2 \end{array} \right. ,$$

was introduced by L. Collatz and named after him, for the history cf. J. C. Lagarias [7]. Since, for odd n, the expression 3n+1 is always even, we will consider a modified mapping t, which is under all aspects equivalent to the Collatz mapping  $\tau$ . Most investigations are a bit easier to work out on t than on  $\tau$ , however. In addition, we continue t to the set of integers  $\mathbb{Z}$ , i.e. the mapping  $t: \mathbb{Z} \to \mathbb{Z}$  is defined, for  $n \in \mathbb{Z}$ , by

$$t(n) = \begin{cases} \frac{1}{2}n & \text{for } n \equiv 0 \mod 2 \\ \frac{1}{2}(3n+1) & \text{for } n \equiv 1 \mod 2 \end{cases}, \tag{1}$$

or by

$$t(n) = \frac{1}{4} \left\{ 4n + 1 - (-1)^n (2n+1) \right\} . \tag{2}$$

The iterates of this mapping are defined recursively by

$$t_0(n) = n, \ t_m(n) = t(t_{m-1}(n))$$
 (3)

for  $m \geq 1$ . Already as a student about 1930, L. Collatz [3] has stated the

Conjecture 1. For every number  $n \in \mathbb{N}$  there exists a number m(n) with the property

$$t_{m(n)}(n) = 1 \quad . \tag{4}$$

This conjecture, usually called the 3n+1 Conjecture, has now been verified up to  $n=5.6\times 10^{13}$ , cf. G. Leavens and M. Vermeulen [8], but a general proof of it is still open. However, there exists a series of papers dealing with the Collatz problem and its generalizations, where the problem is attacked by combinatorical, number theoretical, and also by stochastical methods in connection with Diophantine equations and ergodic theory, cf. e.g. R. Terras [11], R. E. Crandall [4] and K. R. Matthews [9]. In the following we use analytical methods by considering generating functions and functional equations. The basic ideas and equivalent versions of the main results with  $\tau$  instead of t are already contained in the preprint G. Meinardus [10].

The mapping t possesses the only fixed points 0 and -1 in  $\mathbb{Z}$ . Furthermore, there exist the three cycles

$$1, 2, 1,$$
 $-5, -7, -10, -5,$ 
 $-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34, -17$ 

of period 2,3 and 11, respectively. A generalization of Conjecture 1 is that the iterates (3) of the positive integers always enter into the first cycle, and of the negative integers into -1 or into one of the last two cycles, cf. C. Böhm and G. Sontacchi [2].

## 2 Elementary properties

The mapping t is a linear function of the discrete variable  $n \in \mathbb{Z}$ , depending on the residue class of n modulo 2. Hence, the iterates  $t_m$  with  $m \ge 1$  have the analogous property on the residue class of n modulo  $2^m$ . In order to find an explicit representation for  $t_m$ , we introduce the functions  $x_m(n)$  with values 0 and 1 by

$$t_m(n) \equiv x_m(n) \mod 2 \quad . \tag{5}$$

They have the property

$$x_j(n+2^m)=x_j(n)$$

for j < m. Then, according to R. Terras [10] and J. C. Lagarias [7], we have the

**Lemma 1.** The iterates  $t_m$  possess the representation

$$t_m(n) = \frac{1}{2^m} \left( a_{m\nu} n + b_{m\nu} \right) \text{ for } n \equiv \nu \mod 2^m$$
 (6)

and  $0 \le \nu < n$  with the coefficients

$$a_{m\nu} = 3^{x_0(\nu) + \dots + x_{m-1}(\nu)}, \ b_{m\nu} = \sum_{j=0}^{m-1} x_j(\nu) 2^j \cdot 3^{x_{j+1}(\nu) + \dots + x_{m-1}(\nu)}$$
 (7)

and the initial values

$$a_{m0}=1, b_{m0}=0$$

The first coefficients in (7) are  $a_{m\nu} = 3^k$  for exactly  $\binom{m}{k}$  values  $\nu$ . A simple consequence of (6) is

Lemma 2. The iterates  $t_m$  possess the property

$$t_m(2^m k + \nu) = a_{m\nu}k + t_m(\nu) \quad . \tag{8}$$

Furthermore, they satisfy the difference equation

$$t_m(n-2^m) + t_m(n+2^m) = 2t_m(n) . (9)$$

Equation (6) gives for m=2, in particular,

$$t_2(n) = \begin{cases} \frac{1}{4}n & \text{for } n \equiv 0 \mod 4 \\ \frac{1}{4}(3n+1) & \text{for } n \equiv 1 \mod 4 \\ \frac{1}{4}(3n+2) & \text{for } n \equiv 2 \mod 4 \\ \frac{1}{4}(9n+5) & \text{for } n \equiv 3 \mod 4 \end{cases}.$$

**Lemma 3.** The Collatz mapping t has only one proper cycle with the period 2, namely the cycle 1,2,1.

**Proof.** We have to discuss the equation  $t_2(n) = n$ , i.e. the four equations

$$n = 4n$$
,  $3n + 1 = 4n$ ,  $3n + 2 = 4n$  and  $9n + 5 = 4n$ 

which have the solutions 0,1,2 and -1, respectively. Since 0 and -1 are fixed points, we have proved the lemma

For more informations about cycles cf. R. Terras [11] and L. E. Garner [6]. By means of the discrete Fourier transform, we can easily generalize (2) to

**Lemma 4.** The iterates  $t_m$  have the unique representation

$$t_m(n) = \frac{1}{4^m} \sum_{\mu=0}^{2^m - 1} \left( \alpha_{m\mu} n + \beta_{m\mu} \right) \zeta_m^{\mu n} \tag{10}$$

with  $\zeta_m = e^{2\pi i/2^m}$  and

$$\alpha_{m\mu} = \sum_{\nu=0}^{2^{m-1}} a_{m\nu} \zeta_m^{-\mu\nu}, \ \beta_{m\mu} = \sum_{\nu=0}^{2^{m-1}} b_{m\nu} \zeta_m^{-\mu\nu} \quad . \tag{11}$$

For the proof it is only necessary to replace the coefficients in (10) by (11), and to use the orthogonality relations

$$\sum_{\mu=0}^{2^m-1} \zeta_m^{\mu(n-\nu)} = \left\{ \begin{array}{ll} 2^m \text{ for } n \equiv \nu \mod 2^m \\ 0 \text{ else} \end{array} \right.,$$

In what follows we need an estimate for the iterates.

Lemma 5. For all natural numbers m, n we have

$$t_m(n) \le \left(\frac{3}{2}\right)^m (n+1) - 1$$
 (12)

**Proof.** From (1) we easily obtain

$$t_{m+1}(n) + 1 \le \frac{3}{2} (t_m(n) + 1)$$
,

and according to the initial value  $t_0(n) = n$ , this inequality implies (12)

## 3 Generating functions

It is useful to introduce the two generating functions for the modified Collatz mapping t

$$f_m(z) = \sum_{n=0}^{\infty} t_m(n) z^n \quad , \tag{13}$$

$$g_n(w) = \sum_{m=0}^{\infty} t_m(n) w^m \tag{14}$$

with integers m, n and complex variables z, w. In view of Lemma 5, the first series converges for |z| < 1, and the second one for |w| < 2/3.

**Theorem 2.** The functions  $f_m(z)$  are rational functions of the form

$$f_m(z) = \frac{p_m(z)}{(1 - z^{2^m})^2} \tag{15}$$

with the numerator

$$p_m(z) = \sum_{\nu=1}^{2^{m+1}-1} c_{m\nu} z^{\nu} \tag{16}$$

and the coefficients

$$c_{m\nu} = \begin{cases} t_m(\nu) & \text{for } \nu = 1, 2, \dots, 2^m, \\ -t_m(\nu - 2^{m+1}) & \text{for } \nu = 2^m + 1, \dots, 2^{m+1} - 1 \end{cases}$$
 (17)

**Proof.** For |z| < 1 we consider the product

$$(1-z^{2^m})^2 f_m(z) = \left(1-2z^{2^m}+z^{2^{m+1}}\right) \sum_{n=1}^{\infty} t_m(n) z^n =$$

$$\sum_{n=1}^{2^m} t_m(n) z^n + \sum_{n=2^m+1}^{2^{m+1}} \left(t_m(n) - 2t_m(n-2^m)\right) z^n +$$

$$\sum_{n=2^{m+1}+1}^{\infty} \left(t_m(n) - 2t_m(n-2^m) + t_m(n-2^{m+1})\right) z^n ,$$

where we have used that  $t_m(0) = 0$ . According to (9) we have

$$t_m(n) - 2t_m(n-2^m) = -t_m(n-2^{m+1})$$
.

Hence, the last series vanishes, and also the term of the second series with  $n = 2^{m+1}$ , so that we have proved (16) with (17)

Analogously, we can prove, cf. a theorem of W. B. Ford [5]:

Corollary 1. For |z| > 1 the function (15) has the expansion

$$f_m(z) = -\sum_{n=1}^{\infty} t_m(-n)z^{-n}$$
.

The leading coefficient of (16) is equal to  $-t_m(-1) = 1$ , so that  $p_m(z)$  has the exact degree  $2^{m+1} - 1$ . Special examples are

$$f_0(z) = \frac{z}{(1-z)^2} ,$$

$$f_1(z) = \frac{2z+z^2+z^3}{(1-z^2)^2} ,$$

$$f_2(z) = \frac{z+2z^2+8z^3+z^4+2z^5+z^6+z^7}{(1-z^4)^2} ,$$

$$f_3(z) = \frac{2z+z^2+4z^3+2z^4+2z^5+8z^6+26z^7+z^8+7z^9+2z^{10}+5z^{11}+z^{12}+z^{13}+z^{14}+z^{15}}{(1-z^8)^2} .$$

By substitution of (6) into (13) we obtain the decomposition

$$f_m(z) = \sum_{\nu=0}^{2^m - 1} \left( \frac{a_{m\nu} z^{2^m}}{(1 - z^{2^m})^2} + \frac{t_m(\nu)}{1 - z^{2^m}} \right) z^{\nu} \quad . \tag{18}$$

By substitution of (10) into (13) we find the complete decomposition into partial fractions

$$f_m(z) = \frac{1}{4^m} \sum_{\mu=0}^{2^m-1} \left( \frac{\alpha_{m\mu}}{(1-\zeta_m^{\mu}z)^2} + \frac{\beta_{m\mu} - \alpha_{m\mu}}{1-\zeta_m^{\mu}z} \right) .$$

About the functions  $g_n$  we state the

Conjecture 2. The functions

$$g_n(w) = \sum_{m=0}^{\infty} t_m(n) w^m$$

from (14) are rational functions of the form

$$g_n(w) = \frac{q_n(w)}{1 - w^2} \quad , \tag{19}$$

where  $q_n(w)$  are polynomials with integer coefficients.

Special examples are  $g_0(w) = 0$ ,

$$g_1(w) = \frac{1+2w}{1-w^2} ,$$

$$g_2(w) = \frac{2+w}{1-w^2} ,$$

$$g_3(w) = 3+5w+8w^2+4w^3+\frac{2w^4+w^5}{1-w^2} ,$$

$$g_4(w) = 4+\frac{2w+w^2}{1-w^2} ,$$

$$g_5(w) = 5+8w+4w^3+\frac{2w^3+w^4}{1-w^2} .$$

Theorem 3. Conjecture 1 and 2 are equivalent.

**Proof.** If  $t_k(n) = 1$  for a fixed  $n \in \mathbb{N}$ , then

$$g_n(w) = \sum_{m=0}^{k-1} t_m(n)w^m + \frac{w^k + 2w^{k+1}}{1 - w^2} ,$$

i.e. *gm* is of the form (19). Conversely, if *gm* possesses the representation (19) with a polynomial *qn(w)* of degree *k* + 1, then we can write it in the form

$$g_n(w) = \sum_{m=0}^{k-1} t_m(n)w^m + \frac{d_0w^k + d_1w^{k+1}}{1 - w^2}$$

and the coefficients in (14) have the cycle *do ,*db *do.* Since both coefficients *d,* = *tm(k* + i) are positive, one of the numbers *do ,* dt must be equal to 1 according to Lemma 3 • We also introduce the generating function

$$F(z,w) = \sum_{m,n=0}^{\infty} t_m(n) z^n w^m \quad , \tag{20}$$

which is a holomorphic function of 2 variables in the polydisk Hz, w)llzl < 1, Iwl < D, and can also be represented as

$$F(z,w) = \sum_{m=0}^{\infty} f_m(z)w^m \quad , \tag{21}$$

$$F(z,w) = \sum_{n=0}^{\infty} g_n(w)z^n \quad . \tag{22}$$

# 4 Functional equations

In what follows, we use the notation

$$\lambda = e^{2\pi i/3} \quad , \tag{23}$$

and the Heeke operator H*<sup>3</sup> ,* defined for a function *u( z)* by

$$H_3 u = \frac{1}{3} \sum_{\nu=0}^{2} u(\lambda^{\nu} z^{1/3})$$

cr. G. E. Andrews [1].

Theorem 4. *The generating functions* (13),(14) *and (20) satisfy the linear functional equations*

$$f_{m+1}(z^3) = f_m(z^6) + \frac{1}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} f_m(\lambda^{\nu} z^2) \quad , \tag{24}$$

$$g_{2n}(w) = 2n + wg_n(w)$$
 , (25)

$$g_{2n-1}(w) = 2n - 1 + wg_{3n-1}(w)$$
 , (26)

$$F(z^3, w) = \frac{z^3}{(1 - z^3)^2} + wF(z^6, w) + \frac{w}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} F(\lambda^{\nu} z^2, w) \quad . \tag{27}$$

Proof. From (13) we obtain

$$f_{m+1}(z) = \sum_{n=0}^{\infty} t_m(t(n)) z^n = f_m(z^2) + \sum_{k=1}^{\infty} t_m(3k-1) z^{2k-1} .$$

On the other side, we have

$$\begin{split} \frac{1}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} f_m(\lambda^{\nu} z^2) &= \frac{1}{3} \sum_{n=0}^{\infty} t_m(n) \left( 1 + \lambda^{n+1} + \lambda^{2n+2} \right) z^{2n-1} \\ &= \sum_{k=1}^{\infty} t_m(3k-1) z^{6k-3} \quad , \end{split}$$

so that both equations imply (24).

From  $t_m(2n) = t_{m-1}(n)$  and therefore

$$g_{2n}(w) = 2n + \sum_{m=1}^{\infty} t_{m-1}(n)w^m$$

it follows (25), and from  $t_m(2n-1) = t_{m-1}(3n-1)$  and therefore

$$g_{2n-1}(w) = 2n - 1 + \sum_{m=1}^{\infty} t_{m-1}(3n-1)w^m$$

it follows (26), where in both cases we have used  $t_0(n) = n$ .

Finally, multiplying (24) by  $w^m$  and summing over m, we obtain (27) in view of  $f_0(z) = z/(1-z)^2$ 

Obviously, the homogeneous equation

$$H(z^3, w) = wH(z^6, w) + \frac{w}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} H(\lambda^{\nu} z^2, w)$$

corresponding to (27) cannot have a nontrivial solution, which is holomorphic with respect to w in the neighbourhood of w = 0, and for a fixed  $z \neq 0$ . Hence, we get the

Corollary 2. The equation (27) determines the function F(z,w) from (20) uniquely.

A simple consequence of (24) is the formula

$$f_m(z) + f_m(-z) = 2f_{m-1}(z^2)$$
 (28)

with  $m \geq 1$ .

Now, we consider the functional equation

$$h(z^3) = h(z^6) + \frac{1}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} h(\lambda^{\nu} z^2) \quad , \tag{29}$$

which is the homogeneous equation corresponding to (27) in the case w = 1. This equation is equivalent to the system of equations

$$h(z) + h(-z) = 2h(z^2)$$
 , (30)

$$h(z^3) - h(-z^3) = \frac{2}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} h(\lambda^{\nu} z^2) \quad , \tag{31}$$

which we find, if we replace z by -z in (29), cf. (28). We consider the series

$$h(z) = \sum_{n=0}^{\infty} h_n z^n \quad , \tag{32}$$

which shall be convergent for |z| < 1.

8

**Lemma 6.** The function (32) is a solution of (30), if and only if for all  $n \in \mathbb{N}$ 

$$h_{2n} = h_n \quad . \tag{33}$$

The function (32) is a solution of (31), if and only if for all  $n \in \mathbb{N}$ 

$$h_{2n-1} = h_{3n-1} \quad . \tag{34}$$

The function (32) is a solution of (29), if and only if for all  $n \in \mathbb{N}$ 

$$h_n = h_{t(n)} \quad . \tag{35}$$

**Proof.** The first statement is obvious, the second can be proved analogously as (24), and the third follows from the equivalence of (35) and the system (33), (34)

If we introduce the function

$$\beta(z) = \sum_{n=0}^{\infty} z^{2^n} \quad , \tag{36}$$

which satisfies the functional equation  $\beta(z) = z + \beta(z^2)$  and has the unit circle as natural boundary, then the general solution of (30) is

$$h(z) = h_0 + \sum_{n=0}^{\infty} h_{2n+1} \beta \left( z^{2n+1} \right) . \tag{37}$$

The solutions of (34) are

$$h_{4n+1} = h_{6n+2}$$
 , 
$$h_{8n+3} = h_{12n+5} = h_{18n+8}$$
 , 
$$h_{16n+7} = h_{24n+11} = h_{36n+17} = h_{54n+26}$$
 ,

and generally

$$h_{2^{k}(2n+1)-1} = \ldots = h_{3^{m} \cdot 2^{k-m}(2n+1)-1} = \ldots = h_{3^{k}(2n+1)-1}$$

for 0 < m < k with  $k \ge 1$ ,  $n \ge 0$  and  $n \ne 3p + 1$ . This can easely be checked, since every positive odd number can uniquely be written in the form  $2^k(2n+1) - 1$ , and for n = 3p + 1 we have the identity  $2^k(6p+3) = 3 \cdot 2^k(2p+1)$ . Hence, the solutions of (31) have the form

$$h(z) = h_0 + h_1(z + z^2) + h_3(z^3 + z^5 + z^8) + h_4z^4 + h_6z^6 + h_7(z^7 + z^{11} + z^{17} + z^{26}) + h_9(z^9 + z^{14}) + h_{10}z^{10} + h_{12}z^{12} + h_{13}(z^{13} + z^{20}) + h_{15}(z^{15} + z^{23} + z^{35} + z^{53} + z^{80}) + \cdots$$
(38)

Finally, it can easily be checked that

$$h_0 + h_1 \frac{z}{1-z} \tag{39}$$

is a solution of (29) for arbitrary constants  $h_0$  and  $h_1$ .

Conjecture 3. Besides of (39), there exist no further solutions of

$$h(z^3) = h(z^6) + \frac{1}{3z} \sum_{\nu=0}^{2} \lambda^{\nu} h(\lambda^{\nu} z^2)$$

which are holomorphic for |z| < 1.

Theorem 5. Conjecture 1 and Conjecture 3 are also equivalent.

**Proof.** If Conjecture 1 is true, then we find  $h_n = h_1$  for all  $n \in \mathbb{N}$ , and we have the property (35).

Now, we assume the existence of a number  $\nu \in \mathbb{N}$  with

$$t_m(\nu) \neq 1$$

for all  $m \in \mathbb{N}$ . Let M be the set of all these numbers  $\nu$ . We consider the function

$$\hat{h}(z) = \sum_{\nu \in M} z^{\nu} = \sum_{n=1}^{\infty} \hat{h}_n z^n$$

with

$$\hat{h}_n = \left\{ \begin{array}{l} 1 \text{ for } n \in M \\ 0 \text{ else} \end{array} \right.,$$

Obviously, these coefficients have the property (35), so that  $\hat{h}(z)$  is a solution of (29) holomorphic for |z| < 1. But in view of  $1 \notin M$ ,  $\hat{h}(z)$  has not the form (39)

# 5 The polynomials $p_m(z)$

Replacing (15) into (28), we find

$$p_m(z) + p_m(-z) = 2p_{m-1}(z^2)$$
 (40)

This equation implies that

$$p_m(z) - p_{m-1}(z^2)$$

is an odd polynomial, d. (17).

Theorem 6. *The polynomials Pm (z) have the property*

$$p_m(z_{mk}) = p_{m-1}(z_{mk}^2) + 3\frac{w_{mk}}{z_{mk}}p_{m-1}(w_{mk}) , \qquad (41)$$

*where*

$$z_{mk} = \exp\left(\frac{2\pi i k}{2^m}\right), \ w_{mk} = \exp\left(\left(\mu_{mk} + \frac{k}{2^{m-1}}\right) \frac{2\pi i}{3}\right)$$
, (42)

*for* m 1,0::; *k* < m, *and* P = *Pmk is* a *solution of the congruence*

$$2^{m-1}\mu + k \equiv 0 \mod 3 \quad . \tag{43}$$

Proof. Replacing (15) into (24), we obtain after simple changes

$$p_m(z) = p_{m-1}(z^2) + \frac{1}{3z^{1/3}} \sum_{\nu=0}^{2} \lambda^{\nu} \left( \frac{1 - z^{2^m}}{1 - w_{\nu}^{2^{m-1}}} \right)^2 p_{m-1}(w_{\nu})$$

with *<sup>W</sup> <sup>v</sup>* = *)..vZ2/ 3 .* For *<sup>Z</sup>* -+ *Zmk* we have *<sup>W</sup> <sup>v</sup>* -+ *Wmk* and *)..V/Z l / 3* -+ *Wmk/Zmk '* Moreover, we find easily

$$\lim \frac{1 - z^{2^m}}{1 - w_u^{2^{m-1}}} = \begin{cases} 3 \text{ in case of (43)} \\ 0 \text{ else} \end{cases},$$

so that the theorem is proved •

The condition (43) means that W~::-l = 1. The solutions *J1.* =*J1.mk* of (43) are

*Pmk* = 0 for k == 0 mod 3 ,

*Pmk* = 1 for <sup>k</sup> == 1 mod 3 and m == 0 mod 2, or <sup>k</sup> == 2 mod 3 and m == 1 mod 2

*Pmk* = 2 for <sup>k</sup> == 1 mod 3 and m == 1 mod 2, or <sup>k</sup> == 2 mod 3 and m == 0 mod 2

For <sup>k</sup> = 0 we have *ZmO* = *WmO* = 1, so that (41) turns into

$$p_m(1) = 4p_{m-1}(1)$$

According to *Po(1)* = 1, we obtain the solution

$$p_m(1) = 4^m \tag{44}$$

for m 0, which also can be checked by means of (7) and (18).

For *k* = <sup>2</sup><sup>m</sup> - <sup>1</sup> we have *Zmk* = -1 and *Pmk* = 2, hence *Wmk* = 1, so that (41) turns into

$$p_m(-1) = -2p_{m-1}(1)$$

and in view of (44) into the result

$$p_m(-1) = -\frac{1}{2}4^m \tag{45}$$

for  $m \ge 1$ , which also follows from (40) and (44). For  $k = 2^{m-2}$  and  $m \ge 2$  we have  $z_{mk} = i$  and  $\mu_{mk} = 1$ , hence  $w_{mk} = -1$ , so that (41) turns into

$$p_m(i) = (1+3i)p_{m-1}(-1)$$

and in view of (45) into

$$p_m(i) = -\frac{1}{8}(1+3i)4^m \tag{46}$$

for  $m \geq 2$ . Of course,  $p_m(-i)$  is the corresponding conjugate value. Generally, for  $k = 2^{m-\ell}q$  with q odd and  $m \geq \ell$ , the value  $z_{mk}$  is a root of 1 of order  $2^{\ell}$ , and both  $z_{mk}^2$  and  $w_{mk}$  are roots of 1 of order  $2^{\ell-1}$ . Hence, we obtain by induction the

Corollary 3. For every  $\ell \in \mathbb{N}$  and q odd there exists a complex number  $r_{q\ell}$  not depending on m with

$$p_m\left(e^{2\pi iq/2^\ell}\right) = r_{q\ell}4^m\tag{47}$$

for  $m > \ell$ .

Remarks. Let us mention that the functions (13) have also the representation

$$f_m(z) = \frac{1}{(1-z)^2} + \frac{m-4}{4(1-z)} + \frac{1}{4} \sum_{\nu=0}^{m-1} \frac{r_{\nu}(z)}{(1+z^{2\nu})^2} \quad , \tag{48}$$

where  $r_{\nu}(z)$  is a polynomial of degree  $2^{\nu+1}-1$  with integer coefficients, i.e. that the functions

$$d_m(z) = f_{m+1}(z) - f_m(z) - \frac{1}{4(1-z)}$$
(49)

have the form

$$d_m(z) = \frac{r_m(z)}{4(1+z^{2^m})^2} \quad . \tag{50}$$

In view of (39), the last term of (49) is a solution of (29), hence, (49) is also a solution of (24) with  $d_m$  instead of  $f_m$ , and (50) can be proved by induction beginning with

$$d_0(z) = \frac{z-1}{4(1+z)^2} .$$

In the decompositions

$$f_m(z) = \frac{p_{2m}(z)}{(1-z^{2m})^2} + \frac{p_{1m}(z)}{1-z^{2m}}$$
,

$$d_m(z) = \frac{r_{2m}(z)}{(1+z^{2m})^2} + \frac{r_{1m}(z)}{1+z^{2m}} ,$$

where the numerators are polynomials of degree  $2^m - 1$ , we find according to (18), (49) and  $a_{m+1,\nu} - 2a_{m\nu} = -(-1)^{x_m(\nu)}a_{m\nu}$  with  $x_m(\nu)$  defined by (5) that

$$p_{2m}(z) = \sum_{\nu=0}^{2^{m-1}} a_{m\nu} z^{\nu}, \ r_{2m}(z) = -\frac{1}{2} \sum_{\nu=0}^{2^{m-1}} (-1)^{x_m(\nu)} a_{m\nu} z^{\nu} \quad . \tag{51}$$

Another relation is

$$r_{2m}(z) = \frac{p_{2,m+1}(z) - 2p_{2m}(z)(1+z^{2^m})}{2(1-z^{2^m})} ,$$

since, in view of (47) and  $p_m(z_{\ell q}) = p_{2m}(z_{\ell q})$ , the numerator vanishes for  $z^{2^m} = 1$ . This relation implies

$$p_{2,m+\nu}(z) = p_{2m}(z)(1+3z^{2^m}) + r_{0m}(z)(1-z^{2^m})$$

where  $r_{0m}(z) = p_{2m}(z) + 2r_{2m}(z)$  are lacunary polynomials. Some examples are

$$r_{00}(z) = r_{01}(z) = 0 ,$$

$$r_{02}(z) = 6z ,$$

$$r_{03}(z) = 6z^{2} ,$$

$$r_{04}(z) = 6(9z^{9} + 9z^{7} + z^{5} + z^{4} + 3z) .$$

Acknowledgement. The authors thank the referee for his helpful suggestions, in particular for refering to the paper [8].

#### References

- [1] G. E. Andrews, The Theory of Partitions. Addison-Wesley Publ. Co. Reading, Mass., 1976.
- [2] C. BÖHME and G. SONTACCHI, On the existence of cycles of given length in integer sequences like  $x_{n+1} = x_n/2$  if  $x_n$  even, and  $x_{n+1} = 3x_n+1$  otherwise. Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur.64 (1978) 260-264.
- [3] L. COLLATZ, About the motivation of the (3n+1)-problem (Chinese). J. Qufu Norm. Univ., Nat. Sci. 3 (1986) 9-11.
- [4] R. E. CRANDALL, On the "3x + 1" problem. Math. Comp. 32 (1978) 1281-1292.
- [5] W. B. Ford, Studies on Divergent Series and Summability and The Asymptotic Developments of Functions Defined by Maclaurin Series. Clesea Publ. Comp. New York, N. Y., 1960, p. 205-211.
- [6] L. E. GARNER, On the Collatz 3n + 1 algorithm. Proc. Amer. Math. Soc. 82 (1981) 19-22.
- [7] J. C. LAGARIAS, The 3x + 1 problem and its generalizations. Amer. Math. Monthley 92 (1985), 3-23.
- [8] G. LEAVENS and M. VERMEULEN, 3x + 1 search programs. Comp. Math. Appl. 24 (1992) 79-99.
- [9] K. R. MATTHEWS, Some Borel measure associated with the generalized Collatz mapping. Coll. Math. 63 (1992) 191-202.
- [10] G. MEINARDUS, Über das Syracuse-Problem. Preprint Nr. 67, Mannheim 1987.
- [11] R. Terras, A stopping time problem on the positive integers. Acta Arith. 30 (1976) 211-252.

Lothar Berg Fachbereich Mathematik Universität Rostock D-18051 Rostock Günter Meinardus Fakultät für Mathematik und Informatik Universität Mannheim D-68131 Mannheim