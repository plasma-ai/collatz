Y. Bugeaud P. Corvaja U. Zannier

It is a known amusing elementary problem to prove that, if a<sup>n</sup> 1 divides bn 1 for every large positive integer n, then b is a power of a. (Here a; b are integers greater than 1.)

This is a particular case of the so-called Hadamard Quotient theorem, concerning arbitrary recurrent sequences in place of fan1g and fbn1g (see [vdP1]). The general case was proved by A.J. van der Poorten [vdP2] by quite ingenuous arguments of p-adic nature and rather complicated auxiliary constructions. Nevertheless, the simple case under consideration (as well as the cases where the recurrences admit a dominant root), is capable of an elementary solution, obtained after expansion of the fraction (b 1)=(a<sup>n</sup> 1) by geometric series. Still another solution may be obtained using ideas from Algebraic Number Theory (e.g., if b is not of the form aj , we may nd primes p such that 1 = <sup>p</sup> <sup>p</sup> n = (p 1)=2 to obtain a contradiction).

Anyway, none of these arguments leads to the stronger assertion which results by assuming only that a<sup>n</sup> 1 divides bn 1 just for an innite set of integers n.

Such a theorem was achieved in [CZ, Thm. 1], actually in greater generality, by using deep tools from Diophantine Approximation.

These assertions may be considered as \exponential function" analogues of the well-known fact that if innitely many values f (n) divide g(n), for polynomials f ; g, then g=f is a polynomial.

It is the object of the present note to remark that the same techniques enable one to obtain a more explicit result, bounding the cancellation in the fraction (b<sup>n</sup> 1)=(an1), which is represented by the G.C.D. of a<sup>n</sup> 1 and bn 1. In fact, we shall prove the following

Theorem. Let a; b be multiplicatively independent integers 2, and let > 0. Then, provided n is suciently large, we have

G.C.D.
$$(a^n - 1, b^n - 1) < \exp(\epsilon n)$$
.

The proof will proceed by producing the lower bound a(1)n for the denominator of (b<sup>n</sup> 1)=(a<sup>n</sup> 1), which is equivalent to the theorem.

Remarks. (1) As an immediate corollary, one obtains that G:C:D:(an1; bn1) a for large n, provided b is not a power of a. In fact, if a and b are multiplicative independent, then the theorem gives a sharper bound; ; b = c for an integer c 2 and relatively prime integers r; s, where r 2 if b is not a power of a. In this case write an1 = (cn1)(c (r1)n+: : :+cn+1); bn1 = (cn1)(c (s1)n+: : :+cn+1). The G.C.D. of the second factors can be bounded by a constant independent of n since the polynomials <sup>X</sup>r1 and <sup>X</sup>s1 <sup>X</sup>1 are relatively prime. Therefore G.C.D.(a<sup>n</sup> 1; b<sup>n</sup> 1) cn 1, and the claim follows since <sup>r</sup> 2. The number 1=2 in the exponent is best-possible, in view of the examples a = c , b = c , for odd s.

- (2) As to lower bounds, by taking n = p 1, where p is a prime congruent to 1 modulo several ` 1, for ` a prime, we see that our G.C.D. is not O(n). (By quantifying this argument, one actually nds that the G.C.D. is not even O(nc ), no matter c, provided standard conjectures on prime numbers are true.)
- (3) It seems to us that hardly one can obtain nontrivial estimates of the form G:C:D:(an1; bn1) < an with < 1 (valid for all large integers), by purely arithmetical methods.
- (4) As in [CZ], we may work with more general power sums an; bn, in place of a<sup>n</sup> 1; bn 1, provided an admits a dominant root. The conclusion will be that, unless an divides bn in the ring of power sums, for large n we have G.C.D.(an; bn) < janj , for a c < 1 (depending on the data). Also, one can obtain the same estimate of the Theorem for G.C.D.(a<sup>n</sup> l; bn), by imposing certain natural necessary conditions on the data a; l; bn.
- (5) Due to the ineectivity of the auxiliary results from Diophantine Approximation needed in the proof below, our method does not allow to compute an integer n0 <sup>=</sup> n0(a; b; ) such that our inequality holds for n > n0.

Proof of Theorem. We write, for a positive integer j,

$$z_j(n) = \frac{b^{jn} - 1}{a^n - 1} = \frac{c_{j,n}}{d_n},$$

where cj;n; dn are positive integers. Since <sup>b</sup><sup>n</sup> 1 divides <sup>b</sup> jn 1 for all positive integers j; n, we may choose dn to be the denominator of z1(n).

We now assume that > 0 is given and that dn <sup>a</sup>(1)n for all n in an innite set <sup>N</sup> of natural numbers. We shall eventually derive a contradiction which, as we have observed, will prove the theorem.

Fix an integer h > 0 and observe the approximation

$$\frac{1}{a^n - 1} = \frac{1}{a^n (1 - a^{-n})} = \frac{1}{a^n} \sum_{r=0}^{\infty} \frac{1}{a^{rn}} = \sum_{r=1}^{h} \frac{1}{a^{rn}} + O(a^{-(h+1)n})$$

For a given positive integer j we thus obtain, on multiplying by b jn

$$\left| z_j(n) - \sum_{s=1}^h \frac{1}{a^{sn}} + \sum_{r=1}^h \left( \frac{b^j}{a^r} \right)^n \right| = O(b^{jn} a^{-(h+1)n}). \tag{1}$$

As in [CZ], we shall apply the Schmidt Subspace Theorem, viewing the left side of (1) as a \small" linear form in the variables zj (n), <sup>b</sup> jn=arn, 1=asn. We shall consider several such linear forms, corresponding to various values of j.

In detail, we shall apply the following particular case of the Subspace Theorem, which we recall as a lemma. (For a proof see [S1,2].)

Lemma. Let <sup>S</sup> be a nite set of absolute values of Q, including <sup>1</sup> (normalized so that jpjp <sup>=</sup> <sup>p</sup>1 ) and let <sup>N</sup> <sup>2</sup> N. For <sup>v</sup> <sup>2</sup> S, let L1;v ; : : : ; LN;v be linearly independent linear forms in <sup>N</sup> variables, with rational coecients, and let > 0. Then the solutions <sup>x</sup> = (x1; : : : ; xN ) <sup>2</sup> ZN to the inequality

$$\prod_{v \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_v < (\max|x_i|)^{-\delta}$$

are contained in nitely many proper subspaces of QN

Let us x a second integer k > 0, which will represent the number of small linear forms arising from (1). We shall apply the lemma with the following data: rst, we let S consist of <sup>1</sup> and the prime divisors of ab. Second, we put N = hk + h + k. For convenience we shall denote vectors in <sup>Z</sup><sup>N</sup> by writing

$$\mathbf{x} = (x_1, \dots, x_N) = (z_1, \dots, z_k, y_{01}, \dots, y_{0h}, \dots, y_{k1}, \dots, y_{kh}).$$

In this notation, we choose linear forms with rational coecients as follows. For i = 1; : : : ; k, we put

$$L_{i,\infty}(\mathbf{x}) = z_i + y_{01} + \ldots + y_{0h} - y_{i1} - \ldots - y_{ih},$$

while, for (i; v) 62 f(1; 1); : : : ; (k; 1)g we put

$$L_{i,v}(\mathbf{x}) = x_i.$$

Observe that for each <sup>v</sup> <sup>2</sup> S, the linear forms L1;v ; : : : ; Ln;v are indeed linearly independent. For a given integer n 2 N , we also set

$$\mathbf{x} = d_n a^{hn} \left( z_1(n), \dots, z_k(n), a^{-n}, \dots, a^{-hn}, (ba^{-1})^n, \dots, (ba^{-h})^n, \dots, (b^k a^{-1})^n, \dots, (b^k a^{-h})^n \right)$$

Note that <sup>x</sup> <sup>2</sup> ZN . In order to apply the lemma, we shall estimate the double product <sup>Q</sup> <sup>v</sup>2S QN <sup>i</sup>=1 jLi;v(x)jv.

We observe at once that for i > k we have <sup>Q</sup> <sup>v</sup>2S jLi;v(x)jv dn: in fact, for each i > k, we have that Li;v (x) equals the coordinate xi , which is of the form dnwi , where wi is an S-unit (actually a product of powers of a and b). The assertion thus follows from the product formula <sup>Q</sup> <sup>v</sup>2S jwi jv = 1 and from <sup>v</sup>2S jdnjv jdnj1 <sup>=</sup> dn.

<sup>v</sup>2S

$$\prod_{v \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_{v} \le d_{n}^{N-k} \prod_{v \in S} \prod_{i=1}^{k} |L_{i,v}(\mathbf{x})|_{v} = d_{n}^{N-k} \left( \prod_{i=1}^{k} |L_{i,\infty}(\mathbf{x})| \right) \prod_{p \mid ab} \prod_{i=1}^{k} |x_{i}|_{p}.$$
 (2)

Further, for <sup>i</sup> <sup>k</sup> we have xi <sup>=</sup> dnahnzi(n) = ci;nahn, whence <sup>Q</sup> <sup>p</sup>jab jxijp <sup>a</sup>hn. Also, in view of (1), we have, again for i k, jLi;1(x)j = O(dnb inan ). Plugging these estimates into (2), we nally obtain

$$\prod_{n \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_v = O(d_n^{N-k} a^{-hkn} d_n^k b^{k^2 n} a^{-kn}) = O(d_n^N b^{k^2 n} a^{-hkn}).$$
(3)

Recall that we are assuming <sup>n</sup> 2 N , i.e. dn a(1)n . Hence equation (3) gives, after a few calculations

$$\prod_{v \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_v = O\left(\left(b^{k^2} a^{h+k} a^{-\epsilon N}\right)^n\right).$$

(Note that the implied constants depend only on a; b; h; k, not on n.) We now choose, once and for all, the integer k so that k > 2. With this choice we have N > 2h, whence aNhk > a<sup>h</sup>k . This gives

$$\prod_{v \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_{v} = O(b^{k^{2}n} a^{kn} a^{-hn}).$$

We nally choose the integer h so that a<sup>h</sup> > 2b k<sup>2</sup> a<sup>k</sup> , thus nding the estimate

<sup>v</sup>2S

<sup>v</sup>2S

<sup>v</sup>2S

$$\prod_{v \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_{v} = O(2^{-n}). \tag{4}$$

On the other hand, since in any case dn < a<sup>n</sup> , we easily see that max jxij < An , where A depends on a; b; h; k, but not on n. By taking to be any positive number < log 2= log A, we deduce from (4) that, provided n 2 N is suciently large, we have

$$\prod_{v \in S} \prod_{i=1}^{N} |L_{i,v}(\mathbf{x})|_v < (\max|x_i|)^{-\delta}$$

By the lemma we thus see that the vectors <sup>x</sup> in question lie in nitely many proper subspaces of <sup>Q</sup><sup>N</sup> Therefore, we may assume that for innitely many n 2 N , the corresponding <sup>x</sup> lies in the hyperplane of equation 1Z1 <sup>+</sup> : : : <sup>+</sup> kZk <sup>+</sup> <sup>P</sup> i;j i;jYi;j = 0, where the pair (i; j) runs through f0; : : : ; kg f1; : : : ; hg and

Substituting from the denition of x, we get the equation

where the coecients are rational numbers, not all zero.

$$\zeta_1 \frac{b^n - 1}{a^n - 1} + \ldots + \zeta_k \frac{b^{kn} - 1}{a^n - 1} + \sum_{i,j} \alpha_{i,j} (\frac{b^i}{a^j})^n = 0,$$
 (5)

valid for all integers n in an innite set A Z.

Now, we note that the functions n 7! an , n 7! bn , for n 2 A, are algebraically independent over C: in fact, take a nontrivial equation PD i;j=0 i;j <sup>a</sup>inb jn = 0, valid for all n 2 A. Since a; b are multiplicatively independent, the terms  $a^i b^j$  are pairwise distinct, whence there exists a unique largest term  $a^i b^j$  with nonzero coefficient. Letting  $n \to \infty$  through the set  $\mathcal{A}$ , we obtain a contradiction.

In view of this fact, equation (5) gives an identity in  $\mathbf{Q}(X,Y)$ , namely

$$\zeta_1 \frac{Y-1}{X-1} + \ldots + \zeta_k \frac{Y^k-1}{X-1} + \sum_{i,j} \alpha_{i,j} \frac{Y^i}{X^j} = 0.$$

We may write this as  $\frac{f(Y)}{X-1} + \frac{g(X,Y)}{X^h} = 0$ , where f,g are polynomials. Therefore X-1 divides f(Y) in  $\mathbf{Q}[X,Y]$ , whence f=0, and so g=0. This means that all the involved coefficient vanish, a contradiction.

Remark. A similar proof gives the same bound of the Theorem for the quantity

$$G_n := \max_{m \le T_n} G.C.D.(a^n - 1, b^m - 1),$$

where T is any fixed positive number and n is large enough. We very briefly outline the necessary modifications. As above we arrive at some equation

$$\zeta_1 \frac{b^m - 1}{a^n - 1} + \ldots + \zeta_k \frac{b^{km} - 1}{a^n - 1} + \sum_{i,j} \alpha_{i,j} \frac{b^{im}}{a^{jn}} = 0$$

valid for infinitely many pairs (m, n). Unlike the above proof, the final step (i.e. to derive a contradiction from the displayed equation) needs nontrivial results from the theory of S-unit equations (results which are themselves usually derived as consequences of the Subspace Theorem). See [S2] for a relevant statement.

## References

- [CZ] P. Corvaja, U. Zannier Diophantine equations with power sums and universal Hilbert sets, *Indagationes Math.*, 9 (1998), 317-332.
- [vdP1] A.J. van der Poorten Some facts that should be better known, especially about rational functions, in Number Theory and Applications (Banff, AB, 1988), 497-528, Kluwer Acad. Publ., Dordrecht, 1989.
- [vdP2] A.J. van der Poorten Solution de la conjecture de Pisot sur le quotient de Hadamard de deux fractions rationnelles, C. R. Acad. Sci. Paris, t. 306, Série I (1988), 97-102.
  - [S1] W.M. Schmidt Diophantine Approximation, Springer-Verlag LNM 785, 1980.
  - [S2] W.M. Schmidt Diophantine Approximations and Diophantine Equations, Springer-Verlag LNM 1467, 1991.

Yann Bugeaud Univ. L. Pasteur, Mathématiques 7, rue René Descartes 67084 STRASBOURG CEDEX (FRANCE) bugeaud@math.u-strasbg.fr Pietro Corvaja Dipartimento di Mat. e Inf. via delle Scienze, 206 33100 UDINE (ITALY) corvaja@dimi.uniud.it

Umberto Zannier I.U.A.V. - DCA S. Croce, 191 30135 VENEZIA (ITALY) zannier@iuav.it