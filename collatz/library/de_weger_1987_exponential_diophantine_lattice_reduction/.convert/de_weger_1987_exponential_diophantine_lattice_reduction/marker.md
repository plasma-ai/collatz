# Solving Exponential Diophantine Equations Using Lattice Basis Reduction Algorithms

B. M. M. DE WEGER\*

Mathematisch Insfiluuz, Rijks Uniuersireit Leiden, Postbus 9512, 2300 RA Leiden, The Nether1and.s

Communicated by M. Waldschmidt

Received June 5, 1986

Let S be the set of all positive integers with prime divisors from a fixed finite set of primes. Algorithms are given for solving the diophantine inequality 0 < x - y < y" in x, y E S for Iixed 6 E (0, 1 ), and for the diophantine equation x + y = z in x, y, 2 G S. The method is based on multi-dimensional diophantine approximation, in the real and p-adic case, respectively. The main computational tool is the L'-Basis Reduction Algorithm. Elaborate examples are presented. el 1987 Academic Press. Inc

#### 1. INTRODUCTION

In 1981, L. LovQsz invented an algorithm for computing a reduced (i.e., nearly orthogonal) basis of an arbitrary lattice in [w" from a known basis of the lattice. It has a surprisingly good theoretical complexity (polynomial time), and also performs very well in practice. This algorithm, together with an application to the factorization of polynomials, is described in Lenstra et al. [9]. It has several other interesting applications, such as in public-key cryptography (cf. Lagarias and Odlyzko [8]), and in the disproof of the Mertens conjecture (cf. Odlyzko and te Riele [13]). We shall refer to the algorithm as the "L3-Basis Reduction Algorithm," (L3-BRA).

The L3-BRA can also be used for solving multi-dimensional diophantine approximation problems, as Lenstra et al. already indicated [9, p. 5251. In the present paper it is shown that this enables us to find all solutions of certain exponential diophantine equations and inequalities in a routine manner. As is well known, many types of diophantine problems are associated to linear forms in logarithms of algebraic numbers (see, e.g., Baker [3, Chap. 41, Shorey and Tijdeman [ 181, Stroeker and Tijdeman [20, pp. 343-3531). Namely, for any large solution of the diophantine problem some linear form in logarithms is extremely close to zero. The Gelfond-Baker method provides effectively computable (and in many cases

<sup>\*</sup> Present address: Department of Applied Mathematics, University of Twente, P.0. Box 217, 7500 AE Enschede, The Netherlands.

explicitly computed) lower bounds for the absolute values of such linear forms. Thus, explicit upper bounds for the solutions of many diophantine problems can be obtained. The bounds that are found in this way are so large that enumeration of the remaining possibilities is practically impossible. However, it is generally assumed that the bounds are far from the actual largest solution. Therefore it is worthwile to search for methods to reduce the found upper bounds.

If the linear form in logarithms under consideration has only two terms, a simple method applies, based on continued fractions. For example, Cijsouw, Korlaar, and Tijdeman (Appendix to Stroeker and Tijdeman [20]) found in this way all solutions of the diophantine inequality

$$|p^x - q^y| < p^{\delta x} \tag{1.1}$$

for all primes p, q with p < q < 20, and 6 = 4. In Section 4.B we extend this result for many more values of p, q, and 6 = 6.

A natural generalization of (1.1) is the following problem. Let S be the set of all positive integers composed of primes from a fixed finite set { pI ,..., p,}, where t > 2, and let 6 E (0, 1). Then lind all solutions of the diophantine inequality

$$0 < x - v < v^{\delta} \tag{1.2}$$

in x, y E S. Putting X/-V = p;' . 'p:', the corresponding linear form in logarithms is

$$\Lambda = x_1 \log p_1 + \dots + x_t \log p_t$$

The continued fraction method applies only for t = 2. For f 2 3, multidimensional continued fraction algorithms are available (cf. Brentjes [S]), but they are not useful for our purposes. In Section 4.C we shall show that the L3-BRA leads to substantial improvements of the upper bounds for (1.2). Usually the new bound is of the size of the logarithm of the initial bound. For t = 6, {p, ,..., p6} = { 2, 3, 5, 7, 11, 13 >, 6 = 4, we show in detail how (1.2) can be solved completely with this method.

If the linear form is inhomogeneous of the form

$$\Lambda = x_1 \log \alpha_1 + \dots + x_n \log \alpha_n + \log \alpha_{n+1},$$

it can of course be made homogeneous by introducing the variable x,+ i as coefficient of the last term. We may then solve this (n + 1)-dimensional approximation problem, and select all solutions with x,+ , = 1. There is, however, a different approach, which may ,be faster. See Baker and Davenport [4] for n = 2, and Ellison [6 3 for n > 2. It is then needed to find good simultaneous approximations pi/q to log a,/log a, (i = l,..., n - 1). Lenstra

et al. [9, p. 5251 have indicated how the L3-BRA can be used to find such approximations. We do not work this out in the present paper.

Up to now we have only considered real linear forms in logarithms. There is a p-adic counterpart of the Gelfond-Baker theory, which provides lower bounds for the p-adic values of linear forms in p-adic logarithms of algebraic numbers. It is therefore a natural problem to devise p-adic analogues of the diophantine approximation methods sketched above. The simplest case is that of an inhomogeneous form with only one variable, such as

$$\Lambda = x \log_p \alpha_1 + \log_p \alpha_2.$$

Then it suffices to compute the p-adic expansion of log, aJog, a, far enough. See Wagstaff [21], Petho and de Weger [14], and de Weger [24]. In the case of a form with two terms, such as

$$\Lambda = x_1 \log_p \alpha_1 + x_2 \log_p \alpha_2$$

a practical p-adic analogue of the real continued fraction algorithm is needed. Such an algorithm was first formulated by Mahler [ 11, Chap. 41. A similar algorithm has been studied by de Weger [23] in the context of p-adic approximation lattices. See Agrawal et al. [ 1 ] for an application to a Thue-Mahler equation. We shall show in Section 5.C how to solve

$$p_1^{x_1} + p_2^{x_2} = w p_3^{x_3} (1.3)$$

for fixed pr , p2, pj, w using this algorithm. A natural generalization of (1.3 is the diophantine equation

$$x + y = z \tag{1.4}$$

in x, y, z E S, with S as above. We may assume gcd(x, y, z) = 1. Put p = pr, and suppose p 1 z. Then p i xy. Put x/y = p-T' \*. .pf?j. Then we have the p-adic linear form in logarithms

$$\Lambda = x_1 \log_p p_1 + \cdots + x_{t-1} \log_p p_{t-1}$$

The concept of approximation lattices of p-adic numbers, as introduced in [23], can be generalized to the multi-dimensional case, as we shall see in Section 5.B. Then we can apply the L3-BRA. In Section 5.D we show how this can be used to solve (1.4) explicitly. We give details for t = 6, {pl ,..., p6} = (2, 3, 5, 7, 11, 13). This generalizes the results of Alex [2], who gave a complete solution of (1.4) for t = 4, {pl ,..., p4} = (2, 3, 5, 7) by elementary arguments. The case where z has only one prime divisor was treated by Rumsey and Posner [16], also by elementary means.

Many diophantine equations, such as the Thue equation, the Thue-

Mahler equation, the hyperelliptic equation and the Mordell equation, lead to linear forms in logarithms similar to those described above. These equations differ from our examples (1.2) and (1.4) in that the path from the equation to the linear form in logarithms is not as straightforward; it leads through some algebraic number theory. This clearly does not affect the applicability of our approximation methods for reducing upper bounds, since they are based only on the linear forms themselves.

#### 2. BOUNDS FOR LINEAR FORMS IN LOGARITHMS

In this section we quote the results that we use from the theory of linear forms in logarithms. We do not quote the theorems in full generality, since we apply them only for logarithms of rational integers, and for rational coefficients. The results provide lower bounds for linear forms in logarithms in the real and p-adic cases. We chose results that give completely explicit constants and lead to convenient upper bounds for the solutions of the diophantine problems we want to solve. We stress that our methods for reducing these bounds are in principle independent of the size of the bounds.

Let p, ,..., pI1 (n > 2) be rational integers such that 2 <p, < .. <p,,, and [Q(p;l',..., pf,"): Q] = 2". Let b ,,..., h,,eZ', and put B=max, SiG,l IhJ. In the real case we have the following result.

LEMMA 2.1. (Waldschmidt). Let

$$A = b_1 \log p_1 + \cdots + b_n \log p_n$$

he nonzero. Put

$$V_i = \max(1, \log p_i) \qquad (i = 1, ..., n), \ \Omega = V_1 \cdots V_n,$$

$$C_1 = 2^{9n + 26} n^{n + 4} \Omega \log(eV_{n-1}), \qquad C_2 = C_1 \log(eV_n).$$

Then

$$|A| > \exp\{-(C_1 \log B + C_2)\}.$$

This lemma was proved by Waldschmidt [22]. In the case n = 2 a sharper bound was given by Mignotte and Waldschmidt [ 121. In the p-adic case we have the following result:

LEMMA 2.2. (van der Poorten). Let p be a prime with p i pi (i = l,..., n). Let

$$\Lambda = b_1 \log_p p_1 + \cdots + b_n \log_p p_n$$

be nonzero. Choose p, ti with 2/(n + 1) d p 6 2, 0 < K < p/2. Put

$$\begin{split} V_i &= \max(e, \log p_i) & (i = 1, ..., n), \ \Omega = V_1 \cdots V_n, \\ G_p &= \begin{cases} p(p-1) & \text{if} \quad p = 2, 3 \\ p-1 & \text{if} \quad p \geqslant 5, \end{cases} \\ \varepsilon &= (\mu - \kappa)/(1 + \kappa)(1 + \mu)(n+1), \\ k &= \max\{(16n)^{(1+1/\kappa)(n+1)}, (8/\varepsilon)^{(1+\mu)(n+1)}, 16^{1/\varepsilon}\}, \\ C_3 &= 4(n+1)^{(n+1)} k^{(1+\mu)}(G_p/\log p) \ \Omega. \end{split}$$

Then B < I, OY

$$\operatorname{ord}_{p}(\Lambda) \leqslant C_{3}(\log B)^{2}$$
.

This lemma follows from the proof of Theorem 2 of van der Poorten [IS]. Note that we omitted the factor n(2D2)"+ I, since D = 1; cf. van der Poorten [ 15, p. 351. To save computation time we may choose p, K as a function of n such that C3 is minimal, for van der Poorten's estimate (16(n + l))"("+') for 4(n + l)(ncl'k('+V) (with p = 2, K = +) is rather crude. Note that for n = 2 a sharper bound was by Schinzel [ 171. It is expected that the constant C3 of Lemma 2.2 can be sharpened considerably (van der Poorten, private communication).\*

We also need the following simple lemma. For its proof, see Petho and de Weger [14, Lemma 2.23.

LEMMA 2.3. Let a> 0, h > 1, b > (e'/h)", and let x E R satisfv .Y 6 a + b(log x)". Then

$$x < (2a^{1/h} + 2b^{1/h}\log(h^hb))^h.$$

### 3. THE L3-B~srs REDUCTION ALGORITHM

In this section we describe how we use the L3-BRA. All lattices that appear in this paper are integral lattices, that is, sublattices of Z". In the algorithm as stated in [9, Fig. 1, p. 5211, non-integral rationals may occur, even if the input consists of rational integers only. We now describe a variant of the L3-BRA in which only integers occur. This has the advantage of avoiding rounding-off errors. Let Tc Z" be a lattice with basis vectors b, ,..., b,. Define b:, pu, di as in

[9], (1.2), (1.3), (1.24), respectively. The di can be used as denominators

published in the Proceedings of the 1986 Durham Conference. His results lead (in Section 5) to bounds less than the square root of the bounds we derived using Lemma 2.2.

for all numbers that appear in the original algorithm [9, p. 523). Thus, put for all relevant i, j,

$$\mathbf{c}_i = d_{i-1} \mathbf{b}_i^*, \tag{3.1}$$

$$\lambda_{i,j} = d_j \mu_{i,j}. \tag{3.2}$$

They are integral, by [9], (1.2X), (1.29). Note that, with Bi= lb,Fj2.

$$d_i = d_{i-1}B_i. (3.3)$$

We can now rewrite the L3-BRA in terms of ci, d,, i.,,j instead of b,?, Bi, pi.,, thus eliminating all non-integral rationals. We give this variant of the algorithm in Table 1. All the lines in this variant are evident from applying

TABLE I Variant of the LA-Basis Reduction Algorithm

$$d_{0} := 1;$$

$$\mathbf{c}_{i} := \mathbf{b}_{i};$$

$$\lambda_{i,j} := (\mathbf{b}_{i}, \mathbf{c}_{j});$$

$$\lambda_{i,j} := (\mathbf{d}_{j}, \mathbf{c}_{i} - \lambda_{i,j} \mathbf{c}_{j})/d_{j-1}$$

$$d_{j} := (\mathbf{c}_{i}, \mathbf{c}_{-i})_{i,j} \mathbf{c}_{i}$$

$$d_{j} := (\mathbf{c}_{i}, \mathbf{c}_{-i})_{i,j} \mathbf{c}_{i}$$

$$d_{i} := (\mathbf{c}_{i}, \mathbf{c}_{-i})_{i,j} \mathbf{c}_{i}$$

$$k := 2;$$
(1) perform (\*) for  $l = k - 1$ ;\nif  $4d_{k-2}d_{k} < 3d_{k-1}^{2} - 4\lambda_{k,k-1}^{2}$ , go to (2);
perform (\*) for  $l = k - 2,..., 1$ ;\nif  $k = n$ , terminate:
$$k := k + 1;$$
go to (1);
(2) 
$$\begin{pmatrix} \mathbf{b}_{k-1} \\ \mathbf{b}_{k} \end{pmatrix} := \begin{pmatrix} \mathbf{b}_{k} \\ \mathbf{b}_{k-1} \end{pmatrix}; \begin{pmatrix} \mathbf{u}_{k-1} \\ \mathbf{u}_{k} \end{pmatrix} := \begin{pmatrix} \mathbf{u}_{k} \\ \mathbf{u}_{k-1} \end{pmatrix};$$

$$\begin{pmatrix} \lambda_{k-1,j} \\ \lambda_{k,j} \end{pmatrix} := \begin{pmatrix} \lambda_{k,l} \\ \lambda_{k-1,j} \end{pmatrix} \text{ for } j = 1,..., k-2;$$
(B) 
$$\begin{pmatrix} \lambda_{i,k-1} \\ \lambda_{i,k} \end{pmatrix} := \begin{pmatrix} \lambda_{i,k-1} \\ \lambda_{k,k-1} \end{pmatrix} + \lambda_{i,k} \begin{pmatrix} d_{k-2} \\ -\lambda_{k,k-1} \end{pmatrix} \end{pmatrix} / d_{k-1} \text{ for } i = k+1,..., n;$$
(C) 
$$d_{k-1} := (d_{k-2}d_{k} + \lambda_{k,k-1}^{2})/d_{k-1};$$
\nif  $k > 2$ , then  $k := k-1$ ;
go to (1);
(\*) if  $2 \mid \lambda_{k,l} \mid > d_{l}$ , then
$$\begin{cases} r := \text{ integer nearest to } \lambda_{k,l}/d_{l}; \\ \mathbf{b}_{k} := \mathbf{b}_{k} - r\mathbf{b}_{l}; \mathbf{u}_{k} := \mathbf{u}_{k} - r\mathbf{u}_{l}; \\ \lambda_{k,l} := \lambda_{k,l} - r\lambda_{l,l} \text{ for } j = 1,..., l-1; \\ \lambda_{k,l} := \lambda_{k,l} - r\lambda_{l,l} \text{ for } j = 1,..., l-1; \end{cases}$$

(3.1), (3.2), and (3.3) to the corresponding lines in the original algorithm, except the lines (A), (B), and (C), which will be explained below.

We added a few lines to the algorithm, in order to compute the matrix of the transformation from the initial to the reduced basis. Let C be the matrix with column vectors  $\mathbf{b}_1,...,\mathbf{b}_n$  (we say: the matrix associated to the basis  $\mathbf{b}_1,...,\mathbf{b}_n$ ), and let B be the matrix associated to the reduced basis computed by the algorithm. Then we define this transformation matrix V by B = CV. More generally, let U be the matrix of a transformation from some  $C_0$  to C, so  $C = C_0U$ . Denote the column vectors of U by  $\mathbf{u}_1,...,\mathbf{u}_n$ . All manipulations in the algorithm done on  $\mathbf{b}_1,...,\mathbf{b}_n$  are also done on  $\mathbf{u}_1,...,\mathbf{u}_n$ . Then the algorithm gives as output matrices B and B0, such that B0 is associated to a reduced basis, B = CV, and B0, such that B1 is associated to a reduced basis, B = CV1, and B2, such that B3 is associated to a reduced basis, B = CV3, and B4, such that B5 is associated to a reduced basis, B = CV5, and B6 is the matrix of the transformation from B7 to B8. In particular, if B8 is the matrix of the transformation from B9 to B8. In particular, if B9 is the matrix of the transformation from B9 to B9. In particular, if B9 is the matrix of the transformation from B9 to B9. In particular, if B9 is the matrix of the transformation from B9 to B9. In particular, if B9 is the matrix of the transformation from B9 to B9. In particular, if B9 is the matrix of the transformation from B9 to B9. In particular, if B9 is the matrix of the transformation from B9 to B9.

We now explain lines (A), (B), and (C).

(A) From [9], (1.2) it follows that

$$\mathbf{c}_{i} = d_{i-1}\mathbf{b}_{i} - \sum_{k=1}^{i-1} \frac{d_{i-1}}{d_{k-1}d_{k}} \lambda_{i,k}\mathbf{c}_{k}.$$

Define for j = 0, 1, ..., i - 1,

$$\mathbf{c}_{i}(j) = d_{j}\mathbf{b}_{i} - \sum_{k=1}^{j} \frac{d_{j}}{d_{k-1}d_{k}} \lambda_{i,k}\mathbf{c}_{k}.$$

Then  $\mathbf{c}_i(0) = \mathbf{b}_i$ , and  $\mathbf{c}_i(i-1) = \mathbf{c}_i$ . The  $\mathbf{c}_i(j)$  is exactly the vector computed in (A) at the jth step, since

$$(d_j \mathbf{c}_i(j-1) - \lambda_{i,j} \mathbf{c}_j)/d_{j-1}$$

$$= d_j \mathbf{b}_i - \sum_{k=1}^{j-1} \frac{d_j}{d_{k-1} d_k} \lambda_{i,k} \mathbf{c}_k - \frac{d_j}{d_{j-1} d_j} \lambda_{i,j} \mathbf{c}_j = \mathbf{c}_i(j).$$

This explains the recursive formula in line (A). It remains to show that the occurring vectors  $\mathbf{c}_i(j)$  are integral. This follows from

$$d_j \sum_{k=1}^j \frac{1}{d_{k-1}d_k} \lambda_{i,k} \mathbf{c}_k = d_j \sum_{k=1}^j \mu_{i,k} \mathbf{b}_k^*,$$

which is integral by [9, p. 523, l. 11].

(B), (C) Note that the third and fourth line, starting from label (2), in the original algorithm are independent of the first, second, and fifth line. Thus a permutation of these lines is allowed. We rewrite the first, second,

and fifth line as follows, where we indicate variables that have been changed by a prime,

$$B'_{k-1} := B_k + \mu_{k,k-1}^2 B_{k,k-1}; (3.4)$$

$$B'_{k} := B_{k-1} B_{k} / B'_{k-1}; (3.5)$$

$$\mu'_{k,k-1} := \mu_{k,k-1} B_{k-1} / B'_{k-1}; \tag{3.6}$$

$$\mu'_{i,k-1} := \mu'_{k,k-1}\mu_{i,k-1} + (1 - \mu_{k,k-1}\mu'_{k,k-1})\mu_{i,k};$$
for  $i = k+1$ 

$$\mu'_{i,k} := \mu_{i,k-1} - \mu_{k,k-1} \mu_{i,k} \tag{3.8}$$

The d, remain unchanged for i = 0, l,..., k - 2, and by (3.5) also for i = k. Now, (3.4) is equivalent to

$$\frac{d'_{k-1}}{d_{k-2}} = \frac{d_k}{d_{k-1}} + \frac{\lambda_{k,k-1}^2}{d_{k-1}^2} \frac{d_{k-1}}{d_{k-2}},\tag{3.9}$$

which explains (C). From (3.6) we find

$$\frac{\lambda'_{k,k-1}}{d'_{k-1}} = = \frac{\lambda_{k,k-1}}{d_{k-1}} \frac{d_{k-1}}{d_{k-2}} \frac{d'_{k-2}}{d'_{k-1}},$$

hence &.& , remains unchanged. From (3.7) we obtain

$$\frac{\lambda'_{i,k-1}}{d'_{k-1}} = \frac{\lambda_{k,k-1}}{d'_{k-1}} \frac{\lambda_{i,k-1}}{d_{k-1}} + \left(1 - \frac{\lambda_{k,k-1}}{d_{k-1}} \frac{\lambda_{k,k-1}}{d'_{k-1}}\right) \frac{\lambda_{i,k}}{d_k},$$

whence, by multiplying by d, ~, d;, \_ , and using (3.9)

$$d_{k-1}\lambda'_{i,k-1} = \lambda_{k,k-1}\lambda_{i,k-1} + (d_{k-1}d'_{k-1} - \lambda_{k,k-1}^2) \frac{\lambda_{i,k}}{d_k}$$
$$= \lambda_{k,k-1}\lambda_{i,k-1} + d_{k-2}\lambda_{i,k}.$$

Finally, from (3.8) we see

$$\frac{\lambda'_{i,k}}{d_k} = \frac{\lambda_{i,k-1}}{d_{k-1}} - \frac{\lambda_{k,k-1}}{d_{k-1}} \frac{\lambda_{i,k}}{d_k},$$

and (B) follows.

In our applications we often have a lattice r, of which a basis is given such that the associated matrix, A say, has the special form 1 <sup>0</sup>

$$A = \begin{pmatrix} 1 & & 0 \\ 0 & \ddots & \\ \theta_1 & \cdots & \theta_n \end{pmatrix},$$

where the 13, are large integers (they may have several hundreds of digits). We can compute a reduced basis of this lattice directly, using the matrix A itself as input for the L3-BRA. But it may save time and space to split up the computation into several steps with increasing accuracy, as follows.

Let k be a natural number (the number of steps), and let 1 be a natural number such that the fIi have about kl (decimal) digits. For i= l,..., n, j = I,..., k, put

$$\theta_i^{(j)} = [\theta_i/10^{l(k-j)}],$$

and define \$I" by

$$\theta_i^{(j+1)} = 10^I \, \theta_i^{(j)} + \psi_i^{(j)}.$$

Thus, the +I" are blocks of 1 consecutive digits of Oi. Define for the relevant j,

$$A_{j} = \begin{pmatrix} 1 & 0 \\ 0 & \ddots & 0 \\ 0 & 1 & 0 \\ \theta_{1}^{(j)} & \cdots & \theta_{n}^{(j)} \end{pmatrix} , \qquad \Psi_{j} = \begin{pmatrix} 0 \\ \psi_{1}^{(j)} & \cdots & \psi_{n}^{(j)} \end{pmatrix}.$$

$$E = \begin{pmatrix} 1 & 0 \\ 0 & 1 & 0 \\ 0 & 1 & 0 \end{pmatrix}.$$

Then it follows at once that

$$A_{j+1} = EA_j + \Psi_j.$$

Note that A, = A, since elk' = Bi. Put UO = Z, C, = A,. For some j 2 1 let C, and U,- , be known matrices. Then we apply the L3-BRA to C= C,, Ii = U, \_, . We thus find matrices B, and U, such that

$$B_j = C_j U_{j-1}^{-1} U_j.$$

Now put

$$C_{j+1} = EB_j + \Psi_j U_j.$$

By induction the matrices B,, C,, and U, are well defined for j= l,..., k. Note that

$$C_{i+1}U_i^{-1} = EC_iU_{i-1}^{-1} + \Psi_i$$

so the C,U, I, satisfy the same recursive relation as the A,. Since C, U;' = A,, we have C,U, !, = A, for all j. Hence

$$B_j = C_j U_{j-1}^{-1} U_j = A_j U_j,$$

and it follows that B, and A, are associated to bases of the same lattice, which is ZY Moreover, since B, is output of the L3-BRA. it is associated to a reduced basis of f.

Let us now analyse the computation time. For a matrix A4 we denote by L(M) the maximal number of (decimal) digits of its entries. If the L3-BRA is applied to a matrix C, with as output a matrix B, then according to the experiences of Lenstra, Odlyzko (cf. Lenstra [ 10, p. 71) and ourselves, the computation time is proportional to L(C)3 in practice. Since B is associated to a reduced basis, we have

$$L(B) \simeq {}^{10}\log(\det(\Gamma))/n.$$

In our situation, L(A,) 2: fj, L( Y,) N 1, and since det(Bj) = det(A,) = Bi", we have L(B,) 2: lj/n. Put B,= (b\$j'), U, = (u:,i'). Then by B,= A,U, and the special shape of A, we have b,,, ( j) = ~fjh) for i = l,..., n - 1, h = I,..., n, and

$$u_{n,h}^{(j)} = (-b_{1,h}^{(j)}\theta_1^{(j)} - \cdots - b_{n-1,h}^{(j)}\theta_{n-1}^{(j)} + b_{n,h}^{(j)})/\theta_n^{(j)}.$$

It follows that L( U,) N L(B,). So

$$L(C_i) \simeq \max(L(EB_{i-1}), L(\Psi_{i-1}U_{i-1})) \simeq l + l(j-1)/n$$

Instead of applying the L3-BRA once with A as input, we apply it k times, with Cl,..., C, as input. Thus we reduce the computation time by a factor

$$\frac{L(A)^3}{\sum_{j=1}^k L(C_j)^3} \simeq \frac{(lk)^3}{\sum_{j=1}^k l^3 (1 + (j-1)/n)^3} = \frac{k^3 n^3}{\sum_{j=0}^{k-1} (n+j)^3}.$$

For k between 2.5n and 3n this expression is maximal, about 0.4n2. So the reduction in computation time is considerable. The storage space that is required is also reduced, since the largest numbers that appear in the input have I( 1 + ((k - 1)/n)) digits.

We use the L3-BRA for finding a lower bound for the length of the nonzero vectors of a lattice f. Let 1.1 denote the euclidean length on [w". Put

$$l(\Gamma) = \min_{\mathbf{0} \neq \mathbf{x} \in \Gamma} |\mathbf{x}|.$$

Then the following inequality holds (cf. [9, (l.ll)]).

LEMMA 3.1. (Lenstra et al.). Let b, ,..., b, be a reduced basis of the lattice IY Then

$$l(\Gamma) \geqslant 2^{-(n-1)/2} |\mathbf{b}_1|.$$

In some applications we want to compute all vectors in a lattice with length bounded by a given constant. To do this we employ a recent algorithm of Fincke and Pohst [7], in combination with the L3-BRA.

#### 4. A DIOPHANTINE INEQUALITY

Let p, < . . . <pr be prime numbers, where t > 2. Let S be the set of all positive integers composed of these primes only, so

$$S = \{ p_1^{x_1} \cdots p_t^{x_t} : x_i \in \mathbb{Z}, \ x_i \geqslant 0 \text{ for } i = 1, ..., t \}.$$

Let 0 < 6 < 1 be a fixed real number. We study the diophantine inequality

$$0 < x - y < y^{\delta} \tag{4.1}$$

in x, y E S. For a solution x, y of (4.1), the finitely many z E N for which zx, zy is also a solution of (4.1) can be found without any difficulty. Therefore we may assume that (x, y) = 1. Put

$$X = \max_{1 \le i \le t} \operatorname{ord}_{p_i}(xy)$$

Tijdeman showed that there exists a computable number c, depending on p, only, such that for all x, y E S with x > y 2 3,

$$x - y > y/(\log y)^c$$

(cf. Shorey and Tijdeman [ 18, Theorem 1.11). Thus, for any solution of (4.1) a bound for X can be computed, and we do so in Section 4.A. In Sections 4.B and 4.C we show how to reduce such an upper bound, in the cases t = 2 and t 2 3 respectively.

# 4.A. Upper Bounds

THEOREM 4.1. In the above notation, put

$$C_4 = 2^{9t+26}t^{t+4} \max\left(1, \frac{1}{\log p_1}\right) \log p_2 \cdots \log p_t \log(e \log p_{t-1})/(1-\delta),$$

$$C_5 = 2 \log 2/\log p_1 + 2C_4 \log(eC_4 \log p_1).$$

Then the solutions of (4.1) satisfy X< C,.

Ptmji If y 6 \$Y, then ~1" > .Y -J> 3~: which contradicts j' 3 1. So J > 4.~. Put n = log(.u/jl), then

$$0 < A < x/y - 1 < y^{-(1-\delta)} < (\frac{1}{2}x)^{-(1-\delta)}. \tag{4.2}$$

By s = max( .q y ) 2 p.Fq we obtain

$$0 < \Lambda < 2^{1-\delta} p_1^{-(1-\delta)X}. \tag{4.3}$$

We apply Lemma 2.1 to A, with n = t, q = 2. Since p, 2 3 we have Vi = log pi for i 3 2. Thus

$$\Lambda > \exp\{-(\log X + \log(e\log p_t)) C_4(1-\delta)\log p_1\}.$$

Combining this with (4.3) we find

$$X < C_4 \log(e \log p_1) + \log 2/\log p_1 + C_4 \log X$$

The result now follows from Lemma 2.3, since C, > e2. 1

EXAMPLES. With t=2, 2<p,,<199 and S=\$, we have C,<2.3Ox 10" and C,<1.97x 1019. With t=6, 2<p,<l3 and S=+ we find C, < 8.37 x 1O33 and C, < 1.35 x 1036.

### 4.B. The Case t = 2

In this section we work out the example t = 2, 2 <pi < 199 and 6 = &. We find all solutions of (4.1) with these parameters, thus extending a result of Cijsouw, Korlaar, and Tijdeman (Appendix to Stroeker and Tijdeman [20]). We write

$$\Lambda = |x_1 \log p_1 - x_2 \log p_2|,$$

where x1, x2 are both positive integers. We assume that

$$p_1^X > 10^{25}, (4.4)$$

since it is easy to find the remaining solutions. Let logp,/logp, have the simple continued fraction expansion

$$\log p_1/\log p_2 = [0; a_1, a_2, \dots],$$

and let the converge& ~,,/q,, be defined by

$$r_{-1} = 1,$$
  $r_0 = 0,$   $r_n = a_n r_{n-1} + r_{n-2},$   $q_{-1} = 0,$   $q_0 = 1,$   $q_n = a_n q_{n-1} + q_{n-2}$   $(n = 1, 2,...).$ 

It is well known that r/q is a convergent of a real number CI if

$$|\alpha - r/q| < 1/2q^2,$$

and that a11 convergents r,/q,, of a = [ao; a,, a,,...] satisfy

$$1/(a_{n+1}+2) q_n^2 < |\alpha - r_n/q_n| < 1/a_{n+1} q_n^2.$$
 (4.5)

We may assume that (x,, x2) = i. We now have the following criteria.

LEMMA 4.2. Assume (4.4).

(a) If (4.3) holds for some x1,x2, then x2=rk, x,=qk for some k 6 92, and

$$a_{k+1} + 2 > p_1^{q_k/10} \frac{1}{q_k} \frac{\log p_2}{2^{1/10}}.$$

(b) If for some k

$$a_{k+1} > p_1^{q_k/10} \frac{1}{q_k} \frac{\log p_2}{2^{1/10}},$$

then (4.3) holds for x2 = rk, xl = qk.

Proof: First we show that x, > x2, hence X= x, . Namely, if x, < x2, then

$$\Lambda = x_2 \log p_2 - x_1 \log p_1 > X(\log p_2 - \log p_1) \geqslant X \log \frac{199}{197} > 0.0101 X.$$

From (4.3) and (4.4) we infer

$$0.0101 \le 0.0101 \ X < A < 2^{1/10} 10^{-5/2} < 0.0034,$$

which is contradictory. Next we prove that

$$p_1^{X/10} > 3.1 X. (4.6)$$

Namely, suppose the contrary. Then 2x"o< 3.1 X, and it follows that X < 80. This contradicts 3.1 X2 pF"O > 105'\*. Now, (4.3) is equivalent to

$$\left| \frac{x_2}{X} - \frac{\log p_1}{\log p_2} \right| < \frac{2^{1/10}}{\log p_2} p_1^{-X/10} \frac{1}{X}. \tag{4.7}$$

|   | ಥ            |
|---|--------------|
| • | 3            |
| • | 4.3a         |
|   | (Theorem 4   |
| ļ | _            |
|   | =            |
| Ç | ABLE         |
| ۰ | _            |
| ć | $\mathbf{x}$ |
|   | 7            |

|                                                                         |                                                            |                                                                                                       |                                                             | DIOPH                                                                            | ANTINE EC                                                                                                                                            | CATIONS                                                                                      |                                                                                                                                                                         | 337                                                                                                                                                                                                                                                                    |
|-------------------------------------------------------------------------|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0.85578<br>0.88985<br>0.89708                                           | 0.89710<br>0.86722<br>0.83013<br>0.83680                   | 0.87580<br>0.87844<br>0.87844<br>0.89170                                                              | 0.89729                                                     | 0.87890<br>0.87990<br>0.88284<br>0.89638                                         | 0.88730<br>0.89400<br>0.89920<br>0.86840<br>0.89368                                                                                                  | 0.89828<br>0.87071<br>0.84941<br>0.88788<br>0.88933                                          | 0.89390<br>0.89755<br>0.86078<br>0.89319<br>0.89402                                                                                                                     | 0.84151<br>0.86903<br>0.89326<br>0.86709<br>0.89791<br>0.89060                                                                                                                                                                                                         |
| 504 03636 19364 67383<br>511 11675 33006 41401<br>550 32903 17162 48441 | 66278 37885 4<br>35917 84760 9<br>93665 78235 (4592) 24201 | 2459 37419 15531 18401<br>8594 75474 86093 97887<br>9269 03592 93721 91597<br>36197 31987 96201 91349 | 73742 41268 94928<br>73742 41268 94928<br>10462 21254 11204 | 38298 68155 95733<br>38298 68155 95733<br>89415 46411 90705<br>25103 10231 50136 | 60999 70612 05831 (52677 95033 67185 87480 33764 77543 (38596 84695 57044 59227 19491 55588 (                                                        | 38596 84695 57044 572435 68515 13248 90403 56526 21403 55404 46318 60195 60662 62396 00904   | 32118 38877 95485 51051 57369<br>98768 32533 36131 80951 12441<br>1 23414 74201 97479 41888 22591<br>1 93813 41794 57931 33178 02199<br>1 93832 45667 68001 98967 96723 | 1 93813 41794 57931 33178 02199<br>2 25501 16774 16274 31786 82911<br>123 63541 71303 11583 51179 80561<br>587 32059 59385 49335 38673 30551<br>63325 11891 36789 38604 32759 54593<br>5 07282 02989 53863 75247 83563 99681<br>15 49673 14251 78936 43509 93277 30561 |
| 13<br>10<br>11                                                          | 21<br>8<br>8<br>9                                          | ,∞o.11o.8                                                                                             | 80 O;                                                       | ₹ v v €                                                                          | 10<br>10<br>10<br>14                                                                                                                                 | 12 12 11 12 11 11 11 11 11 11 11 11 11 1                                                     | 25<br>11<br>11<br>23<br>23<br>24<br>25<br>25<br>25<br>26<br>27<br>27<br>27<br>27<br>27<br>27<br>27<br>27<br>27<br>27<br>27<br>27<br>27                                  | 11<br>12<br>13<br>15<br>15<br>16<br>16                                                                                                                                                                                                                                 |
| 23<br>41                                                                | 31<br>173<br>181<br>107                                    | 199<br>127<br>53<br>149                                                                               | , 6<br>101                                                  | 5 <u>19</u> 19 19 2                                                              | 47<br>151<br>7<br>181<br>41                                                                                                                          | 181<br>17<br>89<br>157<br>163                                                                | 13<br>191<br>199<br>3                                                                                                                                                   | 199<br>31<br>181<br>77<br>77<br>83                                                                                                                                                                                                                                     |
| 505 44702 84992 93771<br>505 44702 84992 93771<br>558 54586 40832 84007 | 00668 57828 8<br>00668 57828 8<br>92150 46068 4            | 2472 15921 50840 12303<br>8650 41591 93813 37933<br>9223 37203 68547 75808<br>36472 99637 71707 86403 | 97629 48382 (<br>98913 15123                                | 95147 90517 95528<br>39456 73899 22223<br>91258 90425 67261<br>31322 57461 54785 | 54 80386 85778 48021 85939<br>61 32610 41568 09986 48961<br>94 44732 96573 92904 27392<br>377 78931 86295 71617 09568<br>377 78931 86295 71617 09568 | 29227 19491 55588 (99329 23061 75295 964529 07345 03927 (60886 84617 89454 91963 07555 77663 | 32199 05755 81317 97268 37607<br>98497 32675 80761 10947 11841<br>1 23375 11914 21716 63622 74241<br>1 93428 13113 83406 67952 98816<br>1 93428 13113 83406 67952 98816 | 1 93832 45667 68001 98967 96723<br>2 25393 40290 69225 80878 63249<br>123 79400 39285 38027 48991 24224<br>587 44031 06360 42001 88795 53643<br>63382 53001 14114 70074 83516 02688<br>5 07060 24009 12917 60598 68128 21504<br>15 50293 28026 62396 21526 95351 05521 |
| 17<br>17<br>21                                                          | 44.00                                                      | 5117.84                                                                                               | 8 4 6 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8                     | 31228                                                                            | 11<br>16<br>27<br>27<br>27                                                                                                                           | 44<br>46<br>12<br>12<br>13                                                                   | 882423                                                                                                                                                                  | 28<br>17<br>10<br>10<br>10<br>10<br>10<br>10<br>10<br>10<br>10<br>10<br>10<br>10<br>10                                                                                                                                                                                 |
| 111                                                                     | 61 67 75                                                   | 4 <u>2</u> 2000                                                                                       | 70 m                                                        | 2552                                                                             | 2223                                                                                                                                                 | 4° £ £ £ £                                                                                   | 223717                                                                                                                                                                  | wr 242 22                                                                                                                                                                                                                                                              |

| _       |
|---------|
| 6       |
| =       |
| 4.1     |
| 4.3b    |
| Theorem |
| Ξ       |
|         |
| щ       |
| ABLE    |

| DIOPHANTINE EQUATIONS                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 371                                                                                                      |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| 0.87619<br>0.88656<br>0.88656<br>0.88631<br>0.87497<br>0.8579<br>0.89708<br>0.898739<br>0.898739<br>0.898739<br>0.898739<br>0.898730<br>0.898842<br>0.897893<br>0.898842<br>0.897893<br>0.898842<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.8968843<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.896883<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.88683<br>0.886 | 0.89088<br>0.89829<br>0.88250<br>0.88234                                                                 |
| 42 42074 74827 76576 50 54210 65137 26817 50 54210 65137 26817 96 54915 73730 46875 97 65625 00000 00000 154 47237 77391 19461 504 03636 19364 67383 550 32903 17162 48441 787 66278 37885 49761 789 60688 57828 84121 787 66278 37885 49761 2472 15921 50840 12303 6582 95200 58400 35281 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6502 11142 24979 47648 6503 10231 50136 29321 41 2005 87698 35408 01536 54140 62500 00000 00000 9 25103 10231 50136 29321 41 2005 87698 3764 47543 05649 130 90925 53986 67734 38464 188 32349 19413 17426 09041 379 25227 19491 55588 02161 2390 72455 68515 13248 4713 32118 38877 95485 51051 57369 19 3832 45667 68001 98967 96723 2 255501 16774 16274 31786 82911 10 84880 35662 51895 12940 71398 72768                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 79869 18400 00000 00000<br>61558 31334 58634 29238<br>79869 18400 00000 00000<br>93335 73498 06081 18208 |
| 011110 EE11245115E5 %54EEEE584 4405858CC71                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 17<br>20<br>17<br>18                                                                                     |
| 4 E E E S S S S S S S S S S S S S S S S                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 46 23 4<br>46 23 4                                                                                       |
| 42 05298 34622 57059 50 03154 50989 99707 51 18589 30140 90757 95 42895 66616 82176 96 54915 73730 46875 155 56809 55578 12224 505 44702 84992 93771 558 56809 55578 12224 505 44702 84992 93771 558 54586 40832 84007 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 73022 30536 02816 789 7302 24140 90403 25600 99201 9 31322 57461 54785 15625 41 39545 12236 93847 65625 51 7789 9403 25600 00000 00000 188 89465 93147 85808 54784 377 78921 86295 71617 09568 2302 25673 00796 50878 90625 19784 19655 66031 35891 23979 32199 05755 81317 97268 37607 1 93428 13113 83406 67952 98816 2 25393 40290 69225 20544                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 31334 58634<br>99748 42259<br>99748 42259<br>40423 48861                                                 |
| 23.33.24.25.25.25.25.25.25.25.25.25.25.25.25.25.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 20<br>35<br>35<br>25                                                                                     |
| 8 5 5 5 5 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 23<br>6<br>15                                                                                            |

It follows from (4.6) that

$$\left| \frac{x_2}{X} - \frac{\log p_1}{\log p_2} \right| < \frac{2^{1/10}}{\log 2} \frac{1}{3.1 \ X^2} < \frac{1}{2 \ X^2},$$

hence .X,/X is a convergent of log p,/log p2, say .x2 = rk, X = qk. Since qk is at least the (k + 1)th Fibonacci number, and by XC 1.97 x lOI (from the examples at the end of Sect. 4.A), we obtain k d 92. The lemma now follows from (4.5) and (4.7). 1

To solve (4.1) we computed the continued fraction expansions and the convergents of logp,/logpz exactly, up to the index n such that q, ~ , < 1.97 x lOI < q,!. Lemma 4.2 guarantees that n 6 93. Doing so, we obtained the result,

THEOREM 4.3. (a) The diophantine inequality

$$|p_1^{x_1} - p_2^{x_2}| < \min(p_1^{x_1}, p_2^{x_2})^{\delta}$$
(4.8)

with p,, p2 primes such that p, <p: < 200, and

$$x_1, x_2 \in \mathbb{Z}, x_1 \ge 2, x_2 \ge 2, \text{ and either } \delta = \frac{1}{2}$$
  
or  $\delta = \frac{9}{10} \text{ and } \min(p_1^{x_1}, p_2^{x_2}) > 10^{15}$  (4.9)

has only the 77 solutions listed in Table II.

(b) The diophantine inequality (4.8) with p,, pz non-powers such that 2 <p, <p2 < 50 and conditions (4.9), has on1.v the 74 solutions listed in Table III.

In Tables II and III, the column "delta" gives the real number with 1~;' -p';21 = min(p.;l, ~;z)~~"~. Note that in Theorem 4.3 we do not demand (xi, x2) = 1. The numerous solutions of (4.8) with 6 = & and min(p.;', p?) < lOI can be found without much effort. The computations for the proof of the theorem took 35 sec. We computed approximations of log pi by writing it as a suitable linear combination of numbers of the form log( 1 + x) for small x, and evaluating log( 1 + X) by a Taylor series, taking care to avoid mistakes by rounding-off procedures. Thus we computed explicit rational numbers 8,, 0, with

$$\theta_1 < \log p_1 / \log p_2 < \theta_2 < \theta_1 + \varepsilon$$

for a small enough E. Then as far as the partial quotients of the continued fraction expansions of 8, and l32 coincide, they coincide with the partial quotients aj of log p, /logp,. It appeared to be sufficient to take E = lOPso. Note that Lemma 4.2. does not yield a decision if

$$a_{k+1} \le p_1^{q_k/10} \frac{1}{q_k} \frac{\log p_2}{2^{1/10}} < a_{k+1} + 2.$$

Since this gap is relatively small, this situation is unlikely to occur. We met only one such a coincidence, namely for p, = 15, p2 = 23. Here, log15/log23=[0;1,6,2,1,51,... 1, so that a,=51, r,=19, q4=22, and 1522"o & log 19/2 "'O = 51.4... E [Sl, 53). We have further /1 = 0.002714... < 0002771- = 2'/'015-22/'o so (4.3) holds. But (4.1) does not hold, since ldg(1522~2319)/10g(2319j=0.9008... . This example illustrates that (4.3) is weaker than (4.1). Therefore all found solutions of (4.3) have been checked for (4.1) as well.

#### 4.C. The Case t > 3

In this section we show how the L3-BRA can be used to reduce an upper bound for the solutions of (4.1) in the multi-dimensional case. This will enable us to find all solutions of (4.1) for given t >, 3, pl,..., pr and 6.

Let s, v be a solution of (4.1). Put xi = ord,(x/y) (i = l,..., t), and X=max , <, <, IxJ. Let C be an upper bound for X, for example, C = C, (cf. Theorem 4.1). Choose a positive constants y E Z, Co E R, and put

$$\theta_i = [\gamma C_0 \log p_i]$$
  $(i = 1,..., t).$  (4.10)

Consider the lattice Tc Z', generated by the column vectors of the matrix

$$A = \begin{pmatrix} \gamma & & & 0 \\ 0 & \ddots & & \\ \theta_1 & & \ddots & \theta_t \end{pmatrix}.$$

Put Ib=x,e, + ... +x,0,. Then

$$\mathbf{y} = A \begin{pmatrix} x_1 \\ \vdots \\ \vdots \\ x_t \end{pmatrix} = \begin{pmatrix} \gamma x_1 \\ \vdots \\ \gamma x_{t-1} \\ \lambda \end{pmatrix} \in \Gamma$$

With this notation we have the following useful lemma.

LEMMA 4.4. Suppose that for a solution of (4.1)

$$|\lambda| > \sum_{i=1}^{t} |x_i| \tag{4.11}$$

$$|x_i| < \log(2^{1-\delta}\gamma C_0 \left/ \left( |\lambda| - \sum_{i=1}^t |x_i| \right) \right) / (1-\delta) \log p_i. \tag{4.12}$$

COROLLARY 4.5. Let X0 he u positiw number such that

$$l(\Gamma) \geqslant (4t^2 + (t-1)\gamma^2)^{1/2} X_0. \tag{4.13}$$

Then (4.1) has no solutions with for i = l,..., t,

$$\log(2^{1-\delta}\gamma C_0/tX_0)/(1-\delta)\log p_i \le |x_i| \le X_0. \tag{4.14}$$

1 4.4. Put A = log(x/y) = XI= 1 x, log pi. Then Proof of Lemma

$$|\lambda - \gamma C_0 \Lambda| = \left| \sum_{i=1}^t x_i ( [\gamma C_0 \log p_i] - \gamma C_0 \log p_i ) \right| \le \sum_{i=1}^t |x_i|,$$

whence, by (4.11),

$$|A| \geqslant \left(|\lambda| - \sum_{i=1}^{t} |x_i|\right) / \gamma C_0 > 0.$$

By (4.2) we infer

$$x < 2 |A|^{-1/(1+\delta)} \le \left(2^{1-\delta} \gamma C_0 / \left(|\lambda| - \sum_{i=1}^{t} |x_i|\right)\right)^{1/(1-\delta)}.$$

Now (4.12) follows, since pj'gl 6 max(x, y) =x. 1

Proof of Corollary 4.5. By x # y we have y # 0. Suppose that Ix,/ d X0 for all i. Then

$$l(\Gamma)^2 \le |\mathbf{y}|^2 = \gamma^2 \sum_{i=1}^{t-1} x_i^2 + \lambda^2 \le (t-1) \gamma^2 X_0^2 + \lambda^2.$$

By (4.3) it follows that

$$\lambda^2 \geqslant l(\Gamma)^2 - (t-1) \gamma^2 X_0^2 \geqslant 4t^2 X_0^2$$

and we infer

$$|\lambda| - \sum_{i=1}^{t} |x_i| \ge 2tX_0 - tX_0 = tX_0.$$

Now apply Lemma 4.4, and the result follows at once. 1

We use the corollary to reduce the upper bound C for X as follows. Choose C,, somewhat larger than (tC)'. The parameter y is used to keep the "rounding-off error" lyCO log pi - oil relatively small. (If C,, is large, then this error is already so small compared to C, that it is safe to take y = 1.) The ei are integers, and are computed exactly. By the L3-BRA we can compute a lower bound for l(r) (cf. Lemma 3.1). We may expect that this bound is of size (det(T)) 'I', which is about ytC. Thus we may expect that (4.13) holds with X0= C. Otherwise we may try some larger C,. If (4.13) holds, then (4.14) gives bounds for Jxil, and thus for X, of size log(C,/C), which is of size log C. Hence the reduction of the upper bound is considerable indeed. Lemma 4.4 is more precise than its corollary, and therefore more suitable for reducing a small bound C.

We now proceed with an elaborate example. Let t = 6, p, ,..., p6 = 2 ,..., 13, and 6 = I. By the example at the end of Section 4.A, we know that X< C for C = 1.35 x 1036. We take C, = 10Z4', y = 1. The values of the Bi were computed exactly. We applied the L3-BRA to the corresponding lattice I-,, and found a reduced basis c, ,..., c6 with (c, 1 > 9.40 x 1039. So Lemma 3.1 yields

$$l(\Gamma_1) > 2^{-5/2} \times 9.40 \times 10^{39} > 1.66 \times 10^{39}$$
.

This is larger than ,,/% C= 1.64... x 1037, so (4.13) holds with X0 = C. Hence, by Corollary 4.5,

$$X < \log(2^{1/2} \times 10^{240}/6 \times 1.35 \times 10^{36})/\frac{1}{2} \log 2 < 1350.4,$$

so X< 1350. Next we choose Co = 1032, y = 1, and C = 1350. The reduced basis of the corresponding lattice T2 was computed, and we found (c, 1 > 2.71 x 105. Hence I( r,) > 4.79 x 104, which is larger than ,,/% C = 1.64... x 104. So (4.13) holds for X0 = C, and Corollary 4.5 yields

$$|x_1| \le 187,$$
  $|x_2| \le 118,$   $|x_3| \le 80,$   $|x_4| \le 66,$   $|x_5| \le 54,$   $|x_6| \le 50.$  (4.15)

Next we choose Co = 1012, y = 104. We use Lemma 4.4 as follows. If IA1 > lo6 then (4.11) holds by (4.15) and (4.12) yields

$$|x_1| \le 67,$$
  $|x_2| \le 42,$   $|x_3| \le 29,$   $|x_4| \le 24,$   $|x_5| \le 19,$   $|x_6| \le 18.$  (4.16)

All vectors in r3 satisfying (4.15) and IL1 < lo6 can be computed with the algorithm of Fincke and Pohst [7] (we omit the details of the computations). We found that there exist only two such vectors, but they do not correspond to solutions of (4.1). Hence all solutions of (4.1) satisfy (4.16). Next we choose C, = lo\*, 7 = 104. If /iI > 5 x lo', then (4.12) yields

$$|x_1| \le 42,$$
  $|x_2| \le 27,$   $|x_3| \le 18,$   $|x_4| \le 15,$   $|x_5| \le 12,$   $|x_6| \le 11.$  (4.17)

TABLE IV (Theorem 4.6)

| -1       | -11     | -1        | 0       | 6       | 0       |                | 17 71561       |      |                | 17 71470       |    | 91           |
|----------|---------|-----------|---------|---------|---------|----------------|----------------|------|----------------|----------------|----|--------------|
| 0        | 4       | 5         | I       | -6      | 0       |                | 17 71875       |      |                | 17 71561       |    | 314          |
| 21       | -2      | -2        | -1-3    |         | 0       | 20             | 97152          |      |                | 20 96325       |    | 827          |
| 1        | 13      | -1        | -3      | -1      | -2      |                | 31 88646       |      | 31             | 88185          |    | 461          |
| 19       | 0       | 0         | -8      | 1       | 0       | 51             | 67168          |      |                | 57 64801       |    | 2367         |
| 6        | 2       | -I        | 1-6     |         | 3       | 88             | 58304          |      | 88             | 57805          |    | 499          |
| -2       | 15      | -1        | -2      | -4      | 0       | 143            | 48907          |      |                | 143 48180      |    | 727          |
| 11       | -15     | 0         | 2       | I       | 1       | 143            | 50336          |      |                | 143 48907      |    | 1429         |
| 1        | 8       | -1        | -8      | 0       | 3       | 288            | 29034          |      | 288            | 24005          |    | 5029         |
| -22      | 5       | 1         | -I      | 1       | 3       | 293            | 62905          |      | 293            | 60128          |    | 2777         |
| 13       | 1       | 3         | -1      | I       | -6      | 337            | 92000          |      | 337            | 87663          |    | 4337         |
| 1        | 2       | 9         | -4      | -4      | 0       | 351            | 56250          |      | 351            | 53041          |    | 3209         |
| 3        | 3       | 0         | 4       | 2       | -7      | 627            | 52536          |      | 627            | 48517          |    | 4019         |
| -26      | 10      |           | 530     |         |         | 671            | 10351          |      | 671            | 08864          |    | 1487         |
| 3        | -13     | 10        | -2      | 0       | 0       | 781            | 25000          |      | 781            | 21827          |    | 3173         |
| 8        | -2      | -10       | 4       | 1       | 1       | 878            | 95808          |      | 878            | 90625          |    | 5183         |
| 25       | 1       | -4        | o-5     |         | 0       | 1006           | 63296          |      | 1006           | 56875          |    | 6421         |
| -6       | 1       | -2        | -6      | 0       | 7       | 1882           | 45551          |      | 1882           | 38400          |    | 7151         |
| 8        | -13     | 0         | 3-2     |         | 3       | 1929           | 14176          |      | 1929           | 13083          |    | 1093         |
| 1        | -13     | -3        | 7       | 2       | 0       | 1992           | 97406          |      | 1992           | 90375          |    | 7031         |
| -4<br>-4 | -I<br>2 | -4<br>-II | l-4     |         | I       | 4392<br>7812   | 39619<br>58401 |      | 4392<br>7812   | 3OOKI<br>5oooO |    | 9619<br>8401 |
|          |         |           | 2       | 6       | 0       |                |                |      |                |                |    | 37727        |
| 16<br>-8 | -3<br>8 | 5<br>0    | 1<br>-8 | -1<br>3 | -6<br>2 | 14336<br>14758 | 00000<br>24779 |      | 14335<br>14757 | 62273<br>89056 |    | 35723        |
| -5       | -2      | -5        | 11      | 0       | -3      | 19773          | 26743          |      | 19773          | oooo0          |    | 26743        |
| -25      | I       | 1         | o-2     |         | 5       | 40600          | 88955          |      | 40600          | 86272          |    | 2683         |
| 2        | 0       | 13        | -9      | -2      | 0       | 48828          | 12500          |      | 48827          | 86447          |    | 26053        |
| -<br>14  | 19      | -2        | -4      | 1       | -1      | 1 27848        | 76137          |      | 1 27848        | 44800          |    | 31337        |
| -24      | -1      | -2        | 12-l    |         | 0       | 1 38412        | 87201          |      | 1 38412        | 03200          |    | 84001        |
| -5       | 5       | 10        | 0       | 1       | -8      | 2 61035        | 15625          |      | 2 61033        | 83072          | I  | 32553        |
| 2        | -4      | -9        | 3       | 7       | -2      | 2 67363        | 98612          |      | 2 67363        | 28125          |    | 70487        |
| 18       | 7       | 0         | -13     | 0       | 2       | 9 68892        | 08832          |      | 9 68890        | 10407          |    | 1 98425      |
| 7        | -5      | 3         | -9-3    |         | 8       | 1305<br>16915  | 36COO          | 1305 | 16881          | 72831          | 33 | 63169        |
| -<br>10  | 10      | -6        | 5       | -6      | 4       | 2834<br>49801  | 04623          | 2834 | 49760          | 00000          | 41 | 04623        |
|          |         |           |         |         |         |                |                |      |                |                |    |              |

There are 143 vectors in r4 satisfying (4.16) and 121 < 5 x 105. Of them, 2 correspond to solutions of (4.1), namely the vectors with

$$(x_1,...,x_6) = (7,-5,3,-9,-3,8),$$
  $\lambda = 257674,$   
 $(x_1,...,x_6) = (-10,10,-6,5,-6,4),$   $\lambda = 144817.$ 

Both also satisfy (4.17). Hence all solutions of (4.1) satisfy (4.17).

At this point it seems inefficient to choose appropriate parameters Co, y to repeat the procedure with. But the bounds of (4.17) are small enough to admit enumeration. Doing so, we found 605 solutions of (4.1). We cannot list them all here. Instead we give the following result, from which the reader should be able to find all solutions without much effort.

THEOREM 4.6. The diophantine inequality

$$0 < x - y < y^{1/2}$$

in x, yES={2."... 13"?xi~Z2, xi20 (i= l,..., 6)) with (x,y)= 1 has exactly 605 solutions. Among those, 571 satisfy

$$\operatorname{ord}_{2}(xy) \leq 19$$
,  $\operatorname{ord}_{3}(xy) \leq 12$ ,  $\operatorname{ord}_{5}(xy) \leq 8$ ,  
 $\operatorname{ord}_{7}(xy) \leq 7$ ,  $\operatorname{ord}_{11}(xy) \leq 5$ ,  $\operatorname{ord}_{13}(xy) \leq 5$ .

The remaining 34 solutions are listed in Table IV.

The computation of the reduced basis of rI took 113 set, where we applied the L3-BRA as we described it in Section 3, in 12 steps. The direct search for the solutions of (4.17) took 228 sec. The remaining computations (computation of the log pi up to 250 decimal digits, of the reduced basis of r2, and of the short vectors in r3 and r,) took 8 sec. Hence in total we used 349 sec. The numerical details can be obtained from the author.

## 5. A DIOPHANTINE EQUATION

Let p1 < ... <pr be prime numbers, where t > 3, and let S be the set of all positive rational integers composed of those primes only. In this section we study the exponential diophantine equation

$$x + y = z \tag{5.1}$$

in x, y, z E S. Without loss of generality we may assume that x, y, z are relatively prime. For any a E S we define

$$m(a) = \max_{1 \le i \le t} \operatorname{ord}_{p_i}(a)$$

It was proved by Mahler that m(xyz) is bounded for the solutions of (5.1). An explicit bound can be computed (cf. Shorey and Tijdeman [ 18, Corollary 1.21). We do so in Section 5.A. In Section 5.B we introduce multi-dimensional p-adic approximation lattices, and in Sections 5.C and 5.D we show how to reduce the found upper bound, and to solve (5.1) completely, in the cases t = 3 and t 3 4, respectively. We conclude with some remarks on a conjecture of Oesterlt and Masser, which is related to Eq. (5.1) in Section 5.E.

## 5.A. Upper Bounds

THEOREM 5.1. In the above notation, put

$$s = [2t/3], \qquad P = p_1 \cdots p_t,$$

$$V_i = \max(e, \log p_i) \qquad (i = 1, ..., t), \ \Omega = V_{t-s+1} \cdots V_t,$$

$$G_2 = 2, \qquad G_3 = 6, \qquad G_{p_i} = p_i - 1 \quad \text{if } p_i \geqslant 5, \qquad G = \max_{1 \leqslant i \leqslant t} G_{p_i} / \log p_i,$$

$$C_6 = 2^{9s + 26} s^{s+4} \Omega \log(eV_{t-1}).$$

Choose p, K with 2/(s + 1) < p 6 2, 0 < K < p/2, and put

$$\varepsilon = (\mu - \kappa)/(1 + \kappa)(1 + \mu)(s + 1),$$

$$k = \max\{(16s)^{(1 + 1/\kappa)(s + 1)}, (8/\varepsilon)^{(1 + \mu)(s + 1)}, 16^{1/\varepsilon}\},$$

$$C_7 = 4(s + 1)^{(s + 1)} k^{(1 + \mu)} G\Omega, \qquad C_8 = 4(C_6 + C_7 \log(P/p_1))/\log p_1,$$

$$C_9 = C_8(\log C_8)^2, \qquad C_{10} = \max(C_9, C_7(\log C_9)^2).$$

Then all solutions of (5.1) satisfy m(xyz) < Cl,,.

ProoJ If we consider instead of (5.1) the equivalent equation

$$x \pm y = z, (5.2)$$

then we may assume that xy has at most s prime divisors. Suppose that m(xy) < 7. Then

$$p_1^{m(z)} \le z \le 2 \max(x, y) \le 2(P/p_1)^7$$

hence

$$m(z) \leqslant \log(2(P/p_1)^7)/\log p_1,$$

and it follows that m(xyz) < C,,. Now let m(xy) 2 8, and suppose m(z) > 2. Then for some p =pi,

$$m(z) = \operatorname{ord}_{p}(z) = \operatorname{ord}_{p}(\pm x/y - 1) = \operatorname{ord}_{p}(\log_{p}(x/y)).$$

Put  $x/y = p_{i_1}^{x_{i_1}} \cdots p_{i_s}^{x_{i_s}}$ . Then  $m(xy) = \max(|x_{i_1}|,...,|x_{i_s}|)$ . On applying Lemma 2.2 we obtain

$$m(z) \leqslant C_7(\log m(xy))^2. \tag{5.3}$$

Obviously (5.3) is also true if m(z) < 2. If in (5.2) the plus sign holds, then

$$(P/p_1)^{m(z)} \geqslant z > \max(x, y) \geqslant p_1^{m(xy)}.$$

By (5.3) it then follows that

$$m(xy) < C_7 \frac{\log(P/p_1)}{\log p_1} (\log m(xy))^2.$$
 (5.4)

If in (5.2) the minus sign holds, then we apply Lemma 2.1 as follows. Suppose that

$$m(xy) \log p_1 \ge (C_6 + C_7 \log(P/p_1))(\log m(xy))^2.$$
 (5.5)

Then it follows that

$$C_7(\log m(xy))^2 \log(P/p_1) \le m(xy) \log p_1 - \log 2$$
.

Note that by (5.3)

$$\left| \frac{y}{x} - 1 \right| = \frac{z}{x} = \frac{z}{\max(x, y)} \le \frac{(P/p_1)^{m(z)}}{p_1^{m(xy)}} \le \frac{(P/p_1)^{C_1(\log m(xy))^2}}{p_1^{m(xy)}},$$

so that  $|y/x-1| \leq \frac{1}{2}$ . Hence

$$|\log(y/x)| \le 2 \log 2 \left| \frac{y}{x} - 1 \right| \le 2 \log 2 \frac{(P/p_1)^{C_7(\log m(xy))^2}}{p_1^{m(xy)}}.$$

On the other hand, Lemma 2.1 yields

$$|\log(y/x)| > \exp\{-C_6(\log m(xy) + \log(eV_s))\}.$$

Thus we obtain

$$m(xy) \log p_1 < C_7 (\log m(xy))^2 \log(P/p_1) + \log(2 \log 2) + C_6 (\log m(xy) + \log(eV_t)).$$

Obviously,

$$C_6(\log m(xy))^2 > \log(2\log 2) + C_6(\log m(xy) + \log(eV_t)),$$

and we have a contradiction with (5.5). So from (5.4) or from the negation of (5.5 ) we infer

$$m(xy) < \frac{1}{4}C_8(\log m(xy))^2,$$

and from Lemma 2.3 we obtain rn(-~y) < C,. Now the result follows from (5.3). I

EXAMPLES. With t = 3, p, = 2, pz = 3, p3 = 5 we find a minimal value for k i+lc on taking p= 1, K-A, namely k'+jf=2'08. Then C,,<6.75 x 104'. With t=6, p ,,..., pb=2 ,..., 13 we take p=l, ti=+, and we find c 10 <337x 107'. .

# 5.B. Approximation Lattices

In [23] the concept of (2-dimensional) approximation lattices of a p-adic number was introduced. In this subsection we generalize this notion to multi-dimensional approximation lattices of a linear form of p-adic numbers. We confine ourselves to the particular lattices that we use for solving Eq. (5.2), and indicate how a basis of such a lattice can be computed explicitly.

Let p be any of the primes p, ,..., pt. We may assume that p [ ~JY Rename the other primes as po,...,p,~2, such that ord,(log,(p,)) is mmimal. For i = l,..., t-2 and mEN, put

$$\theta_i = -\log_p(p_i)/\log_p(p_0) = \sum_{l=1}^{\infty} u_{i,l} p^l, \qquad \theta_i^{(m)} = \sum_{l=1}^{m-1} u_{i,l} p^l,$$

where u,,, E (0, l,..., p - 13. Then 0, is a p-adic integer by the choice of po, and 6!"' is the unique rational integer satisfying ord,((!Ij - Sj")) > m and 0 d 0:') <pm. The Ojmr can be computed for the desired m by using the Taylor series for the p-adic logarithm,

$$\log_p(\chi) = \frac{1}{k} \log_p(1 + (\chi^k - 1)) = \frac{1}{k} \sum_{l=1}^{\infty} (-1)^{l+1} (\chi^k - 1)^l / l,$$

where k is the smallest positive integer such that ord,(Xk - 1) 2 1. Consider the lattice r, c Zr-' generated by the column vectors b ,,..., b,\_\*, b, of the matrix

$$\begin{pmatrix} 1 & & 0 \\ 0 & \ddots & \\ \theta_1^{(m)} & \cdots & \theta_{t-2}^{(m)} & p^m \end{pmatrix}.$$

Put m, = ord,(log,(p,)). Then

$$\Gamma_{m} = \left\{ (x_{1}, ..., x_{t-2}, x_{0}) \in \mathbb{Z}^{t-1} : |x_{1}\theta_{1} + \dots + x_{t-2}\theta_{t-2} - x_{0}|_{p} \leqslant p^{-m} \right\}$$

$$= \left\{ (x_{1}, ..., x_{t-2}, x_{0}) \in \mathbb{Z}^{t-1} : |\log_{p}(p_{0}^{x_{0}} \cdots p_{t-2}^{x_{t-2}})|_{p} \leqslant p^{-(m+m_{0})} \right\}.$$

We call such a lattice an approximation lattice of the p-adic linear form x, 8, + . . . + X, \_ 2 6, ~ 2. For t = 3 we have exactly the approximation lattice of 0, in the sense of [23]. (Note that there is a different matrix notation there). Further, consider also the set

$$\Gamma_m^* = \{(x_1, ..., x_{t-2}, x_0) \in \mathbb{Z}^{t-1} : |p_0^{x_0} \cdots p_{t-2}^{x_{t-2}} \pm 1|_p \leqslant p^{-(m+m_0)}\}.$$

It is clear that rz is a sublattice of r,,,. In general, the two are not equal, since (x ,,..., x,+~, x0) E r,,, only implies p\$. . . p::; = i (mod pm +"'O) for some (p - 1)th root of unity 5, not necessarily + 1. (Recall that log,([) = 0 if and only if [ is a root of unity). For p = 2, 3 the only roots of unity in Q, are +I, so then rz=r,,,.

For p > 3 we show how a basis b:,..., b:- \*, b,\* of rz can be computed from a known basis b, ,..., b, ~ 2, b, of r,,,. Let < be a primitive (p - 1)th root of unity in Qep. For any x = (x, ,..., x, ~ 2, x0) E r, we define k(x) E: Z by

$$p_0^{x_0} \cdots p_{t-2}^{x_{t-2}} \equiv \zeta^{k(\mathbf{x})} \pmod{p^{m+m_0}}, \qquad 0 \le k(\mathbf{x}) \le p-2.$$

Then k( x ) is (mod( p - 1)) a linear function on r,, and x E f 2 if and only if \$(p - 1) ( k(x). Put

$$k = \gcd(k(\mathbf{b}_0), ..., k(\mathbf{b}_{t-2})),$$

and compute (by the euclidean algorithm) a basis b;,..., b;- 2r bb of r, such that k(bb) = k. Put for i = l,..., t - 2,

$$\gamma_i \equiv k(\mathbf{b}_i')/k \pmod{(p-1)/2}, \qquad |\gamma_i| \leqslant (p-1)/4,$$

$$\mathbf{b}_i^* = \mathbf{b}_i' - \gamma_i \mathbf{b}_0'.$$

Then k(bT) z k(bj) - yik(bb) = 0 (mod(p - 1)/2) (i = l,..., t - 2). Put

$$\gamma_0 = \text{lcm}(k, (p-1)/2)/k,$$

which is the smallest positive integer such that y,k = 0 (mod(p - 1)/2). Every x E r, can be written as

$$\mathbf{x} = y_1 \mathbf{b}_1^* + \dots + y_{t-2} \mathbf{b}_{t-2}^* + y_0 \mathbf{b}_0', \quad y_i \in \mathbb{Z},$$

since bf ,..., b:\_ 2, bb is a basis of I-,,,. Now,

$$k(\mathbf{x}) \equiv y_0 k \pmod{(p-1)/2}.$$

So x E fz if and only if 'J(, ( yo, Hence put

$$\mathbf{b}_0^* = \gamma_0 \mathbf{b}_0',$$

then it follows that b:,..., bT\_ 2, b,\* is a basis of r,\$ In practice it may occur that p0 can be chosen such that it is a primitive root (modp). Then choose i 5 p0 (mod p), and it follows from k(b,) = 1 that b: = b, (i = O,..., t - 2). If pi sp; (mod p), then

$$\gamma_i \equiv \alpha_i + \theta_i^{(m)} \equiv \alpha_i + \sum_{l=0}^{m-1} u_{i,l} \pmod{(p-1)/2}$$
 $(i = 1, ..., t-2),$ 
 $(i = 1, ..., t-2),$ 
 $(i = 1, ..., t-2),$ 

So in this special case it is simple to find a basis of L',\$

For any solution x, y, z of (5.2) put x/y =p\$ . . p;'~:;, and consider the point x = (x, ,..., xrM2, xO)e Z'- '. Suppose that ord,(z)82. Then

$$\operatorname{ord}_{p}(z) = \operatorname{ord}_{p}(x/y \pm 1) = \operatorname{ord}_{p}(\log_{p}(x/y))$$
$$= \operatorname{ord}_{p}(x_{1}\theta_{1} + \dots + x_{t-2}\theta_{t-2} - x_{0}) + m_{0}$$

Hence x E rz for m < ord,(z) - m,. With this notation we have the following useful lemma:

LEMMA 5.2. Let me N and X,>O be constants such that

$$l(\Gamma_m^*) > (t-1)^{1/2} X_0.$$
 (5.6)

Then (5.2) has no solutions x, y, z with

$$m + m_0 \leqslant \operatorname{ord}_p(z) \leqslant m(xyz) \leqslant X_0.$$
 (5.7)

ProoJ Suppose (5.7) holds. By ord,(z) B m + m, we have x E I% x # 0. Further, ixil < m(xyz) < X0 (i = O,..., t - 2). Hence

$$|l(\Gamma_m^*)^2 \le |\mathbf{x}|^2 = \sum_{i=0}^{t-2} x_i^2 \le (t-1) X_0^2$$

which contradicts (5.6). 1

Suppose that we know that m(xyz) < X0. We may expect that l(rz) is of size (det(rz))"''-\*', which is about p \*A- ' ), Thus we may expect that it will suffice to take m somewhat larger than (t - 1) log(m X,)/log p. If (5.6) does not hold then, we may try some larger m. If (5.6) holds, then (5.7) yields ord,(z) <m + mo. We repeat this procedure for p =p, ,..., p,. Since (5.2) is invariant under permutation of x, y, z we find a new upper bound for m(xyz), which is of size m N log X0.

#### 5.C. The Case t = 3

We illustrate the use of the p-adic analogue of the one-dimensional continued fraction algorithm by solving the equation

$$x \pm y = wz, \tag{5.8}$$

wherex,y,zE(pk:p=2,3,5,kEiZ,k~0},andwEZ, lw1<106,(w,z)=1. Put X = maxp = 2,3,5 ord,(xyz). The example at the end of Section 5.A shows that in the case 1 WI = 1 we have. X-C 6.75 x 104'. It can be checked without difficulties that the effect of the w with IwJ d lo6 can be neglected, so that for the solutions of (5.8) also X < 6.75 x 104' holds. Put for p = 2, 3, or 5,

$$x/y = p_0^{x_0} p_1^{x_1}, \qquad z = p^u,$$

such that

$$\theta = -\log_p p_1/\log_p p_0$$

is a p-adic integer. Then define the lattices r,,, and rz as in Section 5.B, so r,,, is generated by

$$\mathbf{b}_1 = \begin{pmatrix} 1 \\ \theta^{(m)} \end{pmatrix}, \qquad \mathbf{b}_0 = \begin{pmatrix} 0 \\ p^m \end{pmatrix}.$$

For p = 2, 3, we have r; = r,, and for p = 5 a basis of r;? is

$$\mathbf{b}_1^* = \mathbf{b}_1 - \gamma \mathbf{b}_0, \qquad \mathbf{b}_0^* = 2\mathbf{b}_0,$$

where y = 0 if t? (m) is odd, y = 1 if 8 'm) is even. Using the algorithm of [23, Sect. 31, we can compute a basis c, , c2 of rz that is reduced in the sense that

$$\mathbf{c}_1 = \begin{pmatrix} c_{1,1} \\ c_{1,2} \end{pmatrix}$$

has minimal norm @(c,)=max(lc,,,l, Jc~.~/) in r:\(O). We choose p, po, p,, and m as in the foliowing table, where m is chosen so that pm is somewhat larger than (6.75 x 1041)':

| P | p. | pi | m. | m   | y | O(q)> | u<  | w          | 1x01 d | 1x11 G |
|---|----|----|----|-----|---|-------|-----|------------|--------|--------|
| 2 | 3  | 5  | 2  | 297 |   | 2 148 | 298 | 1O6x2298   | 222    | 152    |
| 3 | 2  | 5  | 1  | 189 |   | 3 94  | 189 | lo6 x 3'89 | 354    | 152    |
| 5 | 2  | 3  | 1  | 135 | 0 | 567   | 135 | lo6 x 513s | 370    | 233    |

We give the values of eCrn) in Table V, and the reduced bases of the rz in Table VI. From this table we find the lower bounds for @(c,) given above.

TABLE V (Section 5C)

TABLE VI (Section 5C)

| p=2                                                           | p = 2(base-2 notation)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                                                               | 11100 01010 01010 10101 01010 10101 01010 01101 01001 01010 01101 01001 01010 01010 01010 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 0001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 01001 0               |
| = 1<br>0                                                      | 00011 00000 00111 01001<br>00110 11111 11110 10100                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| _                                                             | 01101 10111 10101 01111 10111<br>00101 01011 10000 00111 01100                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\mathbf{p}_2 =$                                              | $ \begin{pmatrix} 0.1010 & 0.1100 & 0.0000 & 0.0000 & 0.0000 & 0.1110 & 0.1100 & 0.1100 & 0.1001 & 0.1001 & 0.1100 & 0.0000 & 0.1110 & 0.1010 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 & 0.1110 $ |
| p=3                                                           | p=3 (base-3 notation)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| $\mathbf{b}_1 = 0$                                            | ( 1110 00102 10211 22010 20100 10022 10001 20220 12202 01102 11202 11110 20112 22101 20022 22112 10020 10022 12000 )                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| <b>b</b> <sub>2</sub> =                                       | 12000 20022<br>00221 22120                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| $\dot{i} = d$                                                 | p=5 (base-5 notation) $f=13000000000000000000000000000000000000$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ا<br><u>د</u>                                                 | $\mathbf{b}_1 = (-140\ 01221\ 40144\ 10323\ 41221\ 10113\ 13410\ 44144\ 41032\ 21131\ 43034\ 40322\ 11323\ 43022)$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| $\mathbf{b}_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ | $\left(\begin{array}{cccccccccccccccccccccccccccccccccccc$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                                                               |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

They are all larger than 6.75 x 10"'. Hence for the solutions of (5.8) we have u <m + m,, and Iu'I z 6 W, as shown in the table above. We now find the new upper bounds for IxOI, lx,/ as follows. If in (5.8) the minus sign holds, then, on supposing that min(x, y) > W"19, we infer

$$|x - y| = |w| z \le W < \min(x, y)^{9/10}$$
.

By Theorem 4.3a and Table II, the inequality Ix - yl < min(x, Y)~"' has no solutions with min(x, y) > W, since W> 10'". Hence min(x, v) < W10i9, and we infer

$$\max(x, y) \le \min(x, y) + |w| \ z \le W^{10/9} + W.$$

If in (5.8) the plus sign holds, this inequality follows at once. So now the bounds for 1x01, lx11 follow from

$$|x_i| \log p_i \leqslant \log \max(x, y) \leqslant \log(W^{10/9} + W).$$

We repeat the procedure with m as in the following table:

P m Y @(Cl)> UG W 1x01 6 I-~'1 6 2 17 260 18 106x2'\* 31 21 3 13 531 13 106x 3" 49 21 5 8 1 818 8 lo6 x 58 49 31

The numbers are now so small that the computations can be performed by hand. For example, for p = 5 the lattice f,\* is generated by

$$\mathbf{b}_{1}^{*} = \begin{pmatrix} 1 \\ -358107 \end{pmatrix}, \quad \mathbf{b}_{0}^{*} = \begin{pmatrix} 0 \\ 781250 \end{pmatrix},$$

and a reduced basis is

$$\mathbf{c}_1 = \begin{pmatrix} -24 \\ 818 \end{pmatrix}, \qquad \mathbf{c}_2 = \begin{pmatrix} 949 \\ 207 \end{pmatrix}.$$

Now, in all three cases, W"" < 1015. On supposing min(x, y) > 1015 we infer

$$|x - y| = |w| z \le W < 10^{15 \times 9/10} < \min(x, y)^{9/10}.$$

By Theorem 4.3a and Table II we see that the inequality Ix - yl < min(x, Y)~"' has only two solutions: (x, y) = (265, 5\*\*), (284, 353). However, both have Ix -yl > 10" x9'\*o. So we infer min(x, y) < 1015, hence by max(x, y) d 1015 + W we obtain the bounds for 1x01, (~'1 as given above.

TABLE VII (Theorem 5.3)

p=2,p,=3,p,=5

TABLE VII (Theorem S.3)pCon~inud

| 391              | 3      |    | 3125            |         | 3                 | I        |
|------------------|--------|----|-----------------|---------|-------------------|----------|
| 421              | 3      |    | 3125            |         | 243               | 5        |
| 619              | 5      |    | 125             |         | 19683             | 9        |
| 817              | 3      | -1 | 25              |         | 6561              | 8        |
| I357             | 5      | -1 | 15625           |         | 59049             | 10       |
| 2449             | 5      | 1  | 78125           |         | 243               | 5        |
| 2461             | 3      |    |                 |         | 19683             | 9        |
| 2851             | 3      |    | 3125            | 5       | 19683             | 9        |
| 3689             | 4      |    | 25              | 2       | 59049             | IO       |
| 4147             | 7      | -I | 625             | 4       | 531441            | I2       |
| 4883             | 4      |    | 78125           |         | 3                 | I        |
| 6113             | 4      |    | 78125           |         | 19683             | 9        |
| 6533             | 8      |    | 78125           |         | 1594323           | 13       |
| 7303             | 3      |    | 625             | 4       | 59049             | IO       |
| 7381             | 3      | -I |                 | 0       | 59049             | 10       |
| 8801             | 4      | -I | 390625          |         | 531441            | 12       |
| 9769             | 3      |    | 78125           |         | 27                | 3        |
| 10039            | 3      |    | 78125           |         | 2187              | I        |
| 11267            | 4      |    | 3125            |         | 177147            | 11       |
| 15259            | 7      |    | 1953125         | 9       | 27                | 3        |
| 22159            | 3      |    | 125             |         | 177147            | II       |
| 31909            | 3      |    | 78125           |         | 177147            | 11       |
| 33215            | 4      | -I |                 |         | 531441            | 12       |
| 64477            | 3      |    | 15625           |         | 531441            | 12       |
| 66427            | 3      |    | 25              |         | 531441            | 12       |
| 66571            | 5      |    | 1953125         |         | 177147            | II       |
| 99653            | 4      |    | 125             |         | 1594323           | 13       |
| 122207           | 4      |    | 1953125         | 9       | 2187              | 1        |
| 149467           | 5      |    | 25              | 2       | 4782969           | 14       |
| 199291           | 3      |    |                 |         | 1594323           | 13       |
| 199681<br>244141 | 3<br>3 |    | 3125<br>1953125 |         | 1594323<br>3      | 13<br>1  |
| 244171           | 3      |    | 1953125         |         |                   |          |
| 24660            | 3      |    | 1953125         |         | 243<br>19683      | 5<br>9   |
| 297959           | 4      | -1 | I5625           |         | 4782969           | 14       |
| 443431           | 3      |    | 1953125         |         | 1594323           | 13       |
| 448501           | 5      |    | 3125            |         | 14348907          | 15       |
| 549043           | 3      |    | 390625          | 8       | 4782969           |          |
| 597793           | 3      |    | 625             | 4       | 4782969           | 14<br>14 |
| 597871           | 3      | -I |                 | 0       | 4782969           | 14       |
|                  |        |    |                 |         |                   |          |
| 672605<br>763247 | 6<br>6 |    | 48828125        | 0<br>11 | 43046721<br>19683 | 16<br>9  |
| 896807           | 4      |    |                 |         | 14348907          | 15       |
|                  |        |    |                 |         |                   |          |

TABLE VII (Theorem 5.3+Continued

| 14<br>10<br>9765625<br>-1<br>4<br>-<br>120361<br>16384<br>1953125<br>-1<br>3<br>-72319<br>9<br>512<br>9<br>4<br>-1<br>3<br>-<br>14467<br>16<br>8<br>390625<br>12<br>-1<br>3<br>- 427<br>4096<br>6<br>15625<br>4<br>7<br>128<br>5<br>3125<br>-1<br>-37<br>2<br>4<br>4<br>625<br>-1<br>3<br>-23<br>3<br>1<br>2<br>2<br>25<br>1<br>1<br>c<br>5<br>32<br>1<br>-1<br>3<br>1<br>6<br>3<br>64<br>3<br>12;<br>1<br>7<br>11<br>2048<br>4<br>625<br>1<br>5<br>11<br>9<br>512<br>1<br>1<br>3<br>19<br>10<br>1024<br>25<br>-1<br>3<br>37<br>3<br>4<br>8<br>15625<br>1<br>193<br>15<br>32768<br>125<br>-1<br>4<br>403<br>14<br>1<br>3<br>16384<br>5<br>607<br>17<br>131072<br>78125<br>-1<br>3<br>1961<br>3<br>16<br>65536<br>3125<br>1<br>2543<br>8<br>256<br>78125<br>1<br>3<br>2903<br>19<br>524288<br>25<br>1<br>4<br>6473<br>18<br>262144<br>1<br>-1<br>3<br>9709<br>23<br>1<br>5<br>-1<br>6<br>11507<br>8388608<br>13<br>8192<br>8<br>390625<br>1<br>3<br>14771<br>22<br>-1<br>5<br>4194304<br>8<br>390625<br>15653<br>10<br>1024<br>11<br>48828125<br>1<br>7<br>22327<br>4<br>18<br>262144<br>9<br>1953125<br>1<br>27349<br>20<br>1048576<br>4<br>625<br>-1<br>3<br>38813<br>0<br>1<br>9<br>3<br>1953125<br>1<br>72338<br>21<br>2097152<br>6<br>15625<br>1<br>3<br>78251<br>5<br>32<br>10<br>9765625<br>1<br>3<br>361691<br>24<br>16717216<br>3<br>125<br>1<br>3<br>621383<br>23<br>8388608<br>10<br>9765625<br>1<br>3<br>672379<br>26<br>67108864<br>7<br>78125<br>1<br>4<br>829469<br>p=5,po=2,p,=3<br>12<br>4096<br>16<br>43046721<br>-1<br>3<br>-344341<br>5<br>32<br>15<br>14348907<br>-1<br>3<br>-114791<br>7<br>128<br>1<br>3<br>-1<br>3<br>1<br>6<br>64<br>8<br>6561<br>1<br>3<br>53<br>14<br>16384<br>2<br>9<br>-1<br>3<br>131<br>13<br>8192<br>9<br>19683<br>1<br>3<br>223<br>20<br>1048576<br>10<br>59049<br>1<br>3<br>8861<br>21<br>2097 152<br>3<br>27<br>-1<br>3<br>16777 |  | p=3,po=2,p,=5 |  |  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--|---------------|--|--|
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |  |               |  |  |

Those bounds are small enough to admit enumeration of the remaining cases. Thus we obtain the following result.

THEOREM 5.3. The diophantine equation

$$x \pm y = wz$$

where x = p\$, y = p ;I, = = p", (P, po, P[) = (2, 3, 5), (3,2, 5), or (5,2,3), -x0, x, , u are nonnegative integers, M' E L, 1 w( < 106, and p l w has exactly 29 1 solutions for p = 2, 412 solutions .for p = 3, and 570 solutions for p = 5. In Table VII all solutions with u > 3 are given.

The computer calculations for the proof of this theorem took 3 sec.

### 5.D. The Case t 3 4

In this section we present an elaborate example of the use of the L3-BRA for solving an equation of type (5.2) in the multi-dimensional case. Let S be the set of positive integers composed of the primes 2, 3, 5, 7, 11, 13 only. In the example at the end of Section 5.A. we have seen that the solutions x, y, ZE S of (5.2) satisfy m(xyz)< 3.37 x 1073. We show how to reduce this bound, and thus we are able to find all solutions. With the notation of Section 5.B we choose the following -parameters:

P PO PI Pz P3 P.% m. m 70 YI Y1 Y3 Y4 2 3 5 7 11 13 2 1320 3 2 5 7 11 13 1 840 5 2 3 7 11 13 1 600 2 1 0 0 1 7 3 2 5 11 13 1 480 3 0 O-l 1 11 2 3 5 7 13 1 360 5 -2 -1 2 0 13 2 3 5 7 11 1 360 6 3 1 -2 1

We computed the six values of the 0j"' (i= 1, 2, 3,4), and the reduced bases of the six lattices r,\$,. Thus we obtained

> P l(r, \*)> lc,l/4> ord,(xyz)d 2 6.34 x 107' 1321 3 2.50 x 1O79 840 5 2.02 x 1os3 600 7 2.39 x 1oso 480 11 2.28 x 1O74 360 13 4.23 x 107' 360

These lower bounds for  $l(\Gamma_m^*)$  are all larger than  $\sqrt{5} \times 3.37 \times 10^{73}$ . So we may apply Lemma 5.2 with  $X_0 = 3.37 \times 10^{73}$ , which is the theoretical upper bound for m(xyz). For every p we thus find  $\operatorname{ord}_p(z) \le m + m_0$ . Since Eq. (5.2) is invariant under permutations of x, y, z, we even have  $\operatorname{ord}_p(xyz) \le m + m_0$ , as shown in the above table. Hence  $m(xyz) \le 1321$ .

We repeated the procedure with  $X_0 = 1321$  and m as in the following table. After computing the reduced bases of the six lattices  $\Gamma_m^*$  we found the following data (Note that in all cases  $l(\Gamma_m^*) \ge \sqrt{5} \times 1321$ .)

| <i>p</i> | m  | $\gamma_{o}$ | γ1 | γ <sub>2</sub> | γ <sub>3</sub> | γ <sub>4</sub> | $l(\Gamma_m^*)>$ | $\operatorname{ord}_{p}(xyz) \leq$ |
|----------|----|--------------|----|----------------|----------------|----------------|------------------|------------------------------------|
| 2        | 77 |              |    |                |                |                | 8342             | 78                                 |
| 3        | 49 |              |    |                |                |                | 9026             | 49                                 |
| 5        | 35 | 2            | 0  | 1              | 1              | 0              | 22325            | 35                                 |
| 7        | 28 | 3            | 0  | -1             | 1              | 0              | 14403            | 28                                 |
| 11       | 21 | 5            | 1  | 1              | 1              | -2             | 5162             | 21                                 |
| 13       | 21 | 6            | 0  | 0              | 1              | 2              | 14779            | 21                                 |

Hence  $m(xyz) \le 78$ . Next, we repeated the procedure with  $X_0 = 78$ , and m as in the following table. We found

Hence  $m(xyz) \leq 56$ .

To find the solutions of (5.2) with  $\operatorname{ord}_p(xyz)$  below the bounds given in the above table, we followed the following procedure. Suppose that we are at a certain moment interested in finding the solutions with  $\operatorname{ord}_p(xyz) \leq f(p)$ , where f(p) is given for p=2,...,13. Choose a p and an  $m < f(p) - m_0$ , and consider the lattice  $F_m^*$ . If a solution x, y, z of (5.2) exists with  $\operatorname{ord}_p(z) \geq m + m_0$ , then the vector

$$\mathbf{x} = \begin{pmatrix} x_1 \\ \vdots \\ x_4 \\ x_0 \end{pmatrix}$$

TABLE VIII (Section 5D)

| P      | m        | n | P      | m      | n       |
|--------|----------|---|--------|--------|---------|
| 2      | 44       |   |        | 7      |         |
| 3      | 28       |   |        | 6      |         |
| 5      | 20       |   |        | 5      | 6       |
| I      | 16       |   |        | 7      |         |
| II     | 12       |   |        | 6      |         |
| 13     | 12       | - | 7      | 5      | 1       |
| 2      | 33       |   | 7      | 4      | 4<br>   |
| 3      | 21       |   | 11     | 5      |         |
| 5      | 15       |   | 11     | 4      | 1       |
| I      | 12       |   | 11     | 3      | 4       |
| 11     | 9        |   | 13     | 5      |         |
| 13     | 9        |   | 13     | 4      |         |
| 2      | 22       | - | 13     | 3      | 1       |
| 3      | 14       |   | 2      | 10     | 2       |
| 5      | 10       |   | 2      | 9      | 3<br>6  |
| 7      | 8        |   | 2<br>2 | 8<br>7 | 15      |
| 11     | 6        |   | 2      | 6      | 16      |
| 13     | 6        |   | 2      | 5      | 26      |
| 2<br>2 | 21<br>20 |   | 2      | 4      | 31      |
|        |          |   |        |        |         |
| 2      | 19       |   |        | 3<br>6 | 44<br>5 |
| 2<br>2 | 18<br>17 |   |        | 5      | 8       |
| 2      | 16       |   |        | 4      | 16      |
| 2      | 15       |   |        | 3      | 35      |
| 2      | 14       | - | 3      | 2      | 54      |
| 2      | 13       | 1 | 3      | 1      | 87      |
| 2      | 12       | 2 | 5      | 4      | 1       |
| 2      | 11       | 2 | 5      | 3      | 5       |
| 3      | 13       |   | 5      | 2      | 18      |
|        |          |   | 5      | 1      | 36      |
| 3<br>3 | 12<br>11 |   | 7      | 3      | -       |
| 3      | 10       | 1 | 7      | 2      | 6       |
| 3      | 9        | 1 | 7      | I      | 18      |
| 3      | 8        | 1 | 11     | 2      | 1       |
| 3      | I        | 6 | 11     | I      | 8       |
| 5      | 9        | - | 13     | 2      | -       |
| 5      | 8        |   | 13     | 1      | 4       |
|        |          |   |        |        |         |

with x, = ord,,(x/y) (i = O,..., 4) is in the lattice. Its length is bounded by (f(Po)\*+ ... +f(p4) \* 1 "\* . All vectors in rz with length below this bound can be computed by the algorithm of Fincke and Pohst [7] (we omit details). Then all solutions of (5.2) corresponding to lattice points can be selected. Then we replace f(p) by m + m, - 1, and we may repeat the procedure for newly chosen p, m.

We performed this procedure, starting with the bounds for ord,(xyz) given in the above table for f(p), and with p, m as in Table VIII. At the end we have f(2) = 4, f(p) = 1 for p = 3,..., 13. The remaining solutions can be found by hand. Thus we obtained the following result.

### THEOREM 5.4. The diophantine equation

$$x + y = z$$

in x, y, ZES= {2"'... 13"6: x~EZ, xi>0 (i= l,..., 6)) with (x,y)= 1 and x 6 y, has exact1.v 545 solutions. Of them, 514 satisfy

$$\operatorname{ord}_{2}(xyz) \leq 12$$
,  $\operatorname{ord}_{3}(xyz) \leq 7$ ,  $\operatorname{ord}_{5}(xyz) \leq 5$ ,  
 $\operatorname{ord}_{7}(xyz) \leq 4$ ,  $\operatorname{ord}_{11}(xyz) \leq 3$ ,  $\operatorname{ord}_{13}(xyz) \leq 3$ .

The remaining 31 solutions are given in Table IX.

The computer calculations for the proof of this theorem took 2856 set, of which 2830 set were used for the first reduction step. In this first step, we applied the L3-BRA in 12 steps (cf. Sect. 3) which costed on average about 400 sec. The remaining 430 set were mainly used for the computation of the 24 8j")'s. Full numerical details can be obtained from the author.

# 5.E. Examples Related to the Oesterk-Masser Conjecture

Let x, y, z be positive integers. Put

$$G = \prod_{\substack{p \mid xyz \\ p \text{ prime}}} p.$$

For all x, y, z with (x, y) = 1 and

$$x + y = z$$

we define

$$c(x, y, z) = \log z / \log G.$$

| 5.4)     |  |
|----------|--|
| (Theorem |  |
| ×        |  |
| TABLE    |  |

| X                           | y                        | Z                             | c(x, y, z) |
|-----------------------------|--------------------------|-------------------------------|------------|
| 121 = 11 <sup>2</sup>       | $48234375 = 3^25^67^3$   | $48234496 = 2^{21}23$         | 1.62599    |
| 1                           | $4374 = 23^7$            | $4375 = 5^47$                 | 1.56789    |
| $343 = 7^3$                 | $59049 = 3^{10}$         | $59392 = 2^{11}29$            | 1.54708    |
| $198425 = 5^2 7937$         | $96889010407 = 7^{13}$   | $96889208832 = 2^{18}3^713^2$ | 1.49762    |
| $121 = 11^2$                | $255879 = 3^{9}13$       | $256000 = 2^{11}5^3$          | 1.48887    |
| 37                          | $32768 = 2^{15}$         | 32805 = 385                   | 1.48291    |
| $3200 = 2^75^2$             | $4823609 = 7^641$        | $4826809 = 13^6$              | 1.46192    |
| 1                           | $2400 = 2^5 3 \ 5^2$     | $2401 = 7^4$                  | 1.45567    |
| $702021632 = 2^{19}13\ 103$ | $1977326743 = 7^{11}$    | $2679348375 = 3^{11}5^311^2$  | 1.45261    |
| 1                           | $512000 = 2^{12}5^3$     | $512001 = 3^57^243$           | 1.44331    |
| 1                           | $19140624 = 2^4 3^7 547$ | $19140625 = 5^87^2$           | 1.43906    |
| $7168 = 2^{10}7$            | $78125 = 5^7$            | 85293 = 3813                  | 1.43501    |
| 3                           | $125 = 5^3$              | $128 = 2^7$                   | 1.42657    |
| 5                           | $177147 = 3^{11}$        | $177152 = 2^{10}173$          | 1.41268    |

TABLE X (Section 5E)

Recently, Oesterlé posed the problem to decide whether there exists an absolute constant C such that c(x, y, z) < C for all x, y, z. Masser conjectured the stronger assertion that  $c(x, y, z) < 1 + \varepsilon$ , when z exceeds some bound depending on  $\varepsilon$  only. For a survey of related results and conjectures see Stewart and Tijdeman [19].

It might be interesting to have some empirical results on c(x, y, z), and to search for x, y, z for which it is large. From the preceding sections it may be clear that such x, y, z correspond to relatively short vectors in appropriate approximation lattices. As a byproduct of the proofs of Theorems 4.6 and 5.4 we computed the value of c(x, y, z), corresponding to many short vectors that we came across in performing the algorithm of Fincke and Pohst. All examples that we found with  $c(x, y, z) \ge 1.4$  are listed in Table X. Our search was rather unsystematic, so we do not guarantee that this list is complete in any sense. The largest value for c(x, y, z) that occurred is 1.626, which was reached by

$$x = 11^2$$
,  $y = 3^2 \times 5^6 \times 7^3$ ,  $z = 2^{21} \times 23$ .

These results do not seem to yield any heuristical evidence for the truth or falsity of the above mentioned conjecture.

#### ACKNOWLEDGMENTS

The author wishes to thank Professor R. Tijdeman and Dr. F. Beukers for their helpful remarks. He was supported by the Netherlands Foundation for Mathematics (SMC) with

linancial aid from the Netherlands Organization for the Advancement of Pure Research (ZWO). All machine computations were performed on the IBM-3083 computer at the Centraal Reken Instituut of the University of Leiden.

#### REFERENCES

- 1. M. K. AGRAWAL, J. H. COAX. D. C. HUNT, AND A. J. VAN DER POCIRTEN, Elliptic curves of conductor 11, Math. Compuf. 35 (1980), 991-1002.
- 2. L. J. ALEX, Diophantine equations related to finite groups. Comm. Algebra 4 (1976), 77-100.
- 3. A. BAKER, "Transcendental Number Theory," Cambridge Univ. Press, London, 1975.
- 4. A. BAKER AND H. DAVENPORT, The equations 3x'- 2 =\$ and 8x2 7 = ?, Quart. J. Math. Oxford (2) 20 (1969). 129-137.
- 5. A. J. BRENTJES, "Multi-dimensional Continued Fraction Algorithms," Dissertation, University of Leiden, 1981.
- 6. W. J. ELLISON, "Recipes for Solving Diophantine Problems by Baker's Method," SCm. de Theorie des Nombres, Talence, 197&1971, exp. No. 11.
- 7. I-J. FINCKE AND M. POHST, Improved methods for calculating vectors of short length in a lattice, including a complexity analysis, Math. Comput. 44 (1985), 463471.
- 8. J. C. LAGARIAS AND A. M. ODLYZKO. Solving low-density subset sum problems, J. Assoc. Compur. Mach. 32 (1985), 229-246.
- 9. A. K. LENSTRA, H. W. LENSTRA JR., AND L. LovAsz, Factoring polynomials with rational coefficients, Math. Ann. 261 (1982), 515-534.
- 10. A. K. LENSTRA. "Polynomial-Time Algorithms for the Factorization of Polynomials," Dissertation, University of Amsterdam. 1984.
- 11. K. MAHLER, "Lectures on Diophantine Approximations I, g-adic Numbers and Roth's Theorem," Univ. of Notre Dame Press, Notre Dame, 1961.
- 12. M. M~GNO~TE AND M. WALDSCHMIDT. Linear forms in two logarithms and Schneider's method, Math. Ann. 231 (1978), 241-267.
- 13. A. M. ODLYZKO AND H. J. J. TE RIELE, Disproof of the Mertens conjecture, J. Reine Anger. Math. 357 (1985). 138-160.
- 14. A. PETHO AND B. M. M. DE WEGER, Products of prime powers in binary recurrence sequences, Part I: the hyperbolic case, with an application to the generalized Ramanujan-Nagell equation, Math. Comput. 47 (1986), 713-727.
- 15. A. J. VAN DER POORTEN, Linear forms in logarithms in the p-adic case, in "Transcendence Theory: Advances and Applications" (A. Baker and D. W. Masser, Eds.), Chap. 2, Academic Press, New York, 1977.
- 16. H. RUMSEY ANU E. C. POSNER, On a class of exponential equations, Proc. Amer. Math. Sot. 15 (1964). 974-978.
- 17. A. SCHINZEL, On two theorems of Gelfond and some of their applications, Acfa Arith. 13 (1967), 177-236.
- 18. T. N. SHOREY AND R. TIJDEMAN, "Exponential Diophantine Equations," Cambridge Univ. Press, London, 1986.
- 19. C. L. STEWART AND R. TIJDEMAN, On the Oesterl&Masser conjecture, Monatsh. Math. 102 (1986), 251-257.
- 20. R. J. STROEKER AND R. TIJDEMAN, Diophantine equations, in "Computational Methods in Number Theory" (H. W. Lenstra, Jr. and R. Tijdeman, Eds.), Part II, MC Tract No. 155, pp. 321-369, Mathematisch Centrum, Amsterdam, 1982.
- 21. S. S. WAGSTAFF, Solution of Nathanson's exponential congruence, Math. Compuf. 33 (1979), 1097-l loo.

- 22. M. WALDSCHMIDT, A lower bound for linear forms in logarithms, Acta Arifh. 37 (1980), 257-283.
- 23. B. M. M. DE WEGER, Approximation lattices of p-adic numbers, J. Number Theory 24 (1986), 7Ck88.
- 24. B. M. M. DE WEGER, "Products of prime powers in binary recurrence sequences. Part II: The elliptic case, with an application to a mixed quadratic-exponential equation, Math. Comput. 47 (1986), 729-739.