# Chapter 5

# Linear forms in logarithms

#### Literature:

A. Baker, Transcendental Number Theory, Cambridge University Press, 1975. T.N. Shorey, R. Tijdeman, Exponential Diophantine equations, Cambridge University Press, 1986; reprinted 2008.

# 5.1 Lower bounds for linear forms in logarithms

We recall Baker's transcendence result from the previous chapter. As before, e <sup>z</sup> = P<sup>∞</sup> <sup>k</sup>=0 z <sup>k</sup>/k!.

Theorem 5.1 (A. Baker, 1966). Let α1, . . . , α<sup>m</sup> ∈ Q\{0, 1}, γ ∈ Q and β1, . . . , β<sup>m</sup> ∈ Q \ {0}. For i = 1, . . . , n let log α<sup>i</sup> be a solution of e <sup>z</sup> = α<sup>i</sup> and assume that

log α1, . . . , log α<sup>m</sup> are linearly independent over Q.

Then γ + β<sup>1</sup> log α<sup>1</sup> + · · · + β<sup>m</sup> log α<sup>m</sup> 6= 0.

One may ask about quantitative versions of this theorem, i.e., can we give a strictly positive lower bound for the absolute value of the left-hand side? In 1967, Baker indeed obtained such a lower bound, which we conveniently refer to as a 'lower bound for a linear form in logarithms'. Baker's lower bound turned out to be an extremely powerful tool, not only in transcendence theory, but also in applications

which have nothing to do with transcendence, such as Diophantine equations and Gauss' class number 1 problem. For this reason, Baker's lower bound from 1967 was improved first by Baker himself and subsequently by many others. We will give some applications to certain Diophantine equations.

We recall a lower bound for linear forms in logarithms by Baker from 1975. In Chapter 3 we defined the height H(α) of α ∈ Q as the maximum of the absolute values of the coefficients of the primitive minimal polynomial F<sup>α</sup> of α.

Theorem 5.2 (A. Baker, 1975). Let α1, . . . , α<sup>m</sup> ∈ Q \ {0, 1} and γ, β1, . . . , β<sup>m</sup> ∈ Q. For i = 1, . . . , n, let log α<sup>i</sup> be any solution of e <sup>z</sup> = α<sup>i</sup> . Assume that

$$\Lambda := \gamma + \beta_1 \log \alpha_1 + \dots + \beta_m \log \alpha_m \neq 0.$$

Then

$$|\Lambda| \geqslant (eB)^{-C}$$

where B = max(H(γ), H(β1), . . . , H(βm)), and where C is an effectively computable positive number depending on m, on the degrees of γ, β1, . . . , βm, on the degrees and heights of α1, . . . , αm, and on the choices of log α1, . . . , log αm.

The assertion that C is effectively computable means that by going through the proof of Theorem 5.2 one can compute an explicit value of C.

For our applications, we restrict ourselves to the case that γ = 0 and β<sup>i</sup> = b<sup>i</sup> ∈ Z for i = 1, . . . , m. In that case, we can get rid of the logarithms.

Corollary 5.3. Let α1, . . . , α<sup>m</sup> ∈ Q \ {0, 1} and let b1, . . . , b<sup>m</sup> ∈ Z such that

$$\alpha_1^{b_1} \cdots \alpha_m^{b_m} \neq 1.$$

Then

$$|\alpha_1^{b_1} \cdots \alpha_m^{b_m} - 1| \geqslant (eB)^{-C'},$$

where B := max(|b1|, . . . , |bm|) and where C 0 is an effectively computable positive number depending only on m and on the degrees and heights of α1, . . . , αm.

Proof. For the logarithm of a complex number z we choose log z = log |z| + i · arg z with −π < arg z 6 π. With this choice of log we have

$$\log(1+z) = \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n} \cdot z^n \text{ for } z \in \mathbb{C} \text{ with } |z| < 1.$$

Using this power series expansion, one easily shows that

$$|\log(1+z)| \le |z|(1+|z|+|z|^2+\cdots) \le 2|z| \text{ for } z \in \mathbb{C} \text{ with } |z| \le \frac{1}{2}.$$

We apply this with  $z := \alpha_1^{b_1} \cdots \alpha_m^{b_m} - 1$ . If |z| > 1/2 we have something much stronger than the lower bound we want to deduce, so we suppose that  $|z| \leq 1/2$ . We have to estimate from below  $|\log(1+z)|$ .

Recall that the complex logarithm is additive only modulo  $2\pi i$ . That is,

$$\log(1+z) = b_1 \log \alpha_1 + \dots + b_m \log \alpha_m + 2k\pi i = b_1 \log \alpha_1 + \dots + b_m \log \alpha_m + 2k \log(-1)$$

for some  $k \in \mathbb{Z}$ , since  $\log(-1) = \pi i$ . Applying Theorem 5.2 we get

$$|\log(1+z)| \geqslant \left(e \max(B, |2k|)\right)^{-C_1}$$

where  $C_1$  is an effectively computable constant depending only on m and  $\alpha_1, \ldots, \alpha_m$ . Since  $|\log(1+z)| \leq 2|z| \leq 1$  we have

$$|2k\pi i| \le 1 + \sum_{j=1}^{m} |\log \alpha_j| \cdot |b_j| \le C_2 B$$
 with  $C_2 := 1 + \sum_{j=1}^{m} |\log \alpha_j|$ .

Hence  $|2k| \leq C_2 B$  and so  $|\log(1+z)| \geq (eC_2 B)^{-C_1}$ . This implies

$$|z| \geqslant \frac{1}{2} (eC_2B)^{-C_1} \geqslant (eB)^{-C'}$$

for a suitable C', as required.

We should mention that although the proof of Corollary 5.3 uses techniques from transcendence theory, the result itself has nothing to do anymore with transcendence: it is an inequality for algebraic numbers!

For completeness, we give a completely explicit version of Corollary 5.3 in the case that  $\alpha_1, \ldots, \alpha_m$  are rational numbers. Recall that the height of a rational number a = x/y with  $x, y \in \mathbb{Z}$  coprime, is given by  $H(a) := \max(|x|, |y|)$ .

**Theorem 5.4** (Matveev, 2000). Let  $a_1, \ldots, a_m$  be non-zero rational numbers and let  $b_1, \ldots, b_m$  be integers such that

$$a_1^{b_1}\cdots a_m^{b_m}\neq 1.$$

Then  $|a_1^{b_1} \cdots a_m^{b_m} - 1| \ge (eB)^{-C'}$ , where

$$B = \max(|b_1|, \dots, |b_m|), \quad C' = \frac{1}{2}e \cdot m^{4.5}30^{m+3} \prod_{j=1}^m \max(1, \log H(a_j)).$$

To illustrate the power of the above results we give a quick application.

Corollary 5.5. let a, b be integers with a > 2, b > 2. Then there is an effectively computable number C<sup>1</sup> > 0, depending only on a, b, such that for any two positive integers m, n with a <sup>m</sup> 6= b n ,

$$|a^m - b^n| \geqslant \frac{\max(a^m, b^n)}{(e \max(m, n))^{C_1}}.$$

Consequently, for any non-zero integer k, there exists an effectively computable number C2, depending on a, b, k such that if m, n are positive integers with a <sup>m</sup> − b <sup>n</sup> = k, then m, n 6 C2.

Proof. Let m, n be positive integers. Put B := max(m, n). Assume without loss of generality that a <sup>m</sup> > b<sup>n</sup> . By Corollary 5.3 or Theorem 5.4 we have

$$|1 - b^n a^{-m}| \geqslant (eB)^{-C_1},$$

where C<sup>1</sup> is an effectively computable number depending only on a, b. Multiplying with a <sup>m</sup> gives our first assertion.

Now let m, n be positive integers with a <sup>m</sup> − b <sup>n</sup> = k. Put again B := max(m, n). Since a, b > 2 we have a <sup>m</sup> > 2 <sup>m</sup>, b <sup>n</sup> > 2 n , hence a <sup>m</sup> = max(a <sup>m</sup>, b<sup>n</sup> ) > 2 <sup>B</sup>. So,

$$|k| \geqslant 2^B \cdot (eB)^{-C_1}.$$

This proves that B is bounded above by an effectively computable number depending on a, b, k.

In the exercise section you will be asked to work out an explicit example.

In 1844, Catalan conjectured that the equation in four unknowns,

$$x^m - y^n = 1$$
 in  $x, y, m, n \in \mathbb{Z}$  with  $x, y, m, n \geqslant 2$ 

has only one solution, that is, 3<sup>2</sup>−2 <sup>3</sup> = 1. In 1976, as one of the striking consequences of the results on linear forms in logarithms mentioned above, Tijdeman proved that there is an effectively computable constant C, such that for every solution (x, y, m, n) of Catalan's equation, one has x <sup>m</sup>, y<sup>n</sup> 6 C. The constant C can be computed but it is extremely large. Several people tried to prove Catalan's conjecture, on the one hand by reducing Tijdeman's constant C using sharper linear forms in logarithm estimates, on the other hand by showing with techniques from algebraic number theory that  $x^m, y^n$  have to be very large as long as  $(x^m, y^n) \neq (3^2, 2^3)$ , and finally using heavy computations. This didn't lead to success. In 2000 Mihailescu managed to prove Catalan's conjecture by an algebraic method which is completely independent of linear forms in logarithms.

We give another application. Consider the sequence  $\{a_n\}$  with  $a_n = 2^n$  for  $n = 0, 1, 2, \ldots$  Note that  $a_n - a_{n-1} = \frac{1}{2}a_n$ . Similarly, we may consider the increasing sequence  $\{a_n\}$  of numbers which are all composed of primes from  $\{2, 3\}$ , i.e.,  $1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 32, \ldots$  and ask how the gap  $a_n - a_{n-1}$  compares with  $a_n$  as  $n \to \infty$ . More generally, we may take a finite set of primes and ask this question about the sequence of consecutive integers composed of these primes.

**Theorem 5.6** (Tijdeman, 1974). Let  $S = \{p_1, \ldots, p_t\}$  be a finite set of distinct primes, and let  $a_0 < a_1 < a_2 < \cdots$  be the sequence of consecutive positive integers composed of primes from S. Then there are effectively computable positive numbers  $c_1, c_2$ , depending on  $t, p_1, \ldots, p_t$ , such that

$$a_n - a_{n-1} \geqslant \frac{a_n}{c_1(\log a_n)^{c_2}}$$
 for  $n = 1, 2, \dots$ 

*Proof.* let  $n \ge 1$ . We have  $a_n = p_1^{k_1} \cdots p_t^{k_t}$ , and  $a_{n-1} = p_1^{l_1} \cdots p_t^{l_t}$  with non-negative integers  $k_i, l_i$ . By Corollary 5.3,

$$\left|1 - \frac{a_{n-1}}{a_m}\right| = \left|1 - p_1^{l_1 - k_1} \cdots p_t^{l_t - k_t}\right| \geqslant (eB)^{-C},$$

where  $B := \max(|l_1 - k_1|, \dots, |l_t - k_t|)$  and C is effectively computable and depends only on  $t, p_1, \dots, p_t$ . Note that

$$k_i \leqslant \frac{\log a_n}{\log p_i} \leqslant \frac{\log a_n}{\log 2}, \quad l_i \leqslant \frac{\log a_{n-1}}{\log p_i} \leqslant \frac{\log a_n}{\log 2} \quad \text{for } i = 1, \dots, t,$$

hence  $B \leq \log a_n / \log 2$ . It follows that  $a_n - a_{n-1} \geq a_n (e \log a_n / \log 2)^{-C}$ .

### 5.2 Dirichlet's Unit Theorem

We want to apply the results from the previous section to certain Diophantine equations, and for this, we need some facts on units in algebraic number fields.

Let K be an algebraic number field of degree d. Recall that K has precisely d embeddings in C. An embedding σ of K in C is called real if σ(K) ⊂ R, and complex otherwise. If σ is a complex embedding of K, then so is σ : x 7→ σ(x), i.e., the composition of σ and complex conjugation. Hence the complex embeddings of K occur in complex conjugate pairs {σ, σ}, and so, the number of complex embeddings of K is even. Let us denote by r<sup>1</sup> the number of real embeddings of K, and by 2r<sup>2</sup> the number of complex embeddings of K. Thus,

$$r_1 + 2r_2 = d.$$

Further, we order the embeddings σ1, . . . , σ<sup>d</sup> of K in such a way that

$$\sigma_1, \ldots, \sigma_{r_1}$$
 are the real embeddings,

$$\sigma_{r_1+r_2+1}=\overline{\sigma_{r_1+1}},\ldots,\sigma_{r_1+2r_2}=\overline{\sigma_{r_1+r_2}}.$$

We denote as usual by O<sup>K</sup> the ring of integers of K, and by O<sup>∗</sup> <sup>K</sup> the group of units of OK. Further, we define the norm and house of α ∈ O<sup>K</sup> by respectively,

$$N_{K/\mathbb{Q}}(\alpha) := \sigma_1(\alpha) \cdots \sigma_d(\alpha), \quad |\overline{\alpha}| := \max_{1 \leq i \leq d} |\sigma_i(\alpha)|.$$

Recall that the norm is multiplicative, and that NK/<sup>Q</sup>(α) ∈ Z for α ∈ OK.

**Lemma 5.7.** Let 
$$\alpha \in O_K$$
. Then  $\alpha \in O_K^* \iff N_{K/\mathbb{Q}}(\alpha) = \pm 1$ .

Proof. =⇒. Let α ∈ O<sup>∗</sup> <sup>K</sup>. Then α, α<sup>−</sup><sup>1</sup> ∈ OK. Hence NK/<sup>Q</sup>(α) ∈ Z, NK/<sup>Q</sup>(α −1 ) ∈ Z. But the product of these two integers is NK/<sup>Q</sup>(1) = 1, hence both integers are ±1.

⇐=. Suppose σ<sup>1</sup> = id. Then α <sup>−</sup><sup>1</sup> = ± Q<sup>d</sup> <sup>i</sup>=2 σi(α) is an algebraic integer in K, hence in OK. So α ∈ O<sup>∗</sup> K.

To study the units of OK, it will be useful to consider the logarithms of the absolute values of their conjugates. More precisely, we consider the map

$$\stackrel{\longrightarrow}{\log}: \mathcal{O}_K^* \to \mathbb{R}^d: \varepsilon \mapsto (\log |\sigma_1(\varepsilon)|, \dots, \log |\sigma_d(\varepsilon)|).$$

This is clearly a group homomorphism from O<sup>∗</sup> <sup>K</sup> with multiplication to R <sup>d</sup> with addition. For ε ∈ O<sup>∗</sup> <sup>K</sup> we have

$$\log |\sigma_{r_1+r_2+i}(\varepsilon)| = \log |\sigma_{r_1+i}(\varepsilon)| \text{ for } i = 1, \dots, r_2,$$

$$\sum_{i=1}^d \log |\sigma_i(\varepsilon)| = \log |N_{K/\mathbb{Q}}(\varepsilon)| = 0,$$

so  $\log \operatorname{maps} O_K^*$  to the linear subspace H of  $\mathbb{R}^d$ , consisting of the vectors  $\mathbf{x} = (x_1, \ldots, x_d) \in \mathbb{R}^d$  satisfying the equations

$$x_{r_1+r_2+1} = x_{r_1+1}, \dots, x_{r_1+2r_2} = x_{r_1+r_2}, \ x_1 + \dots + x_d = 0.$$

Notice that H has dimension  $r := d - (r_2 + 1) = r_1 + r_2 - 1$ .

The following result is known as Dirichlet's Unit Theorem. For a proof we refer to any textbook on algebraic number theory. A lattice in a real vector space V is an additive group

$$\{z_1\mathbf{a}_1+\cdots+z_m\mathbf{a}_m: z_1,\ldots,z_m\in\mathbb{Z}\}$$

where  $\{\mathbf{a}_1,\ldots,\mathbf{a}_m\}$  is a basis of V. We call  $\{\mathbf{a}_1,\ldots,\mathbf{a}_m\}$  also a basis of the lattice.

**Theorem 5.8** (Dirichlet). The image of  $\log$  is a lattice in H. The kernel of  $\log$  is the group  $U_K$  of roots of unity of K, and this group is finite.

Choose units  $\varepsilon_1, \ldots, \varepsilon_r$  such that  $\log(\varepsilon_1), \ldots, \log(\varepsilon_r)$  form a basis of the lattice  $\log(O_K^*)$  (we call such  $\varepsilon_1, \ldots, \varepsilon_r$  a system of fundamental units for K). Then for every  $\varepsilon \in O_K^*$ , there are unique integers  $b_1, \ldots, b_r$  such that

$$\overrightarrow{\log}(\varepsilon) = b_1 \overrightarrow{\log}(\varepsilon_1) + \dots + b_r \overrightarrow{\log}(\varepsilon_r)$$

Hence  $\varepsilon \in O_K^*$  can be expressed uniquely as

(5.1) 
$$\zeta \varepsilon_1^{b_1} \cdots \varepsilon_r^{b_r} \text{ with } \zeta \in U_K, \ b_1, \dots, b_r \in \mathbb{Z}.$$

We deduce some consequences.

**Lemma 5.9.** There is an effectively computable number C > 0 depending on  $K, \varepsilon_1, \ldots, \varepsilon_r$ , such that for every  $\varepsilon \in O_K^*$  we have

$$\max(|b_1|, \dots, |b_r|) \leqslant C \cdot \log |\overline{\varepsilon}|,$$

where  $b_1, \ldots, b_r$  are the integers defined by (5.1).

*Proof.* From  $\varepsilon = \zeta \varepsilon_1^{b_1} \cdots \varepsilon_r^{b_r}$  we deduce

$$\log |\sigma_i(\varepsilon)| = \sum_{j=1}^r b_j \log |\sigma_i(\varepsilon_j)| \quad (i = 1, \dots, d)$$

or in matrix notation

$$\begin{pmatrix} \log |\sigma_1(\varepsilon_1)| & \cdots & \log |\sigma_1(\varepsilon_r)| \\ \vdots & & \vdots \\ \vdots & & \vdots \\ \log |\sigma_d(\varepsilon_1)| & \cdots & \log |\sigma_d(\varepsilon_r)| \end{pmatrix} \cdot \begin{pmatrix} b_1 \\ \vdots \\ b_r \end{pmatrix} = \begin{pmatrix} \log |\sigma_1(\varepsilon)| \\ \vdots \\ \log |\sigma_d(\varepsilon)| \end{pmatrix}.$$

The matrix has rank  $r = \dim H$  since its columns form a basis of H. So we can select r rows, say with indices  $i_1, \ldots, i_r$ , which form an invertible  $r \times r$ -matrix. Denote by  $\Omega$  the inverse of this matrix, and let  $\Omega = (a_{ij})_{i,i=1,\ldots,r}$ . Then

$$b_i = \sum_{j=1}^r a_{ij} \log |\sigma_{i_j}(\varepsilon)|$$
 for  $i = 1, \dots, r$ .

Note that the terms  $a_{ij}$  are determined by K,  $\varepsilon_1, \ldots, \varepsilon_r$  and are effectively computable in terms of these quantities.

By Lemma 3.6 from Chapter 3 we have  $|\overline{\varepsilon}| \ge 1$  and by exercise 3.7 (i) from Chapter 3 we have  $|\sigma_j(\varepsilon)| \ge |\overline{\varepsilon}|^{1-d}$  for  $j = 1, \ldots, d$ . Hence

$$\left| \log |\sigma_j(\varepsilon)| \right| \leq d \log |\varepsilon| \text{ for } j = 1, \dots, d.$$

Now an application of the triangle inequality gives

$$\max_{1 \le i \le r} |b_i| \le \left( \max_{1 \le i \le r} \sum_{j=1}^r |a_{ij}| \right) \cdot d \log |\overline{\varepsilon}| = C \cdot \log |\overline{\varepsilon}|.$$

The next lemma states that given  $\alpha \in O_K \setminus \{0\}$ , we can find  $\varepsilon \in O_K^*$  such that all conjugates of  $\varepsilon \alpha$  have about the same absolute value. Then the maximum of these absolute values, which is  $|\overline{\varepsilon \alpha}|$ , is about the d-th root of the product of these absolute values, which is  $|N_{K/\mathbb{Q}}(\varepsilon \alpha)| = |N_{K/\mathbb{Q}}(\alpha)|$  since  $N_{K/\mathbb{Q}}(\varepsilon) = \pm 1$ .

**Lemma 5.10.** There is an effectively computable number c > 1 with the following property: for every non-zero  $\alpha \in O_K$  there is  $\varepsilon \in O_K^*$  such that

(5.2) 
$$c^{-1}|N_{K/\mathbb{Q}}(\alpha)|^{1/d} \leqslant |\overline{\varepsilon}\alpha| \leqslant c|N_{K/\mathbb{Q}}(\alpha)|^{1/d}.$$

Proof. In general, if L is a lattice in H, then for every point  $\mathbf{x} \in H$  there is a point  $\mathbf{u} \in L$  such that  $\|\mathbf{u} - \mathbf{x}\|_2 \leq c(L)$  for some number c(L) depending only on L. This c(L) can be computed in terms of a basis of L. By applying this with  $L = \log(O_K^*)$ , we see that there is an effectively computable number  $c_1 > 0$ , depending on the lattice  $\log(O_K^*)$ , such that for every  $\mathbf{x} \in H$  there is  $\varepsilon \in O_K^*$  with  $\|\mathbf{x} - \log(\varepsilon)\|_2 \leq c_1$ . This implies

$$|x_i - \log |\sigma_i(\varepsilon)|| \le c_1 \text{ for } i = 1, \dots, d,$$

where  $\mathbf{x} = (x_1, \dots, x_d)$ . We apply this with

$$x_i := -\log |\sigma_i(\alpha)| + \frac{1}{d} \log |N_{K/\mathbb{Q}}(\alpha)| \quad (i = 1, \dots, d).$$

With these  $x_i$ , the point  $\mathbf{x}$  is easily seen to lie in H. It follows that there is  $\varepsilon \in O_K^*$  such that

$$\left| \log |\sigma_i(\varepsilon)| + \log |\sigma_i(\alpha)| - \frac{1}{d} \log |N_{K/\mathbb{Q}}(\alpha)| \right| \leqslant c_1 \text{ for } i = 1, \dots, d,$$

i.e.,

$$\left| \log |\sigma_i(\varepsilon \alpha)| - \frac{1}{d} \log |N_{K/\mathbb{Q}}(\alpha)| \right| \leqslant c_1 \text{ for } i = 1, \dots, d.$$

Choosing i with  $|\overline{\varepsilon\alpha}| = |\sigma_i(\varepsilon\alpha)|$ , we get (5.2) with  $c := e^{c_1}$ .

Corollary 5.11. Given  $\alpha \in O_K \setminus \{0\}$ , one can effectively determine a finite set of divisors  $\gamma_1, \ldots, \gamma_m$  of  $\alpha$  in  $O_K$  such that for each divisor  $\beta$  of  $\alpha$  in  $O_K$  there are  $\varepsilon \in O_K^*$  and  $i \in \{1, \ldots, m\}$  such that  $\beta = \varepsilon \gamma_i$ .

*Proof.* Let  $\beta$  be a divisor of  $\alpha$ . Then  $N_{K/\mathbb{Q}}(\beta)$  divides  $N_{K/\mathbb{Q}}(\alpha)$ . By the previous lemma, there is  $\varepsilon \in O_K^*$ , such that

$$|\varepsilon\beta| \leqslant c|N_{K/\mathbb{Q}}(\beta)|^{1/d} \leqslant c|N_{K/\mathbb{Q}}(\alpha)|^{1/d}$$

By exercise 3.6 (ii) from Chapter 3, there are only finitely many algebraic integers  $\gamma$  of degree at most d and house at most  $c|N_{K/\mathbb{Q}}(\alpha)|^{1/d}$ . This implies that there are at most finitely many  $\gamma \in O_K$  with

$$|\gamma| \leqslant c |N_{K/\mathbb{Q}}(\alpha)|^{1/d}$$
.

 $<sup>^{1}</sup>$ Much of basic algebraic number theory can be made constructive. With this constructive algebraic number theory one can in particular compute a system of fundamental units for K once K is given in some explicit way that it can serve as input for an algorithm. It would go too far here to discuss the details.

Using constructive algebraic number theory, we can effectively determine these, and check for each of these γ whether it divides α in OK. Let {γ1, . . . , γm} be the set of divisors of α among these γ. Then εβ ∈ {γ1, . . . , γm}, i.e., β = ε <sup>−</sup><sup>1</sup>γ<sup>i</sup> for some i.

# 5.3 Unit equations and Thue equations

Let K be an algebraic number field. We consider the so-called unit equation

(5.3) 
$$\alpha x + \beta y = 1 \text{ in } x, y \in O_K^*,$$

where α, β ∈ K<sup>∗</sup> .

Theorem 5.12. Eq. (5.3) has at most finitely many solutions, and these can be determined effectively.

In 1921, Siegel proved that (5.3) has only finitely many solutions, but his proof is ineffective, in the sense that it shows only that there are only finitely many solutions, but it does not give a method how to determine them. Our proof, based on lower bounds for linear forms in logarithms, does give a method to determine the solutions. This effective proof is already implicit in work of Baker from the 1960's. Gy˝ory (1978) made this explicit.

Proof. Let (x, y) be a solution of (5.3). By (5.1), there are ζ1, ζ<sup>2</sup> ∈ UK, as well as a1, . . . , ar, b1, . . . , b<sup>r</sup> ∈ Z, such that

$$x = \zeta_1 \varepsilon_1^{a_1} \cdots \varepsilon_r^{a_r}, \quad y = \zeta_2 \varepsilon_1^{b_1} \cdots \varepsilon_r^{b_r}.$$

Thus,

$$\alpha \zeta_1 \varepsilon_1^{a_1} \cdots \varepsilon_r^{a_r} + \beta \zeta_2 \varepsilon_1^{b_1} \cdots \varepsilon_r^{b_r} = 1.$$

We assume without loss of generality that B := max(|a1|, . . . , |br|) = |br|. We estimate from above and below,

$$\Lambda_i := |\sigma_i(\alpha)\sigma(\zeta_1)\sigma_i(\varepsilon_1)^{a_1}\cdots\sigma_i(\varepsilon_r)^{a_r} - 1| = |\sigma_i(\beta)\sigma_i(y)|$$

for a suitable choice of i.

In fact, let |σi(y)| be the smallest, and |σ<sup>j</sup> (y)| = y the largest among |σ1(y)|, . . . , |σd(y)|. Then by Lemma 5.7,

$$|\sigma_i(y)|^{d-1} \cdot |\overline{y}| \leqslant 1.$$

Subsequently, by Lemma 5.9 we have e <sup>B</sup> 6 y <sup>C</sup>, hence

$$|\sigma_i(y)| \leqslant \overline{y}^{-1/(d-1)} \leqslant e^{-(B/C(d-1))}$$
.

This leads to

$$\Lambda_i \leqslant |\sigma_i(\beta)| e^{-(B/C(d-1))}$$
.

Since 1 − αx = βy 6= 0 we have Λ<sup>i</sup> 6= 0. So we can apply Corollary 5.3 and obtain |Λ<sup>i</sup> | > (eB) −C<sup>0</sup> for some effectively computable number C <sup>0</sup> depending on α, ε1, . . . , ε<sup>r</sup> and the finitely many roots of unity of K. Combining the upper and lower bound for |Λ<sup>i</sup> | derived above gives

$$(eB)^{-C'} \leqslant |\sigma_i(\beta)|e^{-B/C(d-1)}$$

and this leads to an effectively computable upper bound for B.

Remark. There are practical algorithms to solve equations of the type (5.3) which work well as long as the degree of the field K is not too large, and K has a system of fundamental units whose heights are not too large. These algorithms are based on lower bounds for linear forms in logarithms and the Lenstra-Lenstra-Lov´asz lattice basis reduction algorithm (LLL-algorithm). For instance, in 2000 Wildanger determined all solutions of the equation x+y = 1 in x, y ∈ O<sup>∗</sup> <sup>K</sup>, with K = Q(cos(2π/19)). This number field has degree 9 and all its embeddings are real. Thus, the unit group O<sup>∗</sup> <sup>K</sup> has rank 8.

In general, a form of degree d in n variables is a homogeneous polynomial F(X1, . . . , Xn) of degree d, i.e., a polynomial consisting of terms cX<sup>i</sup><sup>1</sup> 1 · · · X<sup>i</sup><sup>n</sup> <sup>n</sup> with i<sup>1</sup> + · · · + i<sup>n</sup> = d. Note that F(tX1, . . . , tXn) = t <sup>d</sup>F(X1, . . . , Xn). A binary form of degree d is a homogeneous polynomial of degree d in two variables, i.e.,

$$F(X,Y) = a_0 X^d + a_1 X^{d-1} Y + \dots + a_d Y^d.$$

Suppose that F has its coefficients in C, say. Let a<sup>r</sup> be the first non-zero coefficient of F from the left. We can factor the polynomial F(X, 1) as ar(X −α1) r1 · · ·(X −αt) rt , where α1, . . . , α<sup>t</sup> are distinct complex numbers, and the multiplicities r1, . . . , r<sup>t</sup> are positive integers with r<sup>1</sup> + · · · + r<sup>t</sup> = r. Then we get

(5.4) 
$$F(X,Y) = Y^d F(X/Y,1) = a_r Y^{d-r} (X - \alpha_1 Y)^{r_1} \cdots (X - \alpha_t Y)^{r_t}.$$

Thus, a binary form can be factored into linear forms.

A Thue equation is an equation of the shape

(5.5) 
$$F(x,y) = m \text{ in } x, y \in \mathbb{Z},$$

where F is a binary form with coefficients in Z and m is a non-zero integer. For binary forms of degree 1 or 2 this equation is very classical. The Norwegian mathematician A. Thue was the first to study such equations for binary forms F of degree larger than 2, thence the name 'Thue equation.'

In case that F is linear, equation (5.5) becomes

$$ax + by = m \text{ in } x, y \in \mathbb{Z}.$$

As is well-known, this equation has no solution if gcd(a, b) does not divide m, and infinitely many solutions if gcd(a, b) does divide m.

In case that F is quadratic, equation (5.5) specializes to

$$ax^2 + bxy + cy^2 = m.$$

If the discriminant D = b <sup>2</sup> − 4ac < 0 then this equation describes an ellipsis, and this has only finitely many points (x, y) ∈ Z <sup>2</sup> on it. In fact, these points may be determined by rewriting the equation as

$$a(x + (b/2a)y)^{2} + (|D|/4a)y^{2} = m.$$

This implies |y| 6 p |4am/D|, and thus one can find all solutions (x, y) by trying a finite number of possibilities. In case that D > 0 the equation may have infinitely many solutions, e.g., the Pell equation x <sup>2</sup>−dy<sup>2</sup> = 1 where d > 1 is a positive integer, not equal to a square. In fact it can be shown that if D = b <sup>2</sup> − 4ac > 0 and D is not a square, then ax<sup>2</sup> + bxy + cy<sup>2</sup> = m has either no, or infinitely many solutions.

Another special case is, where F may have arbitrary degree d but the coefficient a<sup>0</sup> of X<sup>d</sup> is 0. Then F is divisible by Y , so if (x, y) is a solution of (5.5), then y divides m. For each divisor y of m there are at most finitely many integers x with F(x, y) = m, which, if they exist, can be determined effectively.

We prove the following.

Theorem 5.13. Let F ∈ Z[X, Y ] be a binary form of degree d. Suppose that the coefficient of X<sup>d</sup> in F is non-zero and that F(X, 1) has at least three distinct zeros in C. Let m be a non-zero integer. Then the equation

(5.5) 
$$F(x,y) = m \text{ in } x, y \in \mathbb{Z}$$

has only finitely many solutions.

In 1909, Thue proved in an ineffective way that Eq. (5.5) has only finitely many solutions. We discuss Thue's proof in the next chapter. Here we give an effective and rather different proof, which uses Siegel's idea (1921) of reducing (5.5) to a unit equation. This proof is essentially the one given by Baker in 1967 for Theorem 5.13.

Proof. By assumption, F(X, Y ) = a0X<sup>d</sup> + · · · + adY <sup>d</sup> with a<sup>0</sup> 6= 0. We make a reduction to the case a<sup>0</sup> = 1. If (x, y) is a solution of (5.5), then, by multiplying with a d−1 0 ,

$$(a_0x)^d + a_1(a_0x)^{d-1}y + a_2a_0(a_0x)^{d-2}y^2 + \dots + a_da_0^{d-1}y^d = ma_0^{d-1}.$$

Thus, (a0x, y) satisfies a Thue equation F 0 (x 0 , y<sup>0</sup> ) = m<sup>0</sup> , where the coefficient of X<sup>d</sup> in F 0 is 1.

Henceforth, we consider again (5.5), but assume that the coefficient of X<sup>d</sup> in F is 1. Then

$$F(X,Y) = (X - \alpha_1 Y)^{r_1} \cdots (X - \alpha_t Y)^{r_t}$$

where α1, . . . , α<sup>t</sup> are pairwise distinct complex numbers, r1, . . . , r<sup>t</sup> > 0 and t > 3.

We want to reduce (5.5) to a unit equation. The crucial observation here is that the three linear forms in two variables X − αiY (i = 1, 2, 3) are linearly dependent over C. More precisely, we have Siegel's identity

$$(\alpha_2 - \alpha_3)(X - \alpha_1 Y) + (\alpha_3 - \alpha_1)(X - \alpha_2 Y) + (\alpha_1 - \alpha_2)(X - \alpha_3 Y) = 0.$$

This implies that if (x, y) ∈ Z 2 is a solution of (5.5), then

(5.6) 
$$\frac{\alpha_2 - \alpha_3}{\alpha_2 - \alpha_1} \cdot \frac{x - \alpha_1 y}{x - \alpha_3 y} + \frac{\alpha_3 - \alpha_1}{\alpha_2 - \alpha_1} \cdot \frac{x - \alpha_2 y}{x - \alpha_3 y} = 1.$$

Let K = Q(α1, . . . , αt). Then α1, . . . , α<sup>t</sup> ∈ O<sup>K</sup> since they are zeros of the monic polynomial F(X, 1) ∈ Z[X]. Let (x, y) ∈ Z <sup>2</sup> be a solution of (5.5). Then the numbers x − αiy (i = 1, 2, 3) divide m in OK. By Corollary 5.11, we have

$$x - \alpha_i y = \mu_i \varepsilon_i,$$

where µ<sup>i</sup> belongs to an effectively determinable finite set and ε<sup>i</sup> ∈ O<sup>∗</sup> <sup>K</sup> for i = 1, 2, 3. By substituting this into (5.6) we obtain

$$\left(\frac{\alpha_2 - \alpha_3}{\alpha_2 - \alpha_1} \cdot \frac{\mu_1}{\mu_3}\right) \cdot \frac{\varepsilon_1}{\varepsilon_3} + \left(\frac{\alpha_3 - \alpha_1}{\alpha_2 - \alpha_1} \cdot \frac{\mu_2}{\mu_3}\right) \cdot \frac{\varepsilon_2}{\varepsilon_3} = 1.$$

We may view this as a unit equation with unknowns ε1/ε3, ε2/ε3. We have only finitely many possibilities for each µ<sup>i</sup> which can be determined effectively, and by Theorem 5.12, for each choice of µ1, µ2, µ<sup>3</sup> we have only finitely possibilities for the pair (ε1/ε3, ε2/ε3) which can be determined effectively. Consequently, if (x, y) runs through the solutions of (5.5), then the quotient (x−α1y)/(x−α3y) = (µ1/µ3)(ε1/ε3) runs through a finite set which can be determined effectively. We can compute x/y from (x − α1y)/(x − α3y) and then x, y from y <sup>d</sup>F(x/y, 1) = F(x, y) = m. In this way, it follows that (5.5) has only finitely many solutions which can be determined effectively.

Remark. Since about 30 years, Thue equations can really be solved in practice, and several packages contain routines to solve Thue equations (KANT, Maple but to my knowledge not yet SAGE). These routines are based on lower bounds for linear forms in logarithms, and the LLL-algorithm.

We finish with stating, without proof, an effective finiteness result for the equation

$$(5.7) by^n = f(x) in x, y \in \mathbb{Z}.$$

where n > 2, b is a non-zero integer and f ∈ Z[X]. For n = 2 this is called a hyperelliptic equation and for n > 3 a superelliptic equation. Such equations can be reduced to unit equations or Thue equations.

Theorem 5.14 (Baker, 1968). Assume that f has no multiple zeros and that f has degree at least 2 if n > 3 and degree at least 3 if n = 2. Then (5.7) has only finitely many solutions, and its set of solutions can be determined effectively.

We consider a special case to illustrate the idea of the proof. Consider the equation

(5.8) 
$$y^3 = 2x(x-3) \text{ in } x, y \in \mathbb{Z}.$$

Let (x, y) be a solution of (5.8). The gcd of 2x and x−3 divides 6. So if p is a prime number > 5, then p divides at most one of 2x, x − 3 and if it divides one of these numbers, the exponent of p in the unique factorization of that number is divisible by 3. It follows that

$$2x = au^3, \quad x - 3 = bv^3$$

where ab is a third power, and both a and b are composed of primes from {2, 3}. In fact, we may assume that the exponents on 2, 3 in a, b are either 0,1, or 2, since powers 2<sup>3</sup><sup>k</sup> , 3<sup>3</sup><sup>l</sup> can be absorbed by u, v. Thus, a, b ∈ {±2 k3 l : k, l = 0, 1, 2}. Considering the solutions (x, y) of (5.8) with fixed a, b, we get a Thue equation

$$au^3 - 2bv^3 = 6.$$

By determining the solutions (u, v) for each of these Thue equations, we can determine the solutions of (5.8).

A similar approach can be followed for equations y <sup>n</sup> = f(x) with n > 3 if f does not have all its zeros in Q. Then f has all its zeros in some algebraic number field K, and we have to make a reduction to Thue equations of which the unknowns are taken from O<sup>K</sup> instead of Z. For such equations one has an effective finiteness result similar to Theorem 5.13. In the case n = 2, one can make a reduction only to Thue equations where the involved binary form has degree 2, and in this case, Thue's theorem is not applicable. Then one needs a more complicated argument, where one makes a reduction to a system consisting of two Thue equations of degree 2, which has only finitely many solutions. In one of the exercises in the exercise section you are asked to work out an example.

In 1976, Schinzel and Tijdeman obtained the surprising result that Eq. (5.7) has no solutions with y 6= 0, ±1 if n is too large.

Theorem 5.15 (Schinzel-Tijdeman, 1976). Let b be a non-zero integer and f(X) ∈ Z[X] a polynomial of degree at least 2 without multiple zeros. Then there is an effectively computable number C depending on f such that if by<sup>n</sup> = f(x) is solvable in x, y ∈ Z with y 6= 0, ±1, then n 6 C.

Again, in an exercise in the exercise section you will be asked to work out an example.

# 5.4 p-adic analogues

The results mentioned in Section 5.1 have so-called p-adic analogues. We give one example.

Recall that each non-zero rational number can be expressed uniquely as a product of prime powers. We may express this as

$$a = \pm \prod_{p \in \mathcal{P}} p^{\operatorname{ord}_p(a)},$$

where P is the set of prime numbers, and the exponents ordp(a) are integers, at most finitely many of which are non-zero. We define the p-adic absolute value of a by

$$|a|_p := p^{-\operatorname{ord}_p(a)} \text{ for } a \in \mathbb{Q}^*, \ |0|_p := 0.$$

For instance, −72/343 = −2 3 · 3 2 · 7 −3 , hence

$$|-72/343|_2 = 2^{-3}, |-72/343|_3 = 3^{-2}, |-72/343|_7 = 7^3.$$

Notice that for any prime number p we have

$$|ab|_p = |a|_p |b|_p$$
,  $|a+b|_p \leqslant \max(|a|_p, |b|_p)$  for  $a, b \in \mathbb{Q}$ .

The last inequality is called the strong triangle inequality or ultrametric inequality. In general, if a1, . . . , a<sup>r</sup> are rational numbers such that |a1|<sup>p</sup> > |a<sup>i</sup> |<sup>p</sup> for i = 2, . . . , r, then

$$(5.9) |a_1 + \dots + a_r|_p = |a_1|_p.$$

The strong triangle inequality implies that the p-adic absolute value | · |<sup>p</sup> defines a metric d<sup>p</sup> on Q, given by dp(x − y) := |x − y|p. Two numbers x, y ∈ Q are padically close, if dp(x − y) is small, which means that x − y = a/b where a, b are coprime integers and a is divisible by a high power of p. From topology it is known how to complete a metrical space, by considering the collection of all its Cauchy sequences, and identifying two such sequences if their difference converges to 0. The metrical completion of Q with metric d<sup>p</sup> is denoted Qp. As it turns out, addition and multiplication on Q can be extended to Q<sup>p</sup> (in a similar way as addition and multiplication on Q can be extended to R), and this makes Q<sup>p</sup> into a field, the field of p-adic numbers. In Diophantine approximation, |·|<sup>p</sup> and Q<sup>p</sup> have the same 'status' as the ordinary absolute value and R, and many results in Diophantine approximation and transcendence theory have analogues in the p-adic setting. For more on padic numbers, see for instance Neal Koblitz, p-adic Numbers, p-adic Analysis and Zeta-Functions, 2nd edition, Springer Graduate Texts in Mathematics, 1984.

To gave a flavour, we give an analogue of Corollary 5.3 in the case that α1, . . . , α<sup>m</sup> are rational numbers. There is a more general version for algebraic α1, . . . , α<sup>m</sup> but it requires more knowledge of algebraic number theory to state this.

Theorem 5.16. (Yu, 1986) Let p be a prime number, let a1, . . . , a<sup>m</sup> be non-zero rational numbers with |a<sup>i</sup> |<sup>p</sup> = 1 for i = 1, . . . , m. Further, let b1, . . . , b<sup>m</sup> be integers such that

$$a_1^{b_1} \cdots a_m^{b_m} \neq 1.$$

Put B := max(|b1|, . . . , |bm|). Then

$$|a_1^{b_1} \cdots a_m^{b_m} - 1|_p \geqslant (eB)^{-C}$$

where C is an effectively computable number depending on p, m and a1, . . . , am.

For m = 1 there is a sharper result which can be proved by elementary means (see exercise section). But for m > 2 the proof is very difficult. One may define padic logarithms and translate the theorem into a lower bound for the p-adic absolute value of a linear form in p-adic logarithms. We do not work this out.

We give an application. Let S = {p1, . . . , pt} be a finite set of prime numbers and define the multiplicative group of S-units

$$U_S := \{ \pm p_1^{z_1} \cdots p_t^{z_t} : z_1, \dots, z_t \in \mathbb{Z} \}.$$

Theorem 5.17. The equation

$$(5.10) x+y=1 in x, y \in U_S$$

has only finitely many solutions, and these can be determined effectively.

Proof. Let (x, y) be a solution of (5.10). We may write x = u/w, y = v/w where u, v, w are integers with gcd(u, v, w) = 1. Then

$$(5.11) u + v = w.$$

The integers u, v, w are composed of primes from S, and moreover, no prime divides two numbers among u, v, w since u, v, w are coprime. After reordering the primes p1, . . . , p<sup>t</sup> , we may assume that

$$u = \pm p_1^{b_1} \cdots p_r^{b_r}, \quad v = \pm p_{r+1}^{b_{r+1}} \cdots p_s^{b_s}, \quad w = \pm p_{s+1}^{b_{s+1}} \cdots p_t^{b_t},$$

where 0 6 r 6 s 6 t and the b<sup>i</sup> are non-negative integers (empty products are equal to 1; for instance if r = 0 then u = ±1). We have to prove that B := max(b1, . . . , bt) is bounded above by an effectively computable number depending only on p1, . . . , p<sup>t</sup> . We may clearly assume that B > 0, and after permuting u, v, w and changing their signs if necessary, that B = b<sup>t</sup> . Then using −(u/v) − 1 = −(w/v) we obtain

$$0 < |\pm p_1^{b_1} \cdots p_r^{b_r} p_{r+1}^{-b_{r+1}} \cdots p_s^{-b_s} - 1|_{p_t} = |w/v|_{p_t} = p_t^{-b_t} = p_t^{-B}.$$

From Theorem 5.16 we obtain that | · · · |<sup>p</sup><sup>t</sup> > (eB) <sup>−</sup><sup>C</sup>, where C is effectively computable in terms of p1, . . . , p<sup>t</sup> . Hence

$$(eB)^{-C} \leqslant p_t^{-B}.$$

So indeed, B is bounded above by an effectively computable number depending on p1, . . . , p<sup>t</sup> .

Remark. In his PhD-thesis from 1988, de Weger gave a practical algorithm, based on strong linear forms in logarithms estimates and the LLL-basis reduction algorithm, to solve equations of the type (5.10). As a consequence, he showed that the equation x + y = 1 has precisely 545 solutions in positive integers x, y ∈ U<sup>S</sup> with 0 < x 6 y, where S = {2, 3, 5, 7, 11, 13}.

Let K be an algebraic number field and let Γ be a finitely generated, multiplicative subgroup of K<sup>∗</sup> , i.e., there are γ1, . . . , γ<sup>t</sup> ∈ Γ such that every element of Γ can be expressed as

$$\zeta \gamma_1^{z_1} \cdots \gamma_t^{z_t}$$

where ζ is a root of unity in K, and z1, . . . , z<sup>t</sup> are integers. Further, let a, b be non-zero elements from K and consider the equation

$$(5.12) ax + by = 1 in x, y \in \Gamma.$$

The following result is a common generalization of both Theorems 5.12 and 5.17.

Theorem 5.18 (Gy˝ory, 1979). Equation (5.12) has only finitely many solutions, and these can be determined effectively in terms of K, γ1, . . . , γt.

In 1960, Lang gave an ineffective proof of this result, by combining earlier work of Siegel (1921), Mahler (1933) and Parry (1950). Gy˝ory's proof is based on Corollary 5.3 and a generalization of Theorem 5.16 for algebraic numbers.

# 5.5 Exercises

Exercise 5.1. A binary recurrence sequence in Z is a sequence U = {un} ∞ <sup>n</sup>=0 given by

- a binary recurrence relation u<sup>n</sup> = Aun−<sup>1</sup> + Bun−<sup>2</sup> (n > 2) with A, B ∈ Z, B 6= 0;
- initial values u0, u<sup>1</sup> ∈ Z, not both equal to 0;

Example. The Fibonacci sequence {Fn} ∞ <sup>n</sup>=0 where F<sup>n</sup> = Fn−<sup>1</sup> + Fn−<sup>2</sup> for n > 2, F<sup>0</sup> = 0, F<sup>1</sup> = 1.

The companion polynomial of U is given by F<sup>U</sup> (X) := X<sup>2</sup> − AX − B. The sequence U is called simple if A<sup>2</sup> + 4B 6= 0, i.e., if F<sup>U</sup> (X) = (X − α)(X − β) with distinct algebraic numbers α, β.

In the exercises below, U is a simple, binary recurrence sequence in Z.

- (i) Prove that there are γ1, γ<sup>2</sup> ∈ C such that u<sup>n</sup> = γ1α <sup>n</sup> + γ2β n for n > 0.
- (ii) Assume that A<sup>2</sup> + 4B > 0 (i.e., α, β ∈ R) and that α 6= ±β. Assume further that in (i) we have γ1γ<sup>2</sup> 6= 0. Prove that there are effectively computable numbers c > 0, n<sup>0</sup> such that |un| > c max(|α|, |β|) n for n > n0.
- (iii) Assume that A<sup>2</sup> + 4B < 0 (i.e., α, β ∈ C \ R and β = α) and that β/α is not a root of unity. Assume again that γ1γ<sup>2</sup> 6= 0.

Prove that there are effectively computable numbers n0, c1, c<sup>2</sup> > 0 such that

$$u_n \neq 0$$
,  $|u_n| \geqslant \frac{\max(|\alpha|, |\beta|)^n}{c_1 n^{c_2}}$  for  $n \geqslant n_0$ .

Hint. Divide by γ2β <sup>n</sup> and use a suitable lower bound for linear forms in logarithms.

Exercise 5.2. Let A, B, C be integers such that X<sup>3</sup> − AX<sup>2</sup> − BX − C is irreducible over Q and

$$X^{3} - AX^{2} - BX - C = (X - \alpha_{1})(X - \alpha_{2})(X - \alpha_{3})$$

where α1, α2, α<sup>3</sup> ∈ C are such that none of the quotients αi/α<sup>j</sup> (1 6 i < j 6 3) is a root of unity. Consider the third order linear recurrence sequence U = {un} ∞ <sup>n</sup>=0, given by

$$u_n = Au_{n-1} + Bu_{n-2} + Cu_{n-3} \quad (n \geqslant 3)$$

and initial values u0, u1, u<sup>2</sup> ∈ Z, not all zero.

(i) Prove that there exist algebraic numbers γ1, γ2, γ<sup>3</sup> such that

$$u_n = \gamma_1 \alpha_1^n + \gamma_2 \alpha_2^n + \gamma_3 \alpha_3^n \text{ for } n \geqslant 0.$$

- (ii) Prove that |α1| = |α2| = |α3| cannot hold.
- (iii) Prove that there exists an effectively computable number N, depending on A, B, C and on u0, u1, u2, such that if n is a non-negative integer with u<sup>n</sup> = 0 then n < N.

Hint. Assume that |α1| < |α3| as may be done, and consider (−γ2/γ3)(α2/α3) <sup>n</sup> −1.

Exercise 5.3. Let p1, . . . , ps, ps+1, . . . , p<sup>t</sup> be distinct prime numbers. Let A be the set of positive integers composed of primes from p1, . . . , ps, and B the set of positive integers composed of primes from ps+1, . . . , pt.

Prove that there exist positive numbers c1, c2, effectively computable in terms of p1, . . . , p<sup>t</sup> such that for every x ∈ A, y ∈ B we have

$$|x - y| \geqslant \frac{\max(x, y)}{c_1(\log \max(x, y))^{c_2}}.$$

Exercise 5.4. In 1995, Laurent, Mignotte and Nesterenko proved the following explicit estimate for linear forms in two logarithms. Let a1, a<sup>2</sup> be two positive rational numbers 6= 1. Further, let b1, b<sup>2</sup> be non-zero integers. Suppose that Λ := b<sup>1</sup> log a<sup>1</sup> − b<sup>2</sup> log a<sup>2</sup> 6= 0. Then

$$\log |\Lambda| \geqslant -24.34 \left( \max \left\{ \log \left( \frac{|b_1|}{\log H(a_2)} + \frac{|b_2|}{\log H(a_1)} \right) + 0.14, 21 \right\} \right)^2 \log H(a_1) \log H(a_2).$$

Using this estimate, compute an upper bound C, such that for all positive integers m, n with 97<sup>m</sup> − 89<sup>n</sup> = 8 we have m, n 6 C.

Hint. Use | log(1 + z)| 6 2|z| if |z| 6 1 2 . **Exercise 5.5.** Let  $F(X,Y) \in \mathbb{Z}[X,Y]$  be a positive definite binary form of degree  $d \geq 3$ , i.e., the coefficient of  $X^d$  is > 0 and the zeros of F(X,1) are all in  $\mathbb{C} \setminus \mathbb{R}$ . Prove, without using lower bounds for linear forms in logarithms, that for each positive integer m the equation F(x,y) = m has only finitely many solutions in  $x,y \in \mathbb{Z}$ . Describe a method to determine these solutions (in principle, it does't have to be practical).

**Exercise 5.6.** Let  $a_i, b_i, c_i$  (i = 1, 2) be integers with

$$a_1, b_1, c_1, a_2, b_2, c_2, a_1b_2 - a_2b_1, b_1c_2 - b_2c_1 \neq 0.$$

Prove that there are only finitely many triples  $(x, y, z) \in \mathbb{Z}^3$  satisfying the system of equations

$$(5.13) a_1 x^2 - b_1 z^2 = c_1, a_2 y^2 - b_2 z^2 = c_2.$$

**Hint.** Let  $K = \mathbb{Q}(\sqrt{a_1}, \sqrt{b_1}, \sqrt{a_2}, \sqrt{b_2})$ . Apply Theorem 5.12 and the ideas in the proof of Theorem 5.13 to the identities

$$\sqrt{b_2}(x\sqrt{a_1} + z\sqrt{b_1}) - \sqrt{b_1}(y\sqrt{a_2} + z\sqrt{b_2}) = x\sqrt{a_1b_2} - y\sqrt{a_2b_1},$$
$$\sqrt{b_2}(x\sqrt{a_1} - z\sqrt{b_1}) - \sqrt{b_1}(y\sqrt{a_2} - z\sqrt{b_2}) = x\sqrt{a_1b_2} - y\sqrt{a_2b_1}.$$

Then conclude that if (x, y, z) runs through the solutions of (5.13) then  $(x\sqrt{a_1} + z\sqrt{b_1})/(x\sqrt{a_1} - z\sqrt{b_1})$  runs through a finite set.

Exercise 5.7. Use Exercise 5.6 to prove that the equation

$$y^2 = x(2x - 3)(4x - 5)$$
 in  $x, y \in \mathbb{Z}$ 

has only finitely many solutions.

Exercise 5.8. (i) Prove that the equation

$$x^n - 2y^n = 1$$
 in  $x, y \in \mathbb{Z}$  with  $x \ge 2, y \ge 2$ 

has no solutions if n > 15000.

**Hint.** Applying the estimate of Laurent-Mignotte-Nesterenko from Exercise 5.4 to an appropriate linear form in two logarithms you will get a lower estimate depending on n and x, y. But you can derive also an upper estimate which depends on n, x, y. By comparing the two estimates, the dependencies on x, y will cancel out and one

obtains an upper bound for n independent of x, y.

(ii) Let a, b, c be positive integers. Prove that there is a number C, effectively computable in terms of a, b, c, such that the equation

$$ax^n - by^n = c$$

has no solutions if n > C. In the case a = b you may give an elementary proof, without using the result of Laurent-Mignotte-Nesterenko.

(iii) Prove that the equation

$$y^z = \begin{pmatrix} x \\ 3 \end{pmatrix}$$
 in  $x, y, z \in \mathbb{Z}$  with  $x \ge 4, y \ge 2, z \ge 3$ 

has only finitely many solutions.

Exercise 5.9. In this exercise, you are asked to prove a very simple case of Theorem 5.16 and to apply this to certain Diophantine equations.

(i) Let a be an integer, and p a prime, such that |a|<sup>p</sup> 6 p −1 if p > 2 and |a|<sup>2</sup> 6 2 −2 if p = 2. Prove that for any positive integer b we have

$$|(1+a)^b - 1|_p = |ab|_p \geqslant 1/ab.$$

Hint. You may either prove that | b k a k |<sup>p</sup> < |ab|<sup>p</sup> for k > 2 or write b = up<sup>t</sup> where u is an integer not divisible by p and t a non-negative integer, and use induction on t.

(ii) Let p be a prime > 5. Using (i), prove that the equation p <sup>x</sup> − 2 <sup>y</sup> = 1 has no solutions in integers x > 2, y > 2. Prove also that the equation 2 <sup>x</sup> − p <sup>y</sup> = 1 has no solutions in integers x ≥ 2, y > 2.