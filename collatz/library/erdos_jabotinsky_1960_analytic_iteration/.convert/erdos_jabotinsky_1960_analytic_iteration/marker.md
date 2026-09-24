### ON ANALYTIC ITERATION

BY

# Paul ErdGs and Eri Jabotinsky in Haifa, Israel

## 1. Definitions.

Let D be the set of all analytic functions F (2) which admit an expansion of the type:

$$F(z) = z + f_2 z^2 + f_3 z^3 + ...,$$

convergent for :

$$|z| < \rho$$
 ,  $\rho > 0$ 

Let S be a set of complex numbers such that d: E S and b E S implies (a-~)ES, with 1 ES.

The function F (z) will be said to p o s se s s iterate s in S if there exists a function F (S , z), called the s-iterates of F(Z), defined for s E S , satisfying the following four conditions :

- (1) F(l) 2) = F(z),
- (2) F(s ,4 E Q , (SE S>,

(3) 
$$F[s, F(s', z)] = F[(s + s'), z], (s, s' \in S),$$

(4) 
$$F(s, z) = \sum_{k=1}^{k=\infty} f_k(s) z^k$$
 (for  $s \in S$ ,  $|z| < \rho(s)$ ,  $\rho(s) > 0$ )

where f/\$(s) are polynomials in s.

If the set S is the set of all integers, F (S , Z) is said to be the integer iterate of F(z).

If the set S is the set of all real numbers, F (S , Z) is said to be the complete real iterate of F(Z).

If the set S is the set of all complex numbers, F (S , Z) is said to be the complete complex iterate of F(Z).

If F (S , Z) is a compIete complex iterate of F (2) and is analytic in S, it is said to be the analytic iterate of F(z).

### 2. The Main Theorem.

The purpose of this paper is to prove that:

If the function FEDS admits a complete real iterate then a function F(s,z) exists which is the complete complex iterate of F(Z). This function is analytic in s and is therefore the analytic iterate of F(Z). If F(Z) does not have an analytic iterate, then it can only have iterates F(s,z) in a real set S of one-dimensional measure zero and in a complex set S of two-dimensional measure zero.

This rheorem partially 611s the gap in our knowledge about the analiticity (in s) of the s-iterates of analytic functions. Indeed, it is well known 141, [6] that funcrions of the type F(Z) = fly + fZzZ + .., with 1 fi j f 1 always have complete complex and analytic iterates. The case 1 fi 1 = 1 , but fl # 1 is still largely open [4]. The case fi = 1 is the one covered by our Theorem.

The theorem shows that the functions with ft = 1 fall into two complementary classes : those having a complete complex and analytic iterate and those who have iterates only in a set S of one- or two-dimensional measure zero. The two classes are not void. The function

$$F(s,z) = \frac{z}{1-sz}$$

is a classical example of an analytic iterate. The function e" - 1 was shown by I. N. Baker [L] to have no real non-integer iterates. M. Levine [G] showed, using some results of the present paper, that this function and the functions z \$ z? and (1 fz)' have no analytic iterate.

To prove our theorem we need some classical results from the theory of integer iterates of functions in 52.

#### 3. The integer iterates.

If S is the set of all integers, the condition (4) in our definition of F (s , Z) is redundant. More precisely we have the following well known result which we quote in a form convenient for us and prove for completeness' sake :

Let F(z)EQ h ave the expansion:

$$F(z) = z + f_2 z^2 + f_3 z^3 + \dots$$
 (for  $|z| < \rho, \rho > 0$ )

Then the s-iterate F(s,z) of F(Z), for integer S, which satisfies conditions (I), (2) and (3) is uniquely defined and can be expanded in the power series:

(5) 
$$F(s,z) = \sum_{k=1}^{k=\infty} f_k(s) z^k \quad \text{(for } |z| < \rho(s), \rho(s) > 0),$$

where the functions fk(s) are polynomials in S (so that condition (4) is automatically satisfied) of degree ndk--~. Furthermore:

(6) 
$$f_k(0) = \delta_{k,i}$$
;  $f_k(1) = f_k$ ;  $f_1(s) = 1$ 

and the degree of fk(s) is fish-l.

Proof [3] : Let m>O be an integer. Expand [F(Z)]" in a power series and put :

$$[F(z)]^m = \sum_{k=1}^{k=\infty} f_{m,k} z^k$$
 (with  $f_{m,k} = 0$  for  $k < m$ ).

Consider now the matrix :

$$\mathbf{F} = ||f_{m,k}||, \qquad (m = 1, 2, ...; k = 1, 2, ...).$$

It is readily shown by induction, using condition (3) that, for positive integer s and m, if we write:

$$[f(s, z)]^m = \sum_{k=1}^{k=\infty} f_{m,k}(s) z^k$$

and :

$$\mathbf{F}(s) = ||f_{m,k}(s)||, \qquad (m = 1, 2, ...; k = 1, 2, ...)$$

then :

(7) 
$$\mathbf{F}(s) = (\mathbf{F})^s$$
 (equation between matrices).

Noting that the matrix F is triangular, with all its diagonal elements = 1, and denoting by J the unit matrix :

$$J = ||\delta_{m,k}||, \quad (m=1, 2, ...; k=1, 2, ...)$$

we have, using the fact that the unit matrix commutes with all matrices :

$$\mathbf{F}(s) = [(\mathbf{F} - \mathbf{J}) + \mathbf{J}]^s = \sum_{\sigma=0}^{\sigma=s} {s \choose \sigma} (\mathbf{F} - \mathbf{J})^{\sigma}$$
 (where  $(\mathbf{F} - \mathbf{J})^0 = \mathbf{J}$ ).

Let (F - J>za k be the element of the rti-th row and the k-th column of the matrix (F'- J)o, then:

$$(\mathbf{F} - \mathbf{J})_{m,h}^{\sigma} = 0$$
 for  $\sigma > k - m$ 

because the main diagonal of the matrix (F -J) is zero.

It follows that fk (s) , which is the element (1 , k) of the matrix F(S) , is given by :

(8) 
$$f_k(s) = \sum_{\sigma=0}^{\sigma=s} {s \choose \sigma} (\mathbf{F} - \mathbf{J})_{1,k}^{\sigma} = \sum_{\sigma=0}^{\sigma=k-1} (\mathbf{F} - \mathbf{J})_{1,k}^{\sigma} {s \choose \sigma}.$$

Thus fk (s) is a polynomial in s. The highest degree of s occurs in the term with the highest CT. This degree is thus (k - 1) or less (if (F - J);;; = 0).

Noting that = 0 if cs >S we now easily verify conditions (6).

### 4. Non integer s.

We now have to examine our definition of F (S , Z) for non integer s. Conditions (1) and (3) are unavoidable in any extension of the definition of iteration. Condition (1) is arbitrary but seems to be a natural requirement without which the problem would be too indefinite.

Condition (4) for non integer s, does not result from conditions (1) (2) and (3). Indeed, let fk (s) be defined by (8) and suppose conditions (I), (2) and (3) to b e satisfied. Let H(S) be a Hammel function defined for s ES. That is let:

$$H(s) \not\equiv s$$
,  $H(1) = 1$ 

and

$$H(s+s') = H(s) + H(s'), (s, s' \in S).$$

Then the function:

$$F^{*}(s,z) = \sum_{k=1}^{k=\infty} f_{k}[H(s)]z^{k},$$

which, for integer s coincides with F (s , z), satisfies conditions (I), (2) and (3) for all s ES, but not condition (4).

Condition (4) is therefore necessary to ensure the unicity of the function F (S , 2) for those values of s for which it is defined. It is also sufficient to ensure this unicity because a polynomial fk (s) is uniquely determined if its values are given for all integer S.

Note that condition (4) could be replaced, in the case where the set S is dense, by the requirement that the functions fk (s) be continuous functions of S.

## 5. The sequence {ikj.

Consider the sequence of numbers j&j defined by:

$$l_k = f'_{k+1}(0)$$

(Note that we could as well have written &+I for lk. Our choice of notation is made to conform with other usage). Here f'k (s) is the derivative of the poiynomial fh (s) defined by equarion (8) so that:

(9) 
$$l_0 = 0; \quad l_k = \sum_{\sigma=1}^{\sigma=k} \frac{(-1)^{\sigma-1}}{\sigma} (\mathbf{F} - \mathbf{J})_{1,k+1}^{\sigma}, \qquad (k = 1, 2, ...)$$

Equations (9) show that the function F (2) determines uniquely the seqUenCe {&I .

Conversely, the sequence {lk 1 determines uniquely the sequence [I , f2, f3 , . ..I of the coefficients of the expansion of the function F(.z)EQ which generated the sequence (Zh\.

Indeed the f, with the highest subscript which appears in equations (9) is fk+: and this appears only in the term for s = I . In that term it appears with the coefficient 1. Therefore, writing equations (9) successively for k=l, k=2,..., we can solve them successively and determine the numbers &. Clearly equations (9) cannot yield the coefficient of z in F(Z) but this coefficient is known to be 1 because F {z) ED,

### 6. The function L(z).

Consider the formal expansion :

(10) 
$$L(z) = \sum_{k=1}^{k=\infty} f'_k(0) z^k = \sum_{k=2}^{k=\infty} l_{k-1} z^k.$$

There are two cases according to whether the radius of convergence ,o of the series on the right is positive or is zero.

We note that if F (2) has an analyric iterate F (S , Z) then :

$$L(z) = \frac{\partial F(s, z)}{\partial s}\bigg|_{s=0}.$$

This results from definitions (4) and (10). Furthermore the function J? (z) also satisfies the double functional-digerential equation [4] :

(11) 
$$L[F(s,z)] = \frac{\partial F(s,z)}{\partial s} = L(z) \cdot \frac{\partial F(s,z)}{\partial z}.$$

Indeed, differentiating equation (3) over S' we find :

$$\frac{\partial F(s',z)}{\partial s'} = F_z[s, F(s',z)] = F_s[(s+s'),z].$$

Putting S' = 0 and noting that, by (6), F (0 , X) = Z, we get the second half of equation (I 1). Differentiating equadon (3) over s we find :

$$F_s[s, F(s', z)] = F_s[(s + s'), z]$$

Putting s = 0 and changing s' into s we get the first half of equation (11). All this holds however only if the function F (z) has an analytic iterate. This is not always the case.

We shall prove two theorems, corresponding to the two possibilities, which together will be seen to be equivalent to our Main Theorem.

#### 1. Two theorems.

Theorem I. If the radius of convergence of the series (10) is p>O then the series defines a function L(Z) and permits to construct a uniquely defined function F(s,z) satisfying conditions (1) to (4) for jZ!<p(s) with p(s)>0 for all finite complex S. This function F(s,z) is then analytic

in s and in 2 for all finite complex s and for IzI<,o(s). It is the complete complex iterate of F(z) and is also the analytic iterate of F(2).

Theorem II. If the radius of convergence of the series in (10) is ,o=O, then the radius of convergence p(s) of the k=w series 2 f,\$(s)s' is =O for almost all complex s and for k=l

almost all real s. The function F(Z) then does not adm'it a complete complex or a complete real iterate.

As there are only two possibilities, the function Z; (S 1 z) qua function of s must either be defined for every finite complex s and be analytic in S, or it must exist on 1 y for real values of s belonging to a set of onedimensional measure zero or for complex values of s belonging to a set of two-dimensional measure zero, which is our Main Theorem.

### 8, Proof of Theorem I.

We assume that the radius of convergence of the series (10) is ,o >O and propose to prove that then there exists a unique function F (S , Z) satisfying conditions (1) to (4) and that this function is analytic in S.

Consider the differential equation

(12) 
$$\frac{d\zeta}{dz} = \frac{L(\zeta)}{L(z)} = \frac{l_1 \zeta^2 + l_2 \zeta^3 + \dots}{l_1 z^2 + l_2 z^3 + \dots}.$$

This equation has a meaning for IzI , li[ <p but it has a singularity for r=c= 0 so that Cauchy's existence theorem is not directly applicable to its solution in the neighborhood of z = 0. Let the first la which is not = 0 be II, and put:

$$\zeta = z + z^{p+1} \eta.$$

Equation (12) becomes :

$$1 + (p+1)z^{p}\eta + z^{p+1}\frac{d\eta}{dz} = \frac{L(z+z^{p+1}\eta)}{L(z)},$$

or :

$$\frac{d\eta}{dz} = \frac{L\left(z+z^{p+1}\eta\right) - \left[1+(p+1)z^{p}\eta\right]L(z)}{z^{p+1}L(z)}.$$

A short computation based on Taylor's theorem shows immediately that the right hsnd side is analytic for ~1 = ??o for any finite complex 110 and for sufficiently small Z. (Indeed for z such that ]zj <,o and / z + ZJ'+~Q ' <,o, where 90 is any finite complex number). Cauchy's existence theorem (\*) is now applicable and shows that the equation in ?I has a unique solution satisfying the initial conditions :

$$z=0$$
 ;  $\eta=\eta_0$ .

We shall now choose ??o= .\$s, where s is another arbitrary finite complex constant.

Equation (12) has therefore a unique solution of the form:

(13) 
$$\zeta = \zeta(s, z) = z + f'_{p+1}(0) sz^{p+1} + z^{p+2} \xi(s, z),$$

where E (S , Z) is analytic in z for any s and for / z 1 < E/(S) for some p(s) > 0.

We now want to show that e (S , Z) <sup>=</sup>F (S , Z) and is analytic in S. The proof of this is quite straightforward and elementary but is somewhat lengthy as we have to show that each of the conditions (I) to (4) is satisfied.

Condition (2) is satisfied as, by (13), [(s , z) E 61.

To show that condition (3) is satisfied, consider [(s + S' , X) and c (s' , Z) . These functions, qua functions of Z, satisfy the equations :

$$\frac{d\zeta(s+s',z)}{dz} = \frac{L[\zeta(s+s',z)]}{L(z)}$$

and

$$\frac{d\zeta(s',z)}{dz} = \frac{L[\zeta(s',z)]}{L(z)},$$

with constant s and s'. Whence by division :

$$\frac{d\zeta(s+s',z)}{d\zeta(s',z)} = \frac{L\left[\zeta(s+s',z)\right]}{L\left[\zeta(s',z)\right]}.$$

But this is an equation of type (12), its solutions are:

$$\zeta(s+s',z)=\zeta[s'',\zeta(s',z)],$$

<sup>\*</sup> E. Goursat, Cows d'Analyse MathPmatique. Tome 11, pa 347, Paris 1911.

with constant s". It remains to prove that s" = s. This is seen by expanding both sides into powers of z by (13) and equating the coefficients of  $z^{p+1}$ .

To prove that condition (4) is satisfied, that is that the coefficients of the powers of z are polynomials in s, we proceed by induction. By (13) the proposition is true for the coefficients of  $z^k$  with  $k \le p + 1$ .

Put

$$\zeta(s, z) = \sum_{k=1}^{k=\infty} g_k(s) z^k$$

and carry this expansion into equation (3). Equating the coefficients of  $z^{\sigma}$  on both sides of (3) we find, assuming all previous coefficients to be polynomials:

$$g_{\sigma}(s+s') = g_{\sigma}(s) + s' P(s,s'),$$

where P(s, s') is a polynomial in s and s'.

Therefore:

$$g'_{\sigma}(s) = P(s, 0)$$

and  $g_{\sigma}(s)$  is also a polynomial in s.

The function  $\zeta(s,z)$  has thus been shown to be the s-iterate of  $\zeta(1,z)$ . It remains to be shown that it is analytic in s and that condition (1) is satisfied so that  $\zeta(1,z) = F_1(z)$ .

For  $|z| < \rho(s)$  the function  $\zeta(s,z)$  is the sum of an absolutely convergent series of analytic functions of s (actually of the polynomials  $z^k g_k(\varphi)$ ). The function  $\zeta(s,z)$  is thus analytic in s and it remains to be shown that it is the analytic iterate of  $\zeta(1,z)$ .

We shall now show that

$$\frac{\partial \zeta(s,z)}{\partial s}\bigg|_{s=0} = L(z).$$

Put

$$\frac{\partial \zeta(s,z)}{\partial s}\Big|_{s=0}=M(z).$$

By equations (11) we have:

$$\frac{\partial \zeta(s,z)}{\partial s} = M[\zeta(s,z)].$$

By equation (12) we have:

$$L(z) \cdot \frac{\partial \zeta(s,z)}{\partial s} = L[\zeta(s,z)].$$

Differentiating this over s we find:

$$L(z)\cdot\frac{\partial}{\partial z}\left[\frac{\partial\zeta\left(s\,,z\right)}{\partial s}\right]=L'\left[\zeta\left(s\,,z\right)\right]\cdot\frac{\partial\zeta\left(s\,,z\right)}{\partial s}.$$

Putting s = 0 and noting that  $\zeta(0, z) = z$  (indeed z is a solution of equation (12) and is therefore the unique solution when s = 0), we get:

$$L(z) \cdot M'(z) = L'(z) \cdot M(z)$$
.

Therefore M(z) = cL(z) where c is a constant. Using (13) we see that the coefficient of  $z^{p+1}$  in M(z) is  $f'_{p+1}(0) = l_p$ , which is the coefficient of  $z^{p+1}$  in L(z) so that c = 1 and:

$$\frac{\partial \zeta(s,z)}{\partial s}\bigg|_{s=0} = L(z).$$

But we have seen that L(z) can originate in this way from one function F(z) only, so that:

$$\zeta(1,z) = F(z)$$
.

and

$$\zeta(s,z)=F(s,z)$$

is the complete complex and the analytic iterate of F(z).

#### Two lemmas.

To prove Theorem II we need two lemmas.

Lemma 1 (real case): Let A and B be given positive numbers with  $B \le A$ . Let p(x) be any polynomial of degree n in x with  $|p(0)| \ge A^k$  where  $k \ge n+1$ . Then there exists an absolute constant c such that the one-dimensional measure  $m_1$ , of the set in real x for which |x| < t and  $|p(x)| < B^k$  is:

$$m_1 \leq \frac{\operatorname{ct} B}{A}$$
.

Proof : We may suppose 'pt 2 1, for if 'y1= 0 then ml = 0.

Choose any ()I + 1) numbers ~1 , ~2, . . . , x,+1. Then by Lagrange's interpolation theorem :

$$p(x) = \sum_{i=1}^{i=n+1} \frac{s(x)}{s'(x_i)(x-x_i)} p(x_i),$$

where

$$s(x) = \prod_{j=1}^{j=n+1} (x - x_j)$$

and therefore

$$s'(x_i) = \prod_{j \neq i} (x_i - x_j).$$

We have:

$$| \phi(0) | \leq \sum_{i=1}^{i=n+1} \frac{|s(0)|}{|s'(x_i)| \cdot |x_i|} | \phi(x_i) |$$

Now choose the (1~ t I) numbers X, so that:

(15) 
$$x_i = \text{real}; \quad \frac{\alpha}{A} < |x_i| < t; \quad x_{i+1} - x_i > \frac{\alpha}{nA}; \quad |\phi(x_i)| < B^k$$

where u is a positive number to be chosen presently.

If we cannot find (1% + 1) numbers satisfying (15), then all numbers x, such that I\$ (x,) < B" are confined to, at most, 7% intervals of length u a-' Thus, in this case :

$$(16) m_1 \leq n \frac{\alpha}{nA} = \frac{\alpha}{A}.$$

If, on the other hand, the (pz + 1) numbers xi can be found to satisfy (I 5), then :

$$A^k \le |p(0)|, |s(0)| < t^{n+1}; \frac{1}{|x_i|} < \frac{A}{\alpha} \text{ and } |p(x_i)| < B^k.$$

Moreover we can estimate s'(x,) ( by noting that it takes its smallest vahte

when the pi are the closest to each other, that is when

$$x_{j+1} - x_j = \frac{\alpha}{nA}$$

and then for

$$i=\left[\frac{n+1}{2}\right].$$

Therefore :

$$\frac{1}{\left|s'(x_i)\right|} \leq \frac{1}{\left\{\left[\frac{n+1}{2}\right]!\right\}^2 \left(\frac{\alpha}{nA}\right)^n} = \frac{n^n}{\left\{\left[\frac{n+1}{2}\right]!\right\}^2} \cdot \frac{A^n}{\alpha^n}$$

Carrying all these estimates into (14) we get:

$$A^{k} < t^{n+1} \cdot \frac{A}{\alpha} \cdot B^{k} \cdot \frac{n^{n}}{\left[\left[\frac{n+1}{2}\right]!\right]^{2}} \cdot \frac{A^{n}}{\alpha^{n}}.$$

Let ~1 be the upper bound of 2 l/(n+l) then the above inequality yields :

$$\alpha < c_1 t A \left(\frac{B}{A}\right)^{k/(n+1)} = c_1 t B \left(\frac{B}{A}\right)^{(k-n-1)/(n+1)} \leq c_1 t B$$

because B 2 A and K 2 ?z + 1.

Choosing cx = ~1 tB we arrive at a contradiction so that there ate no (% f 1) numbers xi satisfying (15) for this value of a. Therefore, from (16):

$$m_1 \leq \frac{c_1 tB}{A}$$
,

which proves Lemma 1.

Lemma 2 (complex case): Let A and B be given positive numbers with BJA. Let P(X) be a polynomial of degree +z in x with I~(o)~>A' whete kzn+l. Then for all complex x there exists an absolute constant C' such that the twodimensional measure ~2 of the set in complex x for which jxi<t and ]\$(x)I<B~ is:

$$m_2 \leq \frac{-c't^2B}{A}.$$

Proof: As in the proof of Lemma 1 we choose (1% t 1) numbers X; but now we demand that these numbers satisfy the conditions :

(17) 
$$\sqrt{\frac{\alpha t}{A}} < |x_i| < t; |x_{i+1}| - |x_i| > \frac{\alpha^{(\bullet)}}{nA}; |p(x_i)| < B^k,$$

where ~1 is a positive number to be determined presently. If we cannot find (~2 t 1) such numbers, then all the numbers x for which / fi (x) j<Bk are concentrated, at most, in n rings of width 2 and outer radius 2 t, so that, in this case :

(18) 
$$m_2 \leq n \cdot 2\pi \frac{\alpha}{nA} t = 2\pi \frac{\alpha t}{A}.$$

Proceeding as in the proof of Lemma 1, we find that if (H f 1) numbers X; satisfying (17) exist then :

$$A^{k} < t^{n+1} \cdot \sqrt{\frac{A}{\alpha t}} \cdot B^{k} \cdot \frac{n^{n}}{\left\{\left[\frac{n+1}{2}\right]!\right\}^{2}} \cdot \frac{A^{n}}{\alpha^{n}}$$

Let ~2 be the upper bound of inequaiity yields : i/in+%> I , then the above

$$\alpha < c_2 t A \left(\frac{B}{A}\right)^{k/(n+1/2)} = c_2 t B \left(\frac{B}{A}\right)^{(k-n-1/2) / (n+1/2)} \le c_2 t B$$

as before.

Choosing fi = ~2 tB we arrive at a contradiction so that there are no (n -/- 1) numbers xi satisfying (17) for this value of CX. Therefore, from (18):

$$m_2 \leq \frac{2\pi c_2 t^2 B}{A},$$

which proves Lemma 2.

<sup>\*</sup> We could replace this inequality by 1 x;+~ -xi 1 > ~/n/l, then by slightly longer computation we would obtain m2 < r"tBIA.

### 10. Proof of Theorem II.

We consider the sequence of polynomials

$$f_k(x) = \frac{1}{x} f_k(x),$$

Let V&k be the degree in x of fik (x) . If f2 f 0 then, by (6), ?zk 2 h -- 2 If fz = 0 the degree 7% is still smaller. In all cases k>% f 1 and Lemmas 1 and 2 are applicable. As fk (0) - 0 (for k .\ I), we see that :

$$p_k(0) = f'_k(0)$$
 (for  $k \ge 2$ ).

k=m Our assumption is that the series 1 f'k (O)z" diverges for all k=2 zf 0, that is that, for any given /f >0 we have:

$$|p_k(0)| > A^k$$
,

for infinitely many k.

Let B be any given positive number. Choose an increasing sequence of positive numbers A, tending to infinity with 4 and such that B<A,<Az<... . It results from our assumption that, given any 4, an integer k, can be found such that:

$$| p_{k_1}(0) > A_q^{k_q}$$
.

We have to prove that, given B, the one- (or two-) dimensional measure +%I {or nz?) of the set in real (or complex) x for which :

$$\underbrace{\lim_{q \to \infty} | f_{k_q}(x)|^{1/k_q}} < B$$

is zero.

It suffices to show this for x <t. Let Sj"L (or S'p',) denote that set in real (or complex) ?L for which ' \$k4 (x) < Bkq. Then, by onr Lemmas :

$$m_1(S_{t,B}^{(q)}) \leq \frac{cBt}{A_q} \; ; \; m_2(S_{t,B}^{(q)}) \leq \frac{c'Bt^2}{A_q}$$

If x satisfies inequality (19) then XE .St"jB (or x E S'j"),) for all but a finite number of 4, so that:

(20) 
$$x \in \bigcup_{l=1}^{l=\infty} \bigcap_{q=l}^{q=\infty} S_{t,B}^{(q)} \quad \text{(or } x \in \bigcup_{l=1}^{l=\infty} \bigcap_{q=l}^{q=\infty} S_{t,B}^{(q)} ).$$

But as  $A_q \to \infty$  we have  $m_1(S_{t,B}^{(q)}) \to 0$  (or  $m_2(S_{t,B}^{(q)}) \to 0$ ). Thus the measure of the sets in x satisfying (20) is zero.

#### 11. General remarks.

Lemmas I and II are akin to H. Cartan's theorem [2]:

Let  $h(z) = \prod_{j=1}^n (z-z_j)$  be a polynomial and H>0 any given positive number. Then  $|f(z)| \ge \left(\frac{H}{e}\right)^n$  everywhere except in a set covered by, at most, n circles of radius  $r_1, r_2, \ldots, r_n$  such that  $\sum_{i=1}^n r_i \le 2H$ .

Our lemmas can be modified in many ways. In particular in Lemma II it is possible to obtain  $m_2 \le \frac{c''tB}{A}$  instead of our  $m_2 \le \frac{c't^2B}{A}$ . We have prefered giving the weaker result, which is sufficient for our purposes, because the proof of Lemma II then becomes a repetition of that of Lemma I and is shorter. Similarly if we had taken k = n + 1 instead of  $k \ge n + 1$  the condition A > B could be discarded. However, we needed the case k > n + 1 because when  $f_2 = 0$ , the polynomials

$$p_k(x) = \frac{1}{x} f_k(x)$$

are of degree n < k - 1.

Our main theorem has been surmised for some time. An attempt to prove it, by using a majorating function, which failed, is described by M. Levin [6].

To G. Szekeres [7] is due a detailed study of the structure of iteration which may yield further results connected with the problem of analyticity. This paper also includes an ample bibliography of the subject.

The authors have vainly attempted, together with G. Szekeres, to give an answer to the following question:

If F(z) admits iterates in the set S but has no analytic iterate, can S be dense on the real axis (or in the complex plane)?

This question is still open. Our Main Theorem only shows that the Set s is then of one-dimensional (or two-dimensional) measure 0. The only known result in the field is due to I. N. Barker [I] to the effect that, for the particular function F (z) = 8" - 1 , the set S on the real axis reduces to the set of inregers.

### BIBLiOGRAPHY

- 1. I. N. Baker, Zusammensetzungen ganzer Functionen, n-I&. Zeitschr. Bd. F9, pp. 121 -1G3 (1056).
  - 2. H. C a r t a n, Ann. Sci. E&e Norm. S@. (1928).
  - 3. E. J a b o t i n s k y, C. R. AcaL% Sci. Paris, 221, pp. 323 -324 (1947).
- 4. E. J a b o t i n s 1: y, Technion, Israel lnsr. of Techn. Sci. Publ., 6 (1954/S) pp. 68-80.
- 5. G. K o e n i g s, Recherches sur les inte'grales de certaines equations fonctionnelles. Ann. Sci. Ecole ,Vorm. Sup. (3), Supp. 3-41, 18Yl.
  - 6. hi. L e wi n, MSc. Thesis, Israel Institute of Techno!ogy, 1060.
- 7. G. S z eke r e s, Regular iteration of real and complex functions. Arta math., vol 100, pp. 203-258.

Department of Mathematics JsraeI Institute of Technology Haifa, Israel

(Received October 24, 1960)