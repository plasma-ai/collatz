### A KIT FOR LINEAR FORMS IN THREE LOGARITHMS

MAURICE MIGNOTTE AND PAUL VOUTIER, WITH AN APPENDIX BY MICHEL LAURENT

Abstract. We provide a technique to obtain explicit bounds for problems that can be reduced to linear forms in three complex logarithms of algebraic numbers. This technique can produce bounds significantly better than general results on lower bounds for linear forms in logarithms. We give worked examples to demonstrate both the use of our technique and the improvements it provides. Publicly shared code is also available.

## 1. Introduction

1.1. Background. Many problems in number theory can be reduced to linear forms in the logarithms of algebraic numbers which have a very small absolute value (exponentially small in the coefficients of the linear form) (see [\[8\]](#page-40-0) for a broad selection of examples). So, lower bounds for these linear forms that exceed the upper bounds and with all the constants involved being explicit reduce such problems to a finite amount of computation. For example, it is in this way (along with the use of reduction techniques as in [\[30\]](#page-41-0) and [\[7\]](#page-40-1) to handle the remaining computation) that the solution of Thue equations is now routine, included as a function in PARI/GP [\[23\]](#page-40-2) and other mathematical software.

Lower bounds for linear forms in two or three logarithms have proven to have especially broad and important applications. In the case of linear forms in three logarithms, such applications include Baker's solution [\[2\]](#page-40-3) of the conjecture of Gauss that there are only nine imaginary quadratic fields with class number 1; Tijdeman's proof [\[29\]](#page-41-1) that there are at most finitely many solutions of Catalan's equation; and the result of Shorey & Stewart [\[28\]](#page-41-2), and independently Peth˝o [\[24\]](#page-40-4), that there are only finitely many perfect powers in any binary recurrence sequence. The use of effectively computable lower bounds for linear forms in three logarithms gives rise to effectively computable upper bounds for each of these problems.

In this paper, we present a method, our "kit", that can be used to get good upper bounds on quantities associated to such problems. The present paper has its origins in earlier versions of our kit due to the first author in [\[9\]](#page-40-5) and [\[10\]](#page-40-6). In fact, [\[9\]](#page-40-5) and [\[10\]](#page-40-6) provide good examples of how somewhat weaker versions of our kit were used to solve completely some important number theory problems.

Our method is the method of interpolation determinants introduced by Michel Laurent in [\[15\]](#page-40-7), [\[16\]](#page-40-8) and [\[17\]](#page-40-9). In the case of three logarithms, this method was used by C.D. Bennett *et al.* [\[4\]](#page-40-10). But the present paper brings some progress when compared to [\[4\]](#page-40-10): we treat the general case of algebraic numbers (not only multiplicatively independent rational integers, as in [\[4\]](#page-40-10)) and many important technical details have been improved, including new zero lemmas.

Our aim, suggested by the title "*A kit. . .* ", is to explain how to obtain results for problems that reduce to the study of linear forms in three logarithms of algebraic numbers.

Date: October 2, 2023.

2020 Mathematics Subject Classification. Primary 11D61, 11J86, Secondary 11Y50.

Key words and phrases. linear forms in logarithms, Diophantine equations.

- 1.2. **Steps of the kit.** The process contains five steps.
- (1) obtain an upper bound for a linear form in logs associated with our problem.
- (2) combining the upper bound in step (1) with a general estimate of Matveev, we obtain an upper bound,  $B_1$ , for the maximum of the absolute values of the coefficients of the linear form.
- (3) supposing the linear form in three logs is *non-degenerate*, we use the upper bound  $B_1$  to obtain a second upper bound,  $B_2$ . If  $B_2$  is smaller than  $B_1$  we proceed to step (4).
- (4) supposing the linear form in three logs is degenerate, we consider it as a linear form in two logarithms and we apply the results of Laurent [19] to this linear form, along with the upper bound  $B_1$ , to get a third upper bound  $B_3$ .
- At this point the quantity we have bounded above by  $\min \{B_1, \max \{B_2, B_3\}\}$ .
- (5) repeat steps (3) and (4) as often as desired to make the upper bound as small as possible.

In our experience, there is very little further improvement after 3 iterations (see the tables at the end of each example subsection in Section 6 for details).

- 1.3. Uses for the kit. Our kit is most suited to the case when at least one of the algebraic numbers in the linear form is a variable. If all three are fixed algebraic numbers, it is much better to first use Matveev's result stated below and then apply a reduction technique like the LLL-algorithm [21] or variants of the Baker-Davenport reduction technique [3], like that of Dujella-Pethő [12].
- 1.4. Numerical results. In the first example in Section 6, we are able to reduce the upper bound on the quantity p from about  $2 \cdot 10^{12}$  obtained by Matveev's result to  $18 \cdot 10^6$ . In the second example there, we do even better, reducing the upper bound on p from about  $3 \cdot 10^{13}$  to  $25 \cdot 10^6$ . In our experience, these are typical of the improvements that can be expected from our kit.

To help readers use the kit, code written in Pari, along with examples for how to use it, is available from the authors at https://github.com/PV-314/1f13-kit. We encourage readers to use this code for their applications of the kit, using the examples and documentation as a guide. This code has now been applied to previously published uses of the kit ([5, 6, 9, 10] – the code for these is available in the above github repository) and several new problems shared with us by researchers. Support is available from the second author and we warmly welcome questions and suggestions from users.

Another feature of our work, and the above code, is the quality of the results. It is reasonable to believe that the degenerate case should play no part in Theorem 2.1 below and that only (2.8) should matter (see the proofs in Chapter 7 of [31], for example). In the case of "imaginary" linear forms in logs (see their definition at the start of Section 3 below) we are able to attain such optimal bounds with our code above, while for "real" linear forms in logs, our code produces bounds that are at most 50% larger than the optimal bounds.

- 1.5. **Future work.** We highlight here three areas where further work would lead to significant improvements in the results, as well as being of considerable theoretical interest for other diophantine and transcendence problems.
- (1) Adopting Waldschmidt's approach for the degenerate case. See Remark 3.14 for more information. This could reduce the bounds by a factor of approximately 1.5, but more importantly simplify the statement of Theorem 2.1, eliminating the need for conditions (2.9) and (2.10).
- (2) Improving the multiplicity estimates in Lemma 3.6. Calculations suggest that the estimate there should be roughly  $\Theta(2K, |\mathcal{I}|)$  instead of  $\Theta(K, |\mathcal{I}|)$ . The main term on the left-hand side of

- (2.8) would then become KL, rather than KL/2. This would improve the bounds obtained by a factor of roughly 5.
- (3) Improving the zero estimate in Proposition 3.11. Conjecturally, the constants on the right-hand sides of (3.17)–(3.19) should all be 1. The most important of these inequalities for our work is (3.19). Replacing  $3K^2L$  by  $K^2L$  would lead to a further reduction by a factor of roughly 2 in the bounds obtained.
- 1.6. Structure of this article. In Section 2, we first provide some conventions and notations that will be used throughout this paper and then present our main result for linear forms in three logs in Theorem 2.1. Section 3 contains the lemmas required to prove it, along with Matveev's result which we use in step (2). Section 4 contains the proof of Theorem 2.1.

Section 5 provides information on the choice of the parameters in Theorem 2.1. This simplifies the use of Theorem 2.1, reducing the selection of the required parameters to the choice of four parameters. The best choice of these four parameters can be found by a quick and easy brute force search.

To demonstrate both the usage of our kit and its benefits, we provide two examples in Section 6, revisiting the linear forms in [9] and [10]. We obtain significant improvements in both examples. The second example also corrects the use of the kit in [10].

Lastly, we include a zero estimate due to Michel Laurent in Appendix A. This is the unpublished zero estimate [18] used in [10], as well as in an earlier version of this paper. In fact, Laurent's result was responsible for the original kit, as it allowed improvements over [4]. It is also applicable more generally than our situation here, so it will be of interest to other researchers of diophantine and transcendence problems.

1.7. Acknowledgements. Foremost, our thanks go to Michel Waldschmidt. He first proposed investigating linear forms in three logarithms to the second author nearly 30 years ago. Since then, he has been very supportive and encouraging to both authors in many ways. Similarly, Michel Laurent has been very generous to this project and to both authors over the years. Damien Roy and Patrice Philippon thoughtfully answered our many questions about zero estimates. Mike Bennett and Yann Bugeaud also deserve our thanks as they were instrumental in bringing both authors together to complete this work. Lastly, we thank the referee for their very careful reading of our paper and their helpful comments.

#### <span id="page-2-2"></span>2. Results

<span id="page-2-1"></span><span id="page-2-0"></span>2.1. Conventions. We start by presenting the type of linear forms in three logarithms that we shall study. We consider three distinct non-zero algebraic numbers  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$ , positive rational integers  $b_1$ ,  $b_2$ ,  $b_3$  with  $\gcd(b_1, b_2, b_3) = 1$ , and the linear form

$$(2.1) \qquad \Lambda = b_1 \log \alpha_1 + b_2 \log \alpha_2 - b_3 \log \alpha_3 \neq 0.$$

We restrict our study to the following two cases:

- the real case:  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  are real numbers greater than 1, and the logarithms of the  $\alpha_i$ 's are all real and positive. Furthermore, we assume that  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  are multiplicatively independent over  $\mathbb{Q}$ . Of course, then the  $\log \alpha_j$ 's are  $\mathbb{Q}$ -linearly independent. For many applications, this last assumption holds, so in practice this should cause little restriction.
- the imaginary case:  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  are complex numbers  $\neq 1$  of modulus one, and the logarithms of the  $\alpha_i$  are arbitrary determinations of the logarithm (then any of these determinations is purely imaginary). Similar to the previous case, here we will assume that at least two of these  $\alpha$ 's are multiplicatively independent over  $\mathbb{Q}$  and the third one,

if not multiplicatively independent of the other two, is a root of unity. We shall see later (see Lemma 3.16) that in this case, the  $\log \alpha_j$ 's are again  $\mathbb{Q}$ -linearly independent. Once again, in practical examples, this last condition holds.

In practice, these restrictions do not cause any inconvenience since

$$|\Lambda| \ge \max\{|\operatorname{Re}(\Lambda)|, |\operatorname{Im}(\Lambda)|\}.$$

After possibly rearranging the terms and possibly replacing some logarithms by their negatives in the imaginary case, we may assume that

$$b_3 \left| \log \alpha_3 \right| = b_1 \left| \log \alpha_1 \right| + b_2 \left| \log \alpha_2 \right| \pm \left| \Lambda \right|.$$

Notice that this introduces an important assymmetry between the roles of the coefficients  $b_1$ ,  $b_2$  and  $b_3$ .

Like the authors of [4], we use Laurent's method (see [15, 16]), and consider a suitable interpolation determinant,  $\Delta$ . However, our interpolation determinant differs from the one in [4] (which was also used in [9, 10]). We follow the construction of Waldschmidt in Section 7.4 of [31]. In examples, this change improves the bounds we obtain by a factor of roughly 4–5.

- <span id="page-3-0"></span>2.2. **Notation.** We collect here some of the notation that we will use throughout this paper.
  - N will denote the set of non-negative rational integers.
  - K, L, R, S, T are positive rational integers with  $K \geq 3$  and  $L \geq 5$ .
  - Put N = K(K+1)L/2 and we assume that  $RST \ge N$ .
- Let i be an index from 1 to N such that  $(k_i, m_i, \ell_i)$  runs through all triples of integers with  $k_i \geq 0$ ,  $m_i \geq 0$ ,  $k_i + m_i \leq K 1$  and  $0 \leq \ell_i \leq L 1$ . So each  $0 \leq k_i \leq K 1$  occurs  $(K k_i) L$  times, and similarly each  $m_i$  occurs  $(K m_i) L$  times, and each number  $0, \ldots, L 1$  occurs K(K + 1)/2 times as an  $\ell_i$ .

This is the main difference with the construction in [4], where the conditions  $0 \le k_i, m_i \le K - 1$  are used instead.

<span id="page-3-5"></span>• Put

(2.2) 
$$g = \frac{1}{4} - \frac{N}{12RST}, \quad G_1 = \frac{NLR}{2}g, \quad G_2 = \frac{NLS}{2}g, \quad G_3 = \frac{NLT}{2}g.$$

<span id="page-3-1"></span>• With  $d_1 = \gcd(b_1, b_3)$  and  $d_2 = \gcd(b_2, b_3)$ , put

$$(2.3) b_1 = d_1b_1', \ b_2 = d_2b_2'', \ b_3 = d_1b_3' = d_2b_3'', \ \beta_1 = b_1/b_3 = b_1'/b_3', \ \beta_2 = b_2/b_3 = b_2''/b_3''.$$

<span id="page-3-2"></span>• Let

(2.4) 
$$\lambda_i = \ell_i - \frac{L-1}{2}, \quad \eta_0 = \frac{R-1}{2} + \beta_1 \frac{T-1}{2}, \quad \zeta_0 = \frac{S-1}{2} + \beta_2 \frac{T-1}{2}.$$

<span id="page-3-3"></span>• Let

(2.5) 
$$b = (b_3'\eta_0) \left(b_3''\zeta_0\right) \left(\prod_{k=1}^{K-1} (k!)^{K-k}\right)^{-\frac{12}{K(K-1)(K+1)}}$$

Similar to the b in Théorème 1 of [20], this quantity arises naturally in our proof – see the end of the proof of Proposition 3.7.

The expression involving the product of factorials here is also different from that in [4], due to our different construction.

<span id="page-3-4"></span>• Now we define the interpolation determinant that we shall use to prove our results,

(2.6) 
$$\Delta = \det\left(\binom{r_jb_3' + t_jb_1'}{k_i}\binom{s_jb_3'' + t_jb_2''}{m_i}\alpha_1^{\ell_i r_j}\alpha_2^{\ell_i s_j}\alpha_3^{\ell_i t_j}\right),$$

where  $1 \le i, j \le N$ ,  $r_i$ ,  $s_i$  and  $t_j$  are non-negative integers less than R, S and T, respectively, such that  $(r_j, s_j, t_j)$  runs over N distinct triples.

• Lastly, with  $r_i$ ,  $s_i$  and  $t_i$  as above in the definition of our interpolation determinant, we let

$$M_1 = \frac{L-1}{2} \sum_{j=1}^{N} r_j, \qquad M_2 = \frac{L-1}{2} \sum_{j=1}^{N} s_j, \qquad M_3 = \frac{L-1}{2} \sum_{j=1}^{N} t_j.$$

Here, and throughout, by  $\alpha^{\beta}$ , we mean  $\exp(\beta \log \alpha)$  for any complex numbers  $\alpha$  and  $\beta$  with  $\alpha \neq 0$  and some determination of the logarithm.

<span id="page-4-0"></span>2.3. Main Theorem. With the above conventions and notation, we can present our main result.

**Theorem 2.1.** Let  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  be three distinct non-zero algebraic numbers which, along with their logarithms, satisfy one of the two conditions at the start of this section. Also let  $b_1$ ,  $b_2$ ,  $b_3$ and  $\Lambda$  be as there. Assume that

$$0 < |\Lambda| < 2\pi/w$$
,

where w is the maximal order of a root of unity belonging to the number field  $\mathbb{Q}(\alpha_1, \alpha_2, \alpha_3)^{-1}$ . Let  $R_1$ ,  $R_2$ ,  $R_3$ ,  $S_1$ ,  $S_2$ ,  $S_3$ ,  $T_1$ ,  $T_2$ ,  $T_3$  be positive rational integers with

$$(2.7) R > R_1 + R_2 + R_3, S > S_1 + S_2 + S_3 and T > T_1 + T_2 + T_3.$$

<span id="page-4-7"></span><span id="page-4-1"></span>Let  $\rho \geq 2$  be a real number. Suppose that

$$(2.8) \left(\frac{KL}{2} + \frac{L}{2} - 0.37K - 2\right) \log \rho \ge (\mathcal{D} + 1) \log N + gL\left(a_1R + a_2S + a_3T\right) + \frac{2\mathcal{D}(K - 1) \log b}{3}.$$

where

$$a_i \ge \rho |\log \alpha_i| - \log |\alpha_i| + 2\mathcal{D} \operatorname{h}(\alpha_i)$$
 for  $i = 1, 2, 3$ .

 $a_i \ge \rho |\log \alpha_i| - \log |\alpha_i| + 2\mathcal{D} \operatorname{h}(\alpha_i)$  for i = 1, 2, 3. Put  $\mathcal{V} = \sqrt{(R_1 + 1)(S_1 + 1)(T_1 + 1)}$ . If, for some positive real number  $\chi$ ,

<span id="page-4-2"></span>
$$(2.9) (R_1+1)(S_1+1)(T_1+1) > K \max\{R_1+S_1+1,S_1+T_1+1,R_1+T_1+1,\chi\mathcal{V}\},$$

<span id="page-4-3"></span>(2.10) Card 
$$\{\alpha_1^r \alpha_2^s \alpha_3^t : 0 \le r \le R_1, 0 \le s \le S_1, 0 \le t \le T_1\} > L$$
,

<span id="page-4-9"></span>(2.11) Card 
$$\{\alpha_1^r \alpha_2^s \alpha_3^t : 0 \le r \le R_2, 0 \le s \le S_2, 0 \le t \le T_2\} > 2KL$$

<span id="page-4-10"></span>
$$(2.12) (R_2+1)(S_2+1)(T_2+1) > K^2 and$$

<span id="page-4-8"></span>
$$(2.13) (R_3+1)(S_3+1)(T_3+1) > 3K^2L$$

all hold, then either

$$\Lambda' := |\Lambda| \cdot \frac{LTe^{LT|\Lambda|/(2b_3)}}{2|b_3|} > \rho^{-KL}$$

or at least one of the following conditions (2.14) or (2.15) holds:

<span id="page-4-5"></span>
$$|b_1| \le \max\{R_1, R_2\} \quad and \quad |b_2| \le \max\{S_1, S_2\} \quad and \quad |b_3| \le \max\{T_1, T_2\},$$

<span id="page-4-6"></span>
$$(2.15) there \ exist \ u_1, u_2, u_3 \in \mathbb{Z} \ such \ that \ u_1b_1 + u_2b_2 + u_3b_3 = 0, \ with \ \gcd(u_1, u_2, u_3) = 1,$$

$$|u_1| \le \frac{(S_1+1)(T_1+1)}{\mathcal{M} - \max\{S_1, T_1\}}, \quad |u_2| \le \frac{(R_1+1)(T_1+1)}{\mathcal{M} - \max\{R_1, T_1\}} \quad and \quad |u_3| \le \frac{(R_1+1)(S_1+1)}{\mathcal{M} - \max\{R_1, S_1\}},$$
where  $\mathcal{M} = \max\{R_1 + S_1 + 1, S_1 + T_1 + 1, R_1 + T_1 + 1, \chi \mathcal{V}\}.$ 

<span id="page-4-4"></span><sup>&</sup>lt;sup>1</sup> If D is the degree of this number field, then  $\varphi(w) \leq D$ , where  $\varphi$  is the Euler totient function. Using [27, Theorem 15] and some calculation for small w, we see that  $\varphi(w) \geq (w/2)^{0.63}$ , which implies  $w < 2D^{1.6}$ . Hence  $0 < |\Lambda| < 2\pi/w$  is satisfied if  $0 < |\Lambda| \le \pi D^{-1.6}$  and then  $\Lambda \notin i\pi\mathbb{Q}$ . Obviously,  $\Lambda \notin i\pi\mathbb{Q}$  is also satisfied when  $\Lambda$  is real and non-zero.

#### <span id="page-5-0"></span>6

#### 3. Preliminaries

3.1. Matveev's theorem for three logarithms. We will need the special case of three logarithms of the theorem of E. M. Matveev. So we quote his result in this case here.

<span id="page-5-2"></span>**Theorem 3.1** (Matveev). Let  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  be three distinct non-zero algebraic numbers, let  $\log \alpha_1$ ,  $\log \alpha_2$  and  $\log \alpha_3$  be  $\mathbb{Q}$ -linearly independent logarithms of these algebraic numbers and let  $b_1$ ,  $b_2$  and  $b_3$  be rational integers with  $b_1 \neq 0$ . Put

$$\Lambda = b_1 \log \alpha_1 + b_2 \log \alpha_2 + b_3 \log \alpha_3.$$

Let

$$D = [\mathbb{Q}(\alpha_1, \alpha_2, \alpha_3) : \mathbb{Q}]$$
 and  $\chi = [\mathbb{R}(\alpha_1, \alpha_2, \alpha_3) : \mathbb{R}].$ 

Let  $A_1$ ,  $A_2$  and  $A_3$  be positive real numbers, which satisfy

$$A_i \ge \max\{D \operatorname{h}(\alpha_i), |\log \alpha_i|\} \quad (1 \le j \le 3),$$

where h is the absolute logarithmic Weil height.

Assume that

$$B \ge \max\{|b_j|A_j/A_1: 1 \le j \le 3\}.$$

Also define

$$C_1 = \frac{5 \cdot 16^5}{6\chi} e^3 (7 + 2\chi) \left(\frac{3e}{2}\right)^{\chi} \left(26.25 + \log\left(D^2 \log(eD)\right)\right).$$

Then

$$\log |\Lambda| > -C_1 D^2 A_1 A_2 A_3 \log (1.5eDB \log(eD)).$$

*Proof.* This is a very slight simplification of Theorem 2.1 of [22] applied with n=3. Our only change is to note that  $|b_j| A_j/A_1 \ge 1$  for j=1, so the outer max in Matveev's inequality  $B \ge \max\{1, \max\{|b_j| A_j/A_1 : 1 \le j \le 3\}\}$  is not needed.

It is because the  $\log \alpha_j$ 's are  $\mathbb{Q}$ -linearly independent in both of the cases that we present in Subsection 2.1 that we can use Theorem 2.1 of [22] in this work.

Note that it is also possible to use the results of Aleksentsev [1] in place of Matveev's result. This would give a slightly smaller upper bound in Step (2), but make no difference to the final results obtained from the kit.

3.2. **Some combinatorial inequalities.** This subsection contains some results used in the estimates of the interpolation determinant.

<span id="page-5-1"></span>**Lemma 3.2.** Let K, L, N, R, S, T,  $G_1$  and  $M_1$  be as above. Put

$$\ell_n = \left| \frac{2(n-1)}{K(K+1)} \right|, \quad 1 \le n \le N,$$

and  $(r_1, \ldots, r_N) \in \{0, 1, \ldots, R-1\}^N$ . Suppose that for each  $r \in \{0, 1, \ldots, R-1\}$  there are at most ST indices j such that  $r_j = r$ . Then

$$\left| \sum_{n=1}^{N} \ell_n r_n - M_1 \right| \le G_1.$$

*Proof.* Apply Lemme 4 in [20] with K there set to K(K+1)/2.

As in [4, Section 1.3] or [31, p. 192], for  $(k, m) \in \mathbb{N}^2$ , we put ||(k, m)|| = k + m. And for any  $I, K_0 \in \mathbb{N}$ , we put

$$\Theta(K_0, I) = \min \{ \| (k_1, m_1) \| + \dots + \| (k_I, m_I) \| \},$$

where the minimum is taken over all the sets of I pairs  $(k_1, m_1), \ldots, (k_I, m_I) \in \mathbb{N}^2$  which are pairwise distinct and satisfy  $m_1, \ldots, m_I \leq K_0$ . Then, we have

<span id="page-6-1"></span>**Lemma 3.3.** Let  $K_0$  and I be positive integers with  $I \ge K_0 (K_0 + 1)/2$ . Then

<span id="page-6-0"></span>
$$\Theta(K_0, I) \ge \left(\frac{I^2}{2(K_0 + 1)}\right) \left(1 + \frac{(K_0 - 1)(K_0 + 1)}{I} - \frac{K_0(K_0 + 2)(K_0 + 1)^2}{12I^2}\right).$$

Remark. This is an improvement of the Lemma 1.4 of [4]. If  $I \equiv 0 \mod (K_0 + 1)$  and  $K_0$  even, then this result is best possible. In the worst cases, the difference between the left and right sides is at most roughly  $K_0/8$ .

*Proof.* We follow more or less the proof of Lemma 1.4 of [4], the main difference being the introduction of the term r in the expression for I below.

The smallest value for the sum  $||(k_1, m_1)|| + \cdots + ||(k_I, m_I)||$  is reached when we choose successively, for each integer  $n = 0, 1, \ldots$  all the points in the domain

$$D_n = \{(k, m) \in \mathbb{N}^2 : m \le K_0 \text{ and } k + m = n\},$$

and stop when the total number of points is I. Moreover,

$$\operatorname{Card}(D_n) = \begin{cases} n+1, & \text{if } n \leq K_0, \\ K_0+1, & \text{if } n \geq K_0. \end{cases}$$

Hence, for  $A \geq K_0$ , the number of points in  $D_0 \cup \cdots \cup D_{A-1}$  is

$$\sum_{n=0}^{K_0-1} (n+1) + \sum_{n=K_0}^{A-1} (K_0+1) = \frac{K_0 (K_0+1)}{2} + (A-K_0) (K_0+1) = \left(A - \frac{K_0}{2}\right) (K_0+1).$$

Letting A be the largest integer such that  $\operatorname{Card}(D_0 \cup \cdots \cup D_{A-1}) \leq I$ , we can write

$$I = \left(A - \frac{K_0}{2}\right)(K_0 + 1) + r \text{ with } 0 \le r \le K_0,$$

provided that  $I \geq K_0 (K_0 + 1)/2$ . Then

$$\Theta(K_0, I) = \sum_{n=0}^{K_0 - 1} n(n+1) + \sum_{n=K_0}^{A-1} n(K_0 + 1) + rA.$$

Here

$$\begin{split} &\sum_{n=0}^{K_0-1} n(n+1) + \sum_{n=K_0}^{A-1} n(K_0+1) \\ &= \frac{(K_0-1)K_0(2K_0-1)}{6} + \frac{(K_0-1)K_0}{2} + \frac{K_0+1}{2} \left(A(A-1) - K_0(K_0-1)\right) \\ &= \frac{(K_0-1)K_0(2K_0+2)}{6} + \frac{K_0+1}{2} A(A-1) - \frac{(K_0-1)K_0(K_0+1)}{2} \\ &= \frac{K_0+1}{2} \left(A(A-1) - \frac{K_0(K_0-1)}{3}\right) \end{split}$$

and we get

(3.2) 
$$\Theta(K_0, I) = \frac{K_0 + 1}{2} \left( A(A - 1) - \frac{K_0(K_0 - 1)}{3} \right) + rA.$$

We can write

<span id="page-7-0"></span>
$$A = \frac{K_0}{2} + \frac{I - r}{K_0 + 1}.$$

So using (3.2) and then this expression for A in terms of r, we have

$$\frac{\partial \Theta}{\partial r} = \frac{K_0+1}{2}(2A-1)\frac{\partial A}{\partial r} + A + r\frac{\partial A}{\partial r} = -\frac{2A-1}{2} + A - \frac{r}{K_0+1} = \frac{1}{2} - \frac{r}{K_0+1}$$

which shows that the minimum of  $\Theta$  is reached either for r=0 or  $r=K_0$ . It is easy to verify that  $\Theta$  takes the same value for r=0 and  $r=K_0+1$  (which is indeed out of the range of r), this implies that the minimum is reached for r=0. It follows that

$$\begin{split} \frac{2\Theta(K_0,I)}{K_0+1} &\geq \left(\frac{K_0}{2} + \frac{I}{K_0+1}\right) \left(\frac{K_0}{2} + \frac{I}{K_0+1} - 1\right) - \frac{K_0(K_0-1)}{3} \\ &= \frac{K_0^2}{4} + \frac{I^2}{(K_0+1)^2} + \frac{K_0I}{K_0+1} - \frac{K_0}{2} - \frac{I}{K_0+1} - \frac{K_0^2}{3} + \frac{K_0}{3} \\ &= \frac{I^2}{(K_0+1)^2} + \frac{(K_0-1)I}{K_0+1} - \frac{K_0^2}{12} - \frac{K_0}{6} \\ &= \left(\frac{I}{K_0+1}\right)^2 \left(1 + \frac{(K_0-1)(K_0+1)}{I} - \frac{K_0(K_0+2)(K_0+1)^2}{12I^2}\right). \end{split}$$

This proves the lemma.

<span id="page-7-1"></span>**Lemma 3.4.** Let K, L and N be as in Subsection 2.2 with the additional assumptions that  $K \ge 3$  and  $L \ge 5$ . Also let  $0 \le I \le N$  be an integer and  $\Theta(K_0, I)$  be as defined in (3.1). Then

$$KL(N-I) + \Theta\left(K-1,I\right) \geq \frac{N^2}{2K} \left(1 + \frac{2}{L} - \frac{6}{KL} - \frac{1}{3L^2}\right).$$

*Proof.* Suppose that  $I \leq N/2$ . Then

$$KL(N-I) \ge \frac{KLN}{2} = \frac{N^2}{K+1} = \frac{3}{2} \frac{N^2}{2K},$$

since  $K \ge 3$ . Since  $L \ge 5$ , we have  $1 + 2/L - 6/(KL) - 1/(3L^2) < 1 + 2/L < 3/2$ . Since  $\Theta(K-1,I) \ge 0$ , the result follows in this case.

We now consider I > N/2. This and  $L \ge 5$  implies that  $I \ge (5/4)K^2$ , so we can apply Lemma 3.3 with  $K_0 = K - 1$  to get

$$KL(N-I) + \Theta(K-1,I) \ge KL(N-I) + \frac{I^2}{2K} \left( 1 + \frac{(K-2)K}{I} - \frac{(K-1)(K+1)K^2}{12I^2} \right).$$

The derivative of the right-hand side with respect to I is

$$\frac{2I - 2K^2L + K^2 - 2K}{2K}$$

This is linear in I and the coefficient of I is positive, so once the derivative is positive, it remains positive for all larger values of I. It equals 0 at  $I = K^2L - K^2/2 + K$ . We can write

$$K^{2}L - K^{2}/2 + K = K(K+1)L/2 + (K^{2}/2 - K/2)(L-1) + K/2.$$

For  $K \ge 2$ , we have  $K^2/2 - K/2 \ge 1$  and since  $L \ge 1$ , we have  $(K^2/2 - K/2)(L-1) + K/2 \ge 1/2$ . So this critical value of I is larger than N. Hence the minimum value of the above lower bound for  $KL(N-I) + \Theta(K-1,I)$  occurs at I = N. Thus

$$KL(N-I) + \Theta(K-1,I) \ge \frac{N^2}{2K} \left( 1 + \frac{2}{L} - \frac{6}{KL} - \frac{1}{3L^2} \right) + \frac{2K + 18L}{3K(K+1)L^2},$$

<span id="page-8-1"></span>where the equality was obtained by using Maple. This implies that the lemma holds for all I.  $\square$ 

**Lemma 3.5.** (a) Let K > 1 be an integer, then

(3.3) 
$$\log \left( \prod_{k=1}^{K-1} (k!)^{K-k} \right)^{12/(K(K-1)(K+1))} \ge 2\log(K) - 11/3.$$

(b) With b,  $d_1$ ,  $d_2$ , K, R, S and T as defined in Subsection 2.2, we have

<span id="page-8-0"></span>
$$\log b \le \log \frac{(R-1)b_3 + (T-1)b_1}{2d_1} + \log \frac{(S-1)b_2 + (T-1)b_3}{2d_2} - 2\log(K) + 11/3.$$

*Proof.* Our proof is a variant of the proof of Lemme 8 of [20], which itself is based on the proof of Lemma 9 in [17].

From the inequality  $k! \geq (k/e)^k$ , we have

$$\sum_{k=0}^{K-1} (K-k) \log(k!) \ge \sum_{k=1}^{K-1} (K-k)k (\log(k) - 1)$$

$$= \sum_{k=1}^{K-1} (K-k)k \log(k) - \sum_{k=0}^{K-1} (K-k)k.$$

The last term is easily shown to be K(K+1)(K-1)/6, so that

$$\sum_{k=1}^{K-1} (K-k) \log k! \ge \sum_{k=1}^{K-1} k(K-k) \log k - \frac{K(K+1)(K-1)}{6}.$$

We now estimate the remaining sum, which we break into two sums:

$$K \sum_{k=1}^{K-1} k \log k - \sum_{k=1}^{K-1} k^2 \log k.$$

We use the Euler-Maclaurin summation formula to estimate these sums. We shall use the formulation of the Euler-Maclaurin summation formula in equation (7.2.4) p. 303 of [11] with r=1:

$$f(1) + \dots + f(n) = \int_{1}^{n} f(x)dx + \frac{f(1) + f(n)}{2} + \frac{f'(n) + f'(1)}{12} + R_{1},$$

where

$$R_1 \le \frac{1}{2\pi^2} \int_1^n \left| f^{(3)}(x) \right| dx.$$

From this point onward in the proof, we use Maple extensively to perform the integrations and algebraic manipulations.

In this way, with n = K - 1 and  $f(n) = x \log(x)$ , we have  $f'(x) = \log(x) + 1$  and  $f^{(3)}(x) = -x^{-2}$ , so  $1/\left(2\pi^2\right)\int_1^{K-1}x^{-2}dx = (K-2)/\left(2\pi^2(K-1)\right)$  and

$$\sum_{k=1}^{K-1} k \log k \ge \int_1^{K-1} x \log(x) dx + \frac{(K-1)\log(K-1)}{2} + \frac{\log(K-1)+2}{12} - \frac{1}{2\pi^2}$$

With n = K - 1 and  $f(n) = x^2 \log(x)$ , we have  $f'(x) = 2x \log(x) + x$  and  $f^{(3)}(x) = 2x^{-1}$ , so  $1/(2\pi^2) \int_1^{K-1} 2x^{-1} dx = \log(K-1)/\pi^2$  and

$$\sum_{k=1}^{K-1} k^2 \log k \le \int_1^{K-1} x^2 \log(x) dx + \frac{(K-1)^2 \log(K-1)}{2} + \frac{2(K-1) \log(K-1) + K}{12} + \frac{\log(K-1)}{2\pi^2}.$$

Combining these two estimates, along with

$$\int_{1}^{K-1} x \log(x) dx = \frac{\log(K-1)}{2} K^2 - \frac{K^2}{4} - K \log(K-1) + \frac{K}{2} + \frac{\log(K-1)}{2}$$

and

$$\int_{1}^{K-1} x^{2} \log(x) dx = \frac{\log(K-1)}{3} K^{3} - \frac{K^{3}}{9} - \log(K-1)K^{2} + \frac{K^{2}}{3} + \log(K-1)K - \frac{K}{3} - \frac{\log(K-1)}{3} + \frac{2}{9} \log(K-1)K - \frac{K}{3} - \frac{\log(K-1)}{3} + \frac{2}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1}{9} \log(K-1)K - \frac{1$$

we obtain

$$\sum_{k=1}^{K-1} k(K-k) \log k \geq \frac{\log(K-1)K^3}{6} - \frac{11K^3}{36} + \frac{K^2}{6} - \frac{\log(K-1)K}{12} + \left(\frac{7}{12} - \frac{1}{2\pi^2}\right)K - \frac{\log(K-1)}{2\pi^2} - \frac{2}{9}.$$

<span id="page-9-0"></span>Subtracting  $(2\log(K) - 11/3) K(K-1)(K+1)/12$ , we obtain

$$(3.4) \qquad \frac{\log(1-1/K)}{6}K^3 + \frac{K^2}{6} + \frac{\log\left(K^2/(K-1)\right)}{12}K + \left(\frac{5}{18} - \frac{1}{2\pi^2}\right)K - \frac{\log(K-1)}{2\pi^2} - \frac{2}{9}.$$

From the series expansion of  $\log(1-x)$ , we find that  $\log(1-1/K) > -1/K - 1/(2K^2) - 2/(3K^3)$  for  $K \ge 2$ , so (3.4) is larger than

$$\frac{\log(K)}{12}K + \left(\frac{7}{36} - \frac{1}{2\pi^2}\right)K - \frac{\log(K-1)}{2\pi^2} - \frac{1}{3}$$

for  $K \geq 2$ .

This expression is positive for  $K \ge 3$ , since  $3/12 > 1/\left(2\pi^2\right)$  and  $\left(\frac{7}{36} - \frac{1}{2\pi^2}\right) > 1/3$ . So part (a) holds for K > 3.

Part (a) also holds for K=2, since the left-hand side of (3.3) is 0 for K=2, while the right-hand side is -2.28...

(b) Using the definitions of b,  $\eta_0$ ,  $\zeta_0$ ,  $\beta_1$  and  $\beta_3$ , we have

$$b = \left(b_3' \frac{R-1}{2} + b_1' \frac{T-1}{2}\right) \left(b_3'' \frac{S-1}{2} + b_2'' \frac{T-1}{2}\right) \left(\prod_{k=1}^{K-1} k!\right)^{-\frac{12}{K(K-1)(K+1)}}$$

Applying the relationships in (2.3), part (b) follows immediately.

3.3. An upper bound for  $|\Delta|$ . In this subsection, we prove the result below, Proposition 3.7, an upper bound for  $|\Delta|$  (also see [9, Proposition 12.5]). We start with an estimate for the zero multiplicity of a certain function, the determinant of a particular matrix, at x = 0. We closely follow Section 7.2 of [31].

Let K and N be positive integers,  $\eta_1, \ldots, \eta_N$ ,  $\zeta_1, \ldots, \zeta_N$  elements of  $\mathbb{C}$ ,  $f_1, \ldots, f_N$  analytic functions in  $\mathbb{C}$ ,  $\theta_1$  and  $\theta_2$  non-zero complex numbers and  $p_1, \ldots, p_N$  polynomials in  $\mathbb{C}[z_1, z_2]$  of total degree at most K. We define, for  $1 \le i \le N$ ,

$$\phi_i(z_1, z_2) = p_i(z_1, z_2) f_i(\theta_1 z_1 + \theta_2 z_2).$$

Let  $\mathcal{I}$  be a subset of  $\{1,\ldots,N\}$ . We define an  $N\times N$  matrix with entries

$$\Phi_{\mathcal{I}}(x)_{i,j} = \begin{cases} \phi_i(x\eta_j, x\zeta_j), & \text{if } i \in \mathcal{I}, \\ \delta_{i,j}\phi_i(x\eta_j, x\zeta_j), & \text{if } i \notin \mathcal{I}, \end{cases}$$

<span id="page-10-0"></span>where  $\delta_{i,j}$  are complex numbers and let  $\Psi_{\mathcal{I}}(x) = \det (\Phi_{\mathcal{I}}(x))$ .

**Lemma 3.6.** The function  $\Psi_I(x)$  has a zero at x = 0 of multiplicity at least  $\Theta(K, |\mathcal{I}|)$ , where  $|\mathcal{I}|$  is the number of elements in  $\mathcal{I}$ .

*Proof.* This is Lemma 7.2 of [31] in the case of n=2, since the total degree of each of the polynomials,  $p_1, \ldots, p_N$  is at most K.

Returning to our specific situation here, let K, L, N, R, S and T, along with the  $r_j$ 's,  $s_j$ 's and  $t_j$ 's be as defined in Subsection 2.2.

Recalling our definition of the  $\lambda_i$ 's in (2.4), we have

$$\sum_{i=1}^{N} \lambda_i = \frac{K(K+1)}{2} \sum_{i=0}^{L-1} (i - (L-1)/2) = 0$$

and the following slight variation of equation (2.1) in [4] (our  $\Lambda'$  is slightly different from theirs)

<span id="page-10-1"></span>
$$(3.5) \quad \alpha_1^{\lambda_i r_j} \alpha_2^{\lambda_i s_j} \alpha_3^{\lambda_i t_j} = \alpha_1^{\lambda_i (r_j + t_j \beta_1)} \alpha_2^{\lambda_i (s_j + t_j \beta_2)} e^{\lambda_i t_j \Lambda / b_3} = \alpha_1^{\lambda_i (r_j + t_j \beta_1)} \alpha_2^{\lambda_i (s_j + t_j \beta_2)} (1 + \theta_{i,j} \Lambda'),$$
 where

$$\theta_{i,j} = \frac{e^{\lambda_i t_j \Lambda/b_3} - 1}{\Lambda'}$$

and

(3.6) 
$$\Lambda' = |\Lambda| \cdot \frac{LTe^{LT|\Lambda|/(2b_3)}}{2b_3}.$$

Let

(3.7) 
$$\phi_{i}(\eta,\zeta) = \frac{b_{3}^{\prime k_{i}}b_{3}^{\prime\prime m_{i}}}{k_{i}! m_{i}!} \eta^{k_{i}} \zeta^{m_{i}} \alpha_{1}^{\lambda_{i}\eta} \alpha_{2}^{\lambda_{i}\zeta},$$

for any  $i = 1, \ldots, N$ , and

<span id="page-10-2"></span>
$$\Phi_{\mathcal{I}}(x)_{i,j} = \begin{cases} \phi_i \left( x \eta_j, x \zeta_j \right), & \text{if } i \in \mathcal{I}, \\ \theta_{i,j} \phi_i \left( x \eta_j, x \zeta_j \right), & \text{if } i \notin \mathcal{I}, \end{cases}$$

for any subset  $\mathcal{I}$  of  $\mathcal{N} = \{1, \dots, N\}$  and  $j = 1, \dots, N$ .

In our notation before Lemma 3.6, here we put  $p_i(z_1, z_2) = \frac{b_3^{\prime} k_i b_3^{\prime\prime\prime m_i}}{k_i! m_i!} z_1^{k_i} z_2^{m_i}$ ,  $f_i(z) = \exp(\lambda_i z)$  and  $\theta_{i,j} = \delta_{i,j}$ . Hence we can write  $\alpha_1^{\lambda_i z_1} \alpha_2^{\lambda_i z_2} = \exp(\lambda_i (\log(\alpha_1) z_1 + \log(\alpha_2) z_2)) = f_i(\theta_1 z_1 + \theta_2 z_2)$  with  $\theta_1 = \log(\alpha_1)$  and  $\theta_2 = \log(\alpha_2)$ .

We put 
$$\mathcal{M}_{\mathcal{I}} = (\Phi_{\mathcal{I}}(1)_{i,j}), \ \Psi_{\mathcal{I}}(x) = \det (\Phi_{\mathcal{I}}(x)_{i,j}),$$

$$(3.8) \Delta_{\mathcal{I}} = \Psi_{\mathcal{I}}(1)$$

and

<span id="page-11-1"></span>
$$J_{\mathcal{I}} = \operatorname{ord}_{x=0} (\Psi_{\mathcal{I}}(x))$$
.

<span id="page-11-0"></span>**Proposition 3.7.** Suppose K and L are two integers satisfying  $K \geq 3$  and  $L \geq 5$ . If  $\Lambda' < \rho^{-KL}$ (3.9)

holds for some real number  $\rho \geq 2$ , then

$$\log |\Delta| < \sum_{i=1}^{3} M_i \log |\alpha_i| + \rho \sum_{i=1}^{3} G_i |\log \alpha_i| + \log(N!) + N \log 2 + \frac{N(K-1)}{3} \log b$$
$$- \frac{N^2}{2K} \left( 1 - \frac{2}{3L} - \frac{2}{3KL} - \frac{1}{3L^2} - \frac{16}{3K^2L} \right) \log \rho + 0.001.$$

*Proof.* We start by proving that  $|\theta_{i,j}| \leq 1$ .

Since  $b_3$ , L and  $|\Lambda|$  are all positive,  $0 \le t_i \le T$ , and  $|\lambda_i| \le L/2$ , we have

$$|\theta_{i,j}| \le \frac{e^x - 1}{xe^x}$$
 where  $x = \frac{LT|\Lambda|}{2b_3} > 0$ .

Observe that  $(e^x-1)/(xe^x)$  is a decreasing function for x>0, since its derivative is  $(1+x-e^x)/(x^2e^x)$  By L'Hôpital's rule, we find that  $\lim_{x\to 0^+}(e^x-1)/(xe^x)=\lim_{x\to 0^+}(1+x)^{-1}=1$ . Hence,

$$|\theta_{i,j}| \leq 1.$$

Let

$$\eta_j = r_j + t_j \beta_1 - \eta_0$$
 and  $\zeta_j = s_j + t_j \beta_2 - \zeta_0$ ,

so  $|\eta_i| \leq \eta_0$  and  $|\zeta_i| \leq \zeta_0$ . Since,

$$\binom{r_jb_3'+t_jb_1'}{k_i} = \binom{b_3'\left(\eta_j+\eta_0\right)}{k_i} = \frac{b_3'^{k_i}}{k_i!}\eta_j^{k_i} + \text{terms in } \eta_j \text{ of degree less than } k_i,$$

and similarly for  $\binom{s_jb_3''+t_jb_2''}{m_i}$ , using the multilinearity of determinants we obtain the formula

$$\Delta = \det \left( \frac{b_3^{\prime \, k_i} b_3^{\prime \prime m_i}}{k_i! \, m_i!} \eta_j^{\, k_i} \zeta_j^{\, m_i} \alpha_1^{\, \ell_i r_j} \alpha_2^{\, \ell_i s_j} \alpha_3^{\, \ell_i t_j} \right).$$

Combining this with (3.5), along with the definitions of  $\lambda_i$ ,  $M_1$ ,  $M_2$  and  $M_3$ , it follows that

$$\Delta = \alpha_1^{M_1} \alpha_2^{M_2} \alpha_3^{M_3} \det \left( \frac{b_3'^{k_i} b_3''^{m_i}}{k_i! m_i!} \eta_j^{k_i} \zeta_j^{m_i} \alpha_1^{\lambda_i (r_j + t_j \beta_1)} \alpha_2^{\lambda_i (s_j + t_j \beta_2)} \left( 1 + \Lambda' \theta_{i,j} \right) \right).$$

Since  $\sum_i \lambda_i = 0$ , we deduce from this and the definitions of  $\eta_j$  and  $\zeta_j$  that

<span id="page-11-3"></span><span id="page-11-2"></span>
$$\Delta = \alpha_1^{M_1} \alpha_2^{M_2} \alpha_3^{M_3} \det \left( \frac{{b_3'}^{k_i} {b_3''}^{m_i}}{k_i! \ m_i!} \eta_j^{\ k_i} \zeta_j^{\ m_i} \alpha_1^{\lambda_i \eta_j} \alpha_2^{\lambda_i \zeta_j} \left( 1 + \Lambda' \theta_{i,j} \right) \right).$$

Expanding this determinant, we obtain

(3.10) 
$$\Delta = \alpha_1^{M_1} \alpha_2^{M_2} \alpha_3^{M_3} \sum_{\mathcal{I} \subset \mathcal{N}} (\Lambda')^{N-|\mathcal{I}|} \Delta_{\mathcal{I}},$$

where  $\mathcal{I}$  runs over all subsets of  $\mathcal{N} = \{1, \dots, N\}$  and  $\Delta_{\mathcal{I}}$  is defined in (3.8).

From Schwarz' Lemma (see, for example, Lemma 2.3 on page 37 of [31]), we have

(3.11) 
$$|\Psi_{\mathcal{I}}(1)| \le \rho^{-J_{\mathcal{I}}} \cdot \max_{|x|=\rho} |\Psi_{\mathcal{I}}(x)|,$$

recalling that  $J_{\mathcal{I}} = \operatorname{ord}_{x=0} (\Psi_{\mathcal{I}}(x))$ .

12

Since  $|\theta_{i,j}| \leq 1$ , expanding the determinant  $\Psi_{\mathcal{I}}$  shows that

$$|\Psi_{\mathcal{I}}(x)| \leq N! \max_{\sigma \in \mathfrak{S}(\mathcal{N})} \left| \prod_{i=1}^{N} \phi_i \left( x \eta_{\sigma(i)}, x \zeta_{\sigma(i)} \right) \right|,$$

where  $\mathfrak{S}(\mathcal{N})$  is the group of all permutations of  $\mathcal{N}$ . For any  $\sigma \in \mathfrak{S}(\mathcal{N})$  and any x satisfying  $|x| \leq \rho$ , we also have

$$\left| \prod_{i=1}^{N} \phi_i \left( x \eta_{\sigma(i)}, x \zeta_{\sigma(i)} \right) \right| \leq \frac{b_3'^{\sum k_i} b_3''^{\sum m_i}}{\prod k_i! \prod m_i!} \left( \rho \eta_0 \right)^{\sum k_i} \left( \rho \zeta_0 \right)^{\sum m_i} \left| \alpha_1^{\sum \lambda_i \eta_{\sigma(i)} x} \right| \cdot \left| \alpha_2^{\sum \lambda_i \zeta_{\sigma(i)} x} \right|,$$

since  $|\eta_j| \leq \eta_0$  and  $|\zeta_j| \leq \zeta_0$ .

Note that all the sums and products on right-hand side are for i = 1, ..., N. This will also be the case for all sums and products that follow which have i as the index, but without explicit lower and upper bounds on i.

Since  $|\exp(z)| \le \exp(|z|)$ , it follows that

<span id="page-12-0"></span>(3.12) 
$$\max_{|x|=\rho} |\Psi_{\mathcal{I}}(x)| \leq N! \frac{b_3^{\prime \sum k_i} b_3^{\prime \prime \sum m_i}}{\prod k_i! \prod m_i!} (\rho \eta_0)^{\sum k_i} (\rho \zeta_0)^{\sum m_i} \times \max_{\sigma \in \mathfrak{S}(\mathcal{N})} \exp \left\{ \rho \left( \left| \sum \lambda_i \eta_{\sigma(i)} \right| \left| \log \alpha_1 \right| + \left| \sum \lambda_i \zeta_{\sigma(i)} \right| \left| \log \alpha_2 \right| \right) \right\}.$$

Using the relation  $\sum_{i=1}^{N} \lambda_i = 0$ , we get

$$\begin{split} \sum_{i=1}^{N} \lambda_{i} \eta_{\sigma(i)} &= \sum_{i=1}^{N} \lambda_{i} \left( r_{\sigma(i)} + t_{\sigma(i)} \beta_{1} \right) \\ &= \sum_{i=1}^{N} \left( \ell_{i} - \frac{L-1}{2} \right) r_{\sigma(i)} + \beta_{1} \sum_{i=1}^{N} \left( \ell_{i} - \frac{L-1}{2} \right) t_{\sigma(i)} \\ &= \sum_{i=1}^{N} \ell_{i} r_{\sigma(i)} - M_{1} + \beta_{1} \sum_{i=1}^{N} \ell_{i} t_{\sigma(i)} - \beta_{1} M_{3}. \end{split}$$

Thus, from Lemma 3.2,

$$\left| \sum_{i=1}^{N} \lambda_i \eta_{\sigma(i)} \right| \le G_1 + \beta_1 G_3.$$

In a similar way,

$$\left| \sum_{i=1}^{N} \lambda_i \zeta_{\sigma(i)} \right| \le G_2 + \beta_2 G_3.$$

Recalling that  $b_3 |\log \alpha_3| = b_1 |\log \alpha_1| + b_2 |\log \alpha_2| \pm |\Lambda|$ , it follows that

<span id="page-12-1"></span>(3.13) 
$$\exp\left\{\rho\left(\left|\sum \lambda_{i}\eta_{\sigma(i)}\right| \left|\log \alpha_{1}\right| + \left|\sum \lambda_{i}\zeta_{\sigma(i)}\right| \left|\log \alpha_{2}\right|\right)\right\} \\ \leq \exp\left\{\rho\left(\left(G_{1} + \beta_{1}G_{3}\right) \left|\log \alpha_{1}\right| + \left(G_{2} + \beta_{2}G_{3}\right) \left|\log \alpha_{2}\right|\right)\right\} \\ \leq \exp\left\{\rho\left(G_{1} \left|\log \alpha_{1}\right| + G_{2} \left|\log \alpha_{2}\right| + G_{3}\left(\left|\log \alpha_{3}\right| + \frac{\left|\Lambda\right|}{b_{3}}\right)\right)\right\}.$$

Recalling (3.9) and applying the definitions for the quantities that arise, we have

$$\begin{split} \rho G_3 \frac{|\Lambda|}{b_3} &= \rho g \frac{NLT}{b_3} \frac{|\Lambda|}{2} = \frac{\rho g K(K+1) L}{2} \frac{\Lambda'}{e^{LT|\Lambda|/(2b_3)}} \leq \frac{\rho g K(K+1) L \Lambda'}{2} \leq \frac{\rho K(K+1) L \Lambda'}{8} \\ &< \frac{\rho K(K+1) L}{8 \rho^{KL}}. \end{split}$$

By looking at the partial derivatives of this last expression with respect to  $\rho$ , K and L, we see that it is a non-increasing function in each of these provided that  $KL\log(\rho) \geq 2$  and  $KL \geq 1$ . These conditions hold for  $K \geq 3$ ,  $L \geq 5$  and  $\rho \geq 2$ . For K = 3, L = 5 and  $\rho = 2$ , we find that  $\rho K^2 L / (4\rho^{KL}) < 0.0005$ . Hence

(3.14) 
$$\rho G_3 \frac{|\Lambda|}{b_3} < 0.001.$$

Combining, (3.10), (3.11), (3.12), (3.13) and (3.14), we find that condition (3.9) implies the upper bound

<span id="page-13-0"></span>
$$\log |\Delta| < \sum_{i=1}^{3} M_{i} \log |\alpha_{i}| + \rho \sum_{i=1}^{3} G_{i} |\log \alpha_{i}| + \log(N!) + N \log(2) + \log(\rho) \sum_{i} (k_{i} + m_{i})$$

$$+ \log \left( \frac{(b'_{3} \eta_{0})^{\sum k_{i}}}{\prod k_{i}!} \frac{(b''_{3} \zeta_{0})^{\sum m_{i}}}{\prod m_{i}!} \max_{\mathcal{I} \subseteq \mathcal{N}} \frac{|\Lambda'|^{N - |\mathcal{I}|}}{\rho^{J_{\mathcal{I}}}} \right) + 0.001.$$

<span id="page-13-1"></span>Under condition (3.9), we have

(3.15) 
$$\frac{|\Lambda'|^{N-|\mathcal{I}|}}{\rho^{J_{\mathcal{I}}}} \le \rho^{-KL(N-|\mathcal{I}|)-J_{\mathcal{I}}}$$

(note that if  $N = |\mathcal{I}|$ , then we need  $\leq$  here, rather than the < in (3.9)).

From Lemma 3.6, we obtain  $J_{\mathcal{I}} \geq \Theta(K-1, |\mathcal{I}|)$ . Note that our matrix is not of exactly the same form as used in Lemma 3.6, as we have functions in the entries,  $\Psi_{\mathcal{I}}(x)_{i,j}$  when  $i \notin \mathcal{I}$ , rather than complex numbers. But since the  $\phi_i$ 's are the product of polynomials and analytic functions we can write them as power series (some possibly truncated). Since  $\Psi_{\mathcal{I}}(x)$  is a determinant, it is multilinear, these entries cannot reduce  $J_{\mathcal{I}}$  (see the proof of Lemma 7.2 of [31] for more details).

So applying equation (3.15), Lemma 3.4 and using the relations

$$\sum_{i=1}^{N} (k_i + m_i) = L \sum_{k=0}^{K-1} \left( \sum_{m=0}^{K-1-k} k + m \right) = L \sum_{k=0}^{K-1} \frac{(K-1+k)(K-k)}{2} = \frac{KL(K+1)(K-1)}{3}$$
$$= \frac{2N(K-1)}{3},$$

we obtain

$$\log(\rho) \sum_{i} (k_{i} + m_{i}) + \log\left(\max_{\mathcal{I} \subseteq \mathcal{N}} \frac{|\Lambda'|^{N - |\mathcal{I}|}}{\rho^{J_{\mathcal{I}}}}\right)$$

$$\leq \log(\rho) \left(\frac{2N(K - 1)}{3} - KL(N - |\mathcal{I}|) - J_{\mathcal{I}}\right)$$

$$\leq \log(\rho) \left(\frac{2N(K - 1)}{3} - KL(N - |\mathcal{I}|) - \Theta(K - 1, |\mathcal{I}|)\right)$$

$$\leq \log(\rho) \left(\frac{2N(K - 1)}{3} - \frac{N^{2}}{2K} \left(1 + \frac{2}{L} - \frac{6}{KL} - \frac{1}{3L^{2}}\right)\right)$$

$$= -\log(\rho) \frac{N^{2}}{2K} \left(1 - \frac{2}{3L} - \frac{2}{3KL} - \frac{1}{3L^{2}} - \frac{16}{3K^{2}L}\right).$$

Also note that

(3.16) 
$$\sum_{i=1}^{N} k_i = L \sum_{k=0}^{K-1} (K-k)k = \frac{K(K-1)(K+1)L}{6} = \frac{N(K-1)}{3}.$$

So using the definition of b in (2.5), we see that

<span id="page-14-1"></span>
$$b^{N(K-1)/3} = (b_3' \eta_0)^{N(K-1)/3} (b_3'' \zeta_0)^{N(K-1)/3} \left( \prod_{k=1}^{K-1} (k!)^{K-k} \right)^{-2L}$$
$$= \frac{(b_3' \eta_0)^{\sum k_i}}{\prod k_i!} \frac{(b_3'' \zeta_0)^{\sum m_i}}{\prod m_i!}.$$

This completes the proof of the proposition.

3.4. A lower bound for  $|\Delta|$ . Liouville's inequality is the key tool that we need to obtain a lower bound for  $|\Delta|$ . The version of Liouville inequality that we use is the same as in [20] (p. 298–299) (also see Exercises 3.3(a) and 3.5 on pages 106–107 of [31]).

<span id="page-14-0"></span>**Lemma 3.8.** Let  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  be non-zero algebraic numbers and a polynomial  $f \in \mathbb{Z}[X_1, X_2, X_3]$  such that  $f(\alpha_1, \alpha_2, \alpha_3) \neq 0$ , then

$$|f\left(\alpha_{1},\alpha_{2},\alpha_{3}\right)| \geq |f|^{-\mathcal{D}+1} \left(\alpha_{1}^{*}\right)^{d_{1}} \left(\alpha_{2}^{*}\right)^{d_{2}} \left(\alpha_{3}^{*}\right)^{d_{3}} \times \exp\left\{-\mathcal{D}\left(d_{1} \operatorname{h}\left(\alpha_{1}\right) + d_{2} \operatorname{h}\left(\alpha_{2}\right) + d_{3} \operatorname{h}\left(\alpha_{3}\right)\right)\right\},$$

$$where \ \mathcal{D} = \left[\mathbb{Q}\left(\alpha_{1},\alpha_{2},\alpha_{3}\right) : \mathbb{Q}\right] / \left[\mathbb{R}\left(\alpha_{1},\alpha_{2},\alpha_{3}\right) : \mathbb{R}\right],$$

$$d_i = \deg_{X_i} f, \quad i = 1, 2, 3, \qquad |f| = \max \left\{ |f\left(z_1, z_2, z_3\right)| : |z_i| \le 1, \ i = 1, 2, 3 \right\},$$

and  $h(\alpha)$  is the absolute logarithmic height of the algebraic number  $\alpha$ , and  $\alpha^* = \max\{1, |\alpha|\}$ .

Using Lemma 3.8, we get the following lemma – also see Proposition 12.6 in [9].

<span id="page-14-2"></span>**Proposition 3.9.** If  $\Delta \neq 0$ , then

$$\log |\Delta| \ge -\frac{\mathcal{D} - 1}{2} N \log(N) + \sum_{i=1}^{3} (M_i + G_i) \log |\alpha_i| - 2\mathcal{D} \sum_{i=1}^{3} G_i \operatorname{h}(\alpha_i)$$
$$-\frac{\mathcal{D} - 1}{3} (K - 1) N \log(b).$$

*Proof.* From (2.6), we have  $\Delta = P(\alpha_1, \alpha_2, \alpha_3)$  where  $P \in \mathbb{Z}[X_1, X_2, X_3]$  is given by

$$P(X_1, X_2, X_3) = \sum_{\sigma \in \mathfrak{S}_N} sg(\sigma) \left( \prod_{i=1}^N \binom{r_{\sigma(i)}b_3' + t_{\sigma(i)}b_1'}{k_i} \binom{s_{\sigma(i)}b_3'' + t_{\sigma(i)}b_2''}{m_i} \right) X_1^{n_{r,\sigma}} X_2^{n_{s,\sigma}} X_3^{n_{t,\sigma}},$$

where  $sg(\sigma)$  is the signature of the permutation,  $\sigma$ ,

$$n_{r,\sigma} = \sum_{i=1}^{N} \ell_i r_{\sigma(i)}, \quad n_{s,\sigma} = \sum_{i=1}^{N} \ell_i s_{\sigma(i)} \quad \text{and} \quad n_{t,\sigma} = \sum_{i=1}^{N} \ell_i t_{\sigma(i)}.$$

By Lemma 3.2,

$$\left| \deg_{X_i} P - M_i \right| \le G_i$$
, for  $i = 1, 2, 3$ .

Let

$$V_i = |M_i + G_i|, \qquad U_i = [M_i - G_i], \quad i = 1, 2, 3,$$

then

$$\Delta = \alpha_1^{V_1} \alpha_2^{V_2} \alpha_3^{V_3} \widetilde{P} \left( \alpha_1^{-1}, \alpha_2^{-1}, \alpha_3^{-1} \right),$$

where

$$\deg_{X_i} \widetilde{P} \le V_i - U_i, \quad i = 1, 2, 3.$$

By our Liouville estimate

$$\log \left| \widetilde{P}\left(\alpha_1^{-1}, \alpha_2^{-1}, \alpha_3^{-1}\right) \right| \ge -(\mathcal{D} - 1) \log \left| \widetilde{P} \right| - \mathcal{D} \sum_{i=1}^{3} \left(V_i - U_i\right) \operatorname{h}\left(\alpha_i\right),$$

recalling from our assumptions at the start of Section 2 that  $|\alpha_i| \ge 1$ , and hence  $(\alpha_i^{-1})^* = 1$ , for i = 1, 2, 3.

Now we have to find an upper bound for  $\left|\widetilde{P}\right|$  (or for |P|, which is equal to  $\left|\widetilde{P}\right|$ ). By the multilinearity of the determinant, for all  $\eta, \zeta \in \mathbb{C}$ ,

$$P(z_1, z_2, z_3) = \det \left( \frac{(r_j b_3' + t_j b_1' - \eta)^{k_i}}{k_i!} \frac{(s_j b_3'' + t_j b_2'' - \zeta)^{m_i}}{m_i!} z_1^{\ell_i r_j} z_2^{\ell_i s_j} z_3^{\ell_i t_j} \right).$$

Choose

$$\eta = \frac{(R-1)b_3' + (T-1)b_1'}{2}, \quad \zeta = \frac{(S-1)b_3'' + (T-1)b_2''}{2}$$

Notice that, for  $1 \le j \le N$ 

$$|r_jb_3' + t_jb_1' - \eta|^{k_i} \le \left(\frac{(R-1)b_3 + (T-1)b_1}{2d_1}\right)^{k_i}, \quad |s_jb_3'' + t_jb_2'' - \zeta|^{k_i} \le \left(\frac{(S-1)b_3 + (T-1)b_2}{2d_2}\right)^{m_i}$$

and recall from (3.16) that

$$\sum_{i=1}^{N} k_i = \sum_{i=1}^{N} m_i = \frac{N(K-1)}{3}.$$

So Hadamard's inequality implies

$$\begin{split} |P| \leq & N^{N/2} \left( \frac{(R-1)b_3 + (T-1)b_1}{2d_1} \right)^{(K-1)N/3} \left( \frac{(S-1)b_3 + (T-1)b_2}{2d_2} \right)^{(K-1)N/3} \\ & \times \left( \prod_{i=1}^N k_i! \right)^{-1} \left( \prod_{i=1}^N m_i! \right)^{-1}. \end{split}$$

Recalling the definition of b, we get

$$|P| \le N^{N/2} b^{(K-1)N/3}.$$

Collecting all the above estimates, we find

$$\log |\Delta| \ge -(\mathcal{D}-1) \left(\log \left(N^{N/2}\right) + \frac{(K-1)N}{3} \log b\right) - \mathcal{D} \sum_{i=1}^{3} \left(V_i - U_i\right) \ln \left(\alpha_i\right) + \sum_{i=1}^{3} V_i \log |\alpha_i|.$$

The inequalities D h (αi) ≥ log |α<sup>i</sup> | ≥ 0 imply

$$V_i \log |\alpha_i| - \mathcal{D}(V_i - U_i) h(\alpha_i) \ge (M_i + G_i) \log |\alpha_i| - 2\mathcal{D}G_i h(\alpha_i)$$

and the result follows.

3.5. Synthesis. Here we combine the upper and lower bounds for |∆| that we obtained in the two previous subsections.

<span id="page-16-0"></span>Proposition 3.10. *With the previous notation, if* K ≥ 3*,* L ≥ 5*,* ρ ≥ 2*, and if* ∆ 6= 0 *then* Λ ′ <sup>≥</sup> <sup>ρ</sup> −KL

*provided that*

$$\left(\frac{KL}{2} + \frac{L}{2} - 0.37K - 2\right)\log\rho \ge (\mathcal{D} + 1)\log N + gL\left(a_1R + a_2S + a_3T\right) + \frac{2\mathcal{D}(K - 1)}{3}\log b,$$

*where the* a<sup>i</sup> *are positive real numbers which satisfy*

$$a_i \ge \rho |\log \alpha_i| - \log |\alpha_i| + 2\mathcal{D} \operatorname{h}(\alpha_i)$$
 for  $i = 1, 2, 3$ .

*Proof.* Under the hypotheses of the Propositions [3.7](#page-11-0) and [3.9](#page-14-2) (which include the hypothesis that Λ ′ < ρ<sup>−</sup>KL from [\(3.9\)](#page-11-1)), we get

$$-\frac{\mathcal{D}-1}{2}N\log(N) + \sum_{i=1}^{3} (M_i + G_i)\log|\alpha_i| - 2\mathcal{D}\sum_{i=1}^{3} G_i \ln(\alpha_i) - \frac{\mathcal{D}-1}{3}(K-1)N\log(b)$$

$$< \sum_{i=1}^{3} M_i \log|\alpha_i| + \rho \sum_{i=1}^{3} G_i |\log \alpha_i| + \log(N!) + N\log 2 + \frac{N}{3}(K-1)\log b$$

$$-\frac{N^2}{2K} \left(1 - \frac{2}{3L} - \frac{2}{3KL} - \frac{1}{3L^2} - \frac{16}{3K^2L}\right) \log \rho + 0.001.$$

After combining like terms, we obtain

$$\frac{N^2}{2K} \left(1 - \frac{2}{3L} - \frac{2}{3KL} - \frac{1}{3L^2} - \frac{16}{3K^2L}\right) \log \rho$$

$$< \frac{\mathcal{D} - 1}{2} N \log N + \sum_{i=1}^{3} G_i \left( \rho \left| \log \alpha_i \right| - \log |\alpha_i| + 2 \mathcal{D} \operatorname{h} \left( \alpha_i \right) \right) + \log(N!) + N \log(2) + \frac{K - 1}{3} \mathcal{D} N \log(b) + 0.001.$$

Applying N! < N(N/e) <sup>N</sup> (which holds for <sup>N</sup> <sup>≥</sup> 7), then dividing both sides by N/2, it follows that

$$\left( \frac{KL}{2} + \frac{L}{2} - \left( \frac{1}{3} + \frac{1}{6L} \right) K - \frac{2}{3} - \frac{3}{K} - \frac{1}{6L} - \frac{8}{3K^2} \right) \log \rho$$

$$< (\mathcal{D} + 1) \log N + (2/N) \sum_{i=1}^{3} G_i \left( \rho \left| \log \alpha_i \right| - \log \left| \alpha_i \right| + 2\mathcal{D} \operatorname{h} \left( \alpha_i \right) \right) + \frac{2 \log(N)}{N} - 2 \log(e/2)$$

$$+ \frac{2(K-1)\mathcal{D}}{3} \log(b) + 0.002/N.$$

For  $K \ge 3$  and  $L \ge 5$ , we have 1/3 + 1/(6L) = 0.366... and  $2/3 + 3/K + 1/(6L) + 8/(3K^2) = 1.9962...$ , we have

$$\left(\frac{KL}{2} + \frac{L}{2} - 0.37K - 2\right) \log \rho < (\mathcal{D} + 1) \log N + (2/N) \sum_{i=1}^{3} G_i \left(\rho |\log \alpha_i| - \log |\alpha_i| + 2\mathcal{D} \ln (\alpha_i)\right) + \frac{2 \log(N)}{N} - 2 \log(e/2) + \frac{2(K-1)\mathcal{D}}{3} \log(b) + 0.002/N.$$

The proof now follows from  $2\log(N)/N - 2\log(e/2) + 0.002/N < 0$  for  $N \ge 6$  and the definitions of the  $G_i$ 's in (2.2) and applying the contrapositive to show that the assumption that  $\Lambda' < p^{-KL}$  does not hold.

3.6. A zero lemma. To use Proposition 3.9, we need to find conditions under which our determinant  $\Delta$  is non-zero, a so-called *zero lemma*. We use a zero lemma due to N. Gouillon (see [14, Théorème 2.1], which is a refinement of Théorème 1 of [13]. In fact, in our formulation below, we state Gouillon's result not just for  $\mathbb{C}$ , as he does, but for any algebraically closed field of characteristic zero – there are no changes required to his proof. Also Gouillon's result applies to multiplicities. We ignore multiplicities of the zeroes here.

Let  $\mathbb{K}$  be an algebraically closed field of characteristic zero and let  $d_0$  and  $d_1$  be two non-negative integers which are not both zero. We denote by G the group  $\mathbb{K}^{d_0} \times (\mathbb{K}^{\times})^{d_1}$  The group law on G will be written additively, hence its neutral element is denoted by  $\mathbf{0}_G$ . When  $\Sigma_1, \ldots, \Sigma_n$  are finite subsets of G, we define

$$\Sigma_1 + \cdots + \Sigma_n = \{\sigma_1 + \cdots + \sigma_n : \sigma_1 \in \Sigma_1, \dots, \sigma_n \in \Sigma_n\}$$

<span id="page-17-0"></span>**Proposition 3.11.** Suppose that K and L are positive integers and that  $\Sigma_1$ ,  $\Sigma_2$  and  $\Sigma_3$  are non-empty finite subsets of  $\mathbb{K}^2 \times \mathbb{K}^\times$  such that

<span id="page-17-1"></span>
$$(3.17) \qquad \begin{cases} \operatorname{Card} \left\{ \lambda x_1 + \mu x_2 : \exists y \in \mathbb{K}^{\times} \text{ with } (x_1, x_2, y) \in \Sigma_1 \right\} > K, \quad \forall (\lambda, \mu) \in \mathbb{K}^2 \setminus \{(0, 0)\}, \\ \operatorname{Card} \left\{ y : \exists (x_1, x_2) \in \mathbb{K}^2 \text{ with } (x_1, x_2, y) \in \Sigma_1 \right\} > L, \end{cases}$$

<span id="page-17-3"></span>(3.18) 
$$\begin{cases} \operatorname{Card} \{ (\lambda x_1 + \mu x_2, y) : (x_1, x_2, y) \in \Sigma_2 \} & > 2KL, \quad \forall (\lambda, \mu) \in \mathbb{K}^2 \setminus \{ (0, 0) \}, \\ \operatorname{Card} \{ (x_1, x_2) : \exists y \in \mathbb{K}^\times \text{ with } (x_1, x_2, y) \in \Sigma_2 \} & > K^2, \end{cases}$$

and

(3.19) 
$$\operatorname{Card}(\Sigma_3) > 3K^2L.$$

Then the only polynomial  $P \in \mathbb{K}[X_1, X_2, Y]$  of total degree at most K in  $X_1$  and  $X_2$  and of degree at most L in Y which is zero on the set  $\Sigma_1 + \Sigma_2 + \Sigma_3$  is the zero polynomial.

The proof of this proposition is based on the following generalisation of a special case of a result due to Gouillon.

**Lemma 3.12.** Let K and L be positive integers,  $\mathbb{K}$  be an algebraically closed field of characteristic zero and  $\Sigma_1, \Sigma_2, \Sigma_3$  be non-empty finite subsets of  $\mathbb{K}^2 \times \mathbb{K}^{\times}$ .

Suppose that the following conditions are satisfied.

(1) For j = 1 and j = 2 and for all K-subspaces, W, of  $\mathbb{K}^2$  of dimension at most 2 - j, we have

<span id="page-17-2"></span>
$$\operatorname{Card}\left(\frac{\Sigma_j + (W \times \mathbb{K}^{\times})}{W \times \mathbb{K}^{\times}}\right) > K^j.$$

(2) For each of j = 1, j = 2 and j = 3 and for all  $\mathbb{K}$ -subspaces, W, of  $\mathbb{K}^2$  of dimension at most 3 - j, we have

$$\operatorname{Card}\left(\frac{\Sigma_j + (W \times \{1\})}{W \times \{1\}}\right) > jK^{j-1}L.$$

Then the only polynomial  $P \in \mathbb{K}[X_1, X_2, Y]$  of total degree at most K in  $X_1$  and  $X_2$  and of degree at most L in Y which is zero on the set  $\Sigma_1 + \Sigma_2 + \Sigma_3$  is the zero polynomial.

*Proof.* This is based on Théorème 2.1 in [14] in the special case of m=2 and  $T_1=\cdots=T_{m+1}=0$ . The only difference is that he stated and proved his result only for  $\mathbb C$  in place of our  $\mathbb K$ . However, his proof only requires that the field be algebraically closed and of characteristic 0, rather than requiring any additional properties of  $\mathbb C$ .

We have taken his  $T_1 = \cdots = T_{m+1} = 0$  since we are only concerned with the zeroes themselves, not their multiplicities. Also we have used the notation of Waldschmidt [31], which is itself based on the notation of Philippon [26], instead of Gouillon's similar, but not identical, notation.

Proof of Proposition 3.11. We only show that case j = 1 of Gouillon's condition (1) follows from the conditions in our proposition (the first part of condition (3.17) of our proposition, in particular), as the proofs of the others are very similar.

<span id="page-18-0"></span>In this case, there exists a  $\mathbb{K}$ -subspace, W, of  $\mathbb{K}^2$  of dimension either 0 or 1. If the dimension of W is 0, then

(3.20) 
$$\operatorname{Card}\left(\frac{\Sigma_{1} + (W \times \mathbb{K}^{\times})}{W \times \mathbb{K}^{\times}}\right) = \operatorname{Card}\left\{(x_{1}, x_{2}) : \exists y \in \mathbb{K}^{\times} \text{ with } (x_{1}, x_{2}, y) \in \Sigma_{1}\right\}.$$

This is because  $(x_1, x_2, y) + (\{(0, 0)\} \times \mathbb{K}^{\times}) = (x_1, x_2, 1) + (\{(0, 0)\} \times \mathbb{K}^{\times})$  for any  $(x_1, x_2, y) \in \Sigma_1$  and each coset,  $(x_1, x_2, 1) + (\{(0, 0)\} \times \mathbb{K}^{\times})$ , is distinct.

The first part of our condition (3.17) implies that the cardinality in (3.20) exceeds K.

If the dimension of W is 1, then this subspace is

$$\{(x_1, x_2) \in \mathbb{K}^2 : \lambda x_1 + \mu x_2 = 0\}$$

for some  $(\lambda, \mu) \in \mathbb{K}^2 \setminus \{(0, 0)\}.$ 

For any  $(\lambda, \mu) \in \mathbb{K}^2 \setminus \{(0,0)\}$ , there is a bijection between this set and the set in the first part of condition (3.17) of our proposition (note that all  $(x_1, x_2, y) \in \Sigma_1$  with  $x_1$  and  $x_2$  fixed map to the same element in the set in Gouillon's condition (1) with j = 1). So the first part of condition (3.17) of our proposition ensures that Gouillon's condition (1) holds for j = 1.

Continuing in a very similar way, we can show that the conditions in our proposition imply that Gouillon's conditions hold. Hence our conclusion follows from his result.  $\Box$ 

Remark. Equation (3.20) illustrates how the sets on the left-hand sides of (3.17)–(3.19) in Proposition 3.11 arise. They are related to sets of classes of the form  $(\Sigma_i + H)/H$  for various algebraic subgroups, H, of  $\mathbb{K}^2 \times \mathbb{K}^\times$ . Such algebraic subgroups, H, are the obstruction subgroups introduced to the study of zero estimates and multiplicity estimates by Philippon [26].

Also note that any algebraic subgroup of the product of an additive group by a multiplicative group is a product of a subgroup of the additive group and a subgroup of the multiplicative group.

Remark 3.13. For j = 1, 2, 3, we shall consider finite sets  $\Sigma_i$  defined by

<span id="page-18-1"></span>
$$(3.21) \Sigma_j = \{ (r + t\beta_1, s + t\beta_2, \alpha_1^r \alpha_2^s \alpha_3^t) : 0 \le r \le R_j, 0 \le s \le S_j, 0 \le t \le T_j \},$$

where  $R_j$ ,  $S_j$  and  $T_j$  are positive integers,  $\beta_1 = b_1/b_3 = b_1'/b_3'$  and  $\beta_2 = b_2/b_3 = b_2''/b_3''$  are as in (2.3). This choice corresponds to the entries of the arithmetical matrix used in the definition of  $\Delta$  in (2.6).

3.7. **Degeneracies.** If the conditions in our zero lemma do not all hold, then there will be a linear dependence relation over  $\mathbb{Q}$  that the  $b_i$ 's in our linear form satisfy (see conditions (2.14) and (C2) in Theorem 2.1). We refer to such cases as degeneracies and present results in this subsection for how we handle them.

<span id="page-19-0"></span>Remark 3.14. Note that there is an alternative approach due to Waldschmidt for handling the degenerate case (see the discussion at the end of Section 7.1 of [31, pp. 191–192]). This alternative approach is more efficient in its dependence on b ( $\log^2(b)$  rather than  $\log^{8/3}(b)$  as in Subsection 5.3). This would considerably simplify our treatment of the degenerate case as well as the statement of Theorem 2.1. Our attempts to apply it have yielded larger constants, and hence weaker results. But Waldschmidt's approach certainly warrants further efforts.

Concerning the group,  $\mathbb{C}^2 \times \mathbb{C}^{\times}$ , the following elementary lemma is important.

<span id="page-19-1"></span>**Lemma 3.15.** The following conditions are equivalent.

(a) The map

$$\psi: \mathbb{Z}^3 \to \mathbb{C}^2 \times \mathbb{C}^\times, \quad (r, s, t) \mapsto (r + \beta_1 t, s + \beta_3 t, \alpha_1^r \alpha_2^s \alpha_3^t)$$

is not one-to-one (not injective).

(b) There exists some positive integer m such that

$$\alpha_3^{mb_3} = \alpha_1^{mb_1} \alpha_2^{mb_2}$$

(c) The number  $\Lambda = b_1 \log \alpha_1 + b_2 \log \alpha_2 - b_3 \log \alpha_3$  belongs to the set  $i\pi \mathbb{Q}$ .

*Proof.* Clearly, without loss of generality, we may assume that  $gcd(b_1, b_2, b_3) = 1$ .

Recall our notation from (2.3) with  $d_1 = \gcd(b_1, b_3)$  and  $d_2 = \gcd(b_2, b_3)$ . Since  $\gcd(b_1, b_2, b_3) = 1$ , we have  $\gcd(d_1, d_2) = 1$ . Thus

$$b_3 = d_1 d_2 \widetilde{b_3}$$
 (say),  $b'_3 = d_2 \widetilde{b_3}$ ,  $b''_3 = d_1 \widetilde{b_3}$ .

After these preliminaries, we prove the implication  $(a) \Rightarrow (b)$ . Suppose that the map  $\psi$  is not injective. Then there exist rational integers r, s, t, not all zero, such that

$$\psi(r, s, t) = (0, 0, 1).$$

That is,

$$r + t\beta_1 = 0$$
,  $s + t\beta_2 = 0$ ,  $\alpha_1^r \alpha_2^s \alpha_3^t = 1$ .

The first relation implies  $r=-kb_1'$  for some rational integer, k. In fact, we have  $k=t/b_3'$ . Thus  $t=kb_3'=kd_2\widetilde{b_3}$ . Similarly, from the second relation we have  $s=-\ell b_2''$ , where  $\ell=t/b_3''$ , so  $t=\ell b_3''=\ell d_1\widetilde{b_3}$ , for some rational integer  $\ell$ . In particular,  $kd_2=\ell d_1$ , hence there exists  $m\in\mathbb{Z}$  such that  $k=md_1$  and  $\ell=md_2$ . Thus

$$r = -mb_1$$
,  $s = -mb_2$  and  $t = mb_3$ .

Since at least one of r, s and t is non-zero, it follows that  $m \neq 0$ . Thus the third relation gives

$$\alpha_3^{mb_3} = \alpha_1^{mb_1} \alpha_3^{mb_3},$$

as wanted.

Clearly, (b) implies (c).

To show that (c) implies (a), we suppose that (c) holds, *i.e.* that  $m\Lambda$  belongs to  $2i\pi\mathbb{Z}$  for some positive rational integer m. Then it is clear that  $\psi(mb_1, mb_2, -mb_3) = (0, 0, 1)$ , proving that the map  $\psi$  is not injective.

<span id="page-20-0"></span>**Lemma 3.16.** If  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$  are non-zero complex numbers such that (for example)  $\alpha_1$  and  $\alpha_2$  are multiplicatively independent and  $\alpha_3 \neq 1$  is a root of unity, and if  $\log \alpha_j$  is any determination of the logarithm of  $\alpha_j$  for j=1, 2, 3, then the numbers  $\log \alpha_1$ ,  $\log \alpha_2$  and  $\log \alpha_3$  are linearly independent over the rationals.

Furthermore, if  $b_1$ ,  $b_2$  and  $b_3$  are rational integers with at least one of  $b_1$  and  $b_2$  non-zero, then the number  $b_1 \log \alpha_1 + b_2 \log \alpha_2 + b_3 \log \alpha_3$  does not belong to the set  $i\pi \mathbb{Q}$ .

*Proof.* Suppose that

$$\Lambda = b_1 \log \alpha_1 + b_2 \log \alpha_2 - b_3 \log \alpha_3 = 0$$

where  $b_1$ ,  $b_2$  and  $b_3$  are rational integers not all equal to zero. Then  $\alpha_3^{b_3} = \alpha_1^{b_1}\alpha_2^{b_2}$ . Assume that  $\alpha_3^d = 1$  with d > 1, then  $\alpha_2^{db_2} = \alpha_1^{-db_1}$ , which implies  $b_1 = b_2 = 0$  since  $\alpha_1$  and  $\alpha_2$  are multiplicatively independent. Since we assumed that  $b_1$ ,  $b_2$  and  $b_3$  are not all equal to zero, it follows that  $b_3 \neq 0$  and so  $\Lambda = b_3 \log \alpha_3 \neq 0$ , since  $\alpha_3 \neq 1$ . This contradiction proves the first claim.

Noting that  $\log \alpha_3 = 2\pi i m/n$  with  $n \nmid m$ , the second claim follows from the first one.

The following very elementary lemma will be useful when investigating conditions (3.17) and (3.18) of Proposition 3.11.

<span id="page-20-2"></span>**Lemma 3.17.** Suppose that  $b_1$ ,  $b_2$  and  $b_3$  are positive rational integers which are coprime. Let R, S and T be positive integers and consider the set

$$\widetilde{\Sigma} = \{ (r + tb_1/b_3, s + tb_2/b_3) : 0 \le r \le R, \ 0 \le s \le S, \ 0 \le t \le T \}.$$

Then

$$\operatorname{Card} \widetilde{\Sigma} = (R+1)(S+1)(T+1)$$

unless

$$b_1 \leq R$$
 and  $b_2 \leq S$  and  $b_3 \leq T$ .

*Proof.* With the same notation as above, suppose that the map

$$\psi: \{(r, s, t): 0 \le r \le R, 0 \le s \le S, 0 \le t \le T\} \to \widetilde{\Sigma}, \quad (r, s, t) \mapsto (r + \beta_1 t, s + \beta_2 t)$$

is not injective. Then there exist two different triples of rational integers (r, s, t) and (r', s', t'), with  $0 \le r, r' \le R$ ,  $0 \le s, s' \le S$  and  $0 \le t, t' \le T$  such that  $\psi(r, s, t) = \psi(r', s', t')$ . That is,

$$(r-r')+(t-t')\beta_1=0$$
 and  $(s-s')+(t-t')\beta_3=0$ .

As in the proof that (a) implies (b) for Lemma 3.15, these two relations imply that

$$r - r' = mb_1$$
,  $s - s' = mb_2$ ,  $s - s' = -mb_3$ .

Thus  $-R \le mb_1 \le R$ ,  $-S \le mb_2 \le S$  and  $-T \le mb_3 \le T$ . Since m is non-zero and the  $b_i$ 's are positive, the conclusion follows.

The first subcondition of condition (3.17) in Proposition 3.11 is the most difficult to handle. For it, we will need the following lemmas, in particular, Lemma 3.21. These lemmas also bring some extra information to Proposition 3.1.1 of [4] (also see [31, Ex 6.4, pp. 184–185]).

<span id="page-20-1"></span>**Lemma 3.18.** Let A, B, C, D, X > 0, Y > 0 and Z > 0 be rational integers with gcd(A, B, C) = 1 and  $ABC \neq 0$ . Put

$$\Sigma = \{(x, y, z) \in \mathbb{Z}^3 : 0 \le x \le X, 0 \le y \le Y, 0 \le z \le Z\}$$

and

$$M = \operatorname{Card} \left\{ (x, y, z) \in \Sigma : Ax + By + Cz = D \right\}.$$

(a) We have

$$M \le \left(1 + \left|\frac{X}{\alpha}\right|\right) \left(1 + \left|\frac{Y}{|C|/\alpha}\right|\right) \quad and \quad M \le \left(1 + \left|\frac{X}{\alpha}\right|\right) \left(1 + \left|\frac{Z}{|B|/\alpha}\right|\right),$$

where

$$\alpha = \gcd(B, C).$$

(b) If we suppose that

$$M \ge \max\{X + Y + 1, Y + Z + 1, Z + X + 1\}$$

then

$$|A| \le \frac{(Y+1)(Z+1)}{M - \max\{Y, Z\}}, \quad |B| \le \frac{(X+1)(Z+1)}{M - \max\{X, Z\}} \quad and \quad |C| \le \frac{(X+1)(Y+1)}{M - \max\{X, Y\}}.$$

<span id="page-21-1"></span>Remark 3.19. When we apply part (b) of this lemma, we will assume that M is (possibly) even larger. Let  $\mathcal{V} = ((X+1)(Y+1)(Z+1))^{1/2}$  and suppose that  $\chi$  is a positive real number. We will assume that

$$M \ge \max \{X + Y + 1, Y + Z + 1, Z + X + 1, \chi \mathcal{V}\}.$$

*Proof.* (a) Define

$$\Pi = \left\{ (x, y, z) \in \mathbb{C}^3 : Ax + By + Cz = D \right\}.$$

If the image by the map  $(x, y, z) \mapsto Ax + By + Cz$  of a point  $(x, y, z) \in \mathbb{Z}^3$  belongs to the plane  $\Pi$ , then

$$Ax \equiv D \pmod{\alpha},$$

where A and  $\alpha$  are coprime since gcd(A, B, C) = 1. This shows that the number of such x which satisfy  $0 \le x \le X$  is at most  $1 + |X/\alpha|$ .

Now let x be fixed, with  $0 \le x \le X$ , and such that the images of two distinct elements (x, y, z) and (x, y', z') of  $\Sigma$  also belong to  $\Pi$ . Then

$$B(y'-y) = C(z-z'),$$

where we suppose (as we may) that y is minimal (then y' > y). Hence there exists a positive integer k such that

<span id="page-21-0"></span>
$$y' - y = k(|C|/\alpha)$$
 and  $z - z' = \pm k(|B|/\alpha)$ .

It follows that, for x fixed, the number of  $(x,y,z) \in \Sigma$  whose image belongs to  $\Pi$  is at most  $1 + |Y/(|C|/\alpha)|$ . Hence

$$(3.22) M \le \left(1 + \left|\frac{X}{\alpha}\right|\right) \left(1 + \left|\frac{Y}{|C|/\alpha}\right|\right),$$

which proves the first upper bound for M in part (a) of the lemma.

The proof of the second upper bound for M is the same, except for fixed values of x, we bound the number of possible z-coordinates rather than the number of possible y-coordinates.

(b) We start with the upper bound for |C|.

For  $\xi \geq 1$ , put

$$f(\xi) = \left(1 + \frac{X}{\xi}\right) \left(1 + \frac{\xi Y}{|C|}\right).$$

From equation (3.22), it follows that

$$M < f(\alpha)$$
.

Clearly,  $1 \le \alpha \le C$ . Since  $f''(\xi) = 2X/\xi^3 > 0$ , it follows that  $f(\xi)$  is convex and so

$$M \le f(\alpha) \le \max \left\{ f(1), f(C) \right\}.$$

If

$$M \le f(1) = 1 + \frac{XY}{|C|} + X + \frac{Y}{|C|}, \text{ then } |C| \le \frac{Y(X+1)}{M - (X+1)}.$$

If

$$M \le f(C) = 1 + \frac{XY}{|C|} + \frac{X}{|C|} + Y$$
, then  $|C| \le \frac{X(Y+1)}{M - (Y+1)}$ .

Suppose finally that

$$M \ge \max\{X + Y + 1, Y + Z + 1, Z + X + 1\}.$$

Since  $M - X \ge Y + 1$ , we can write

$$\frac{Y(X+1)}{M-(X+1)} = \frac{XY+Y}{(M-X)(1-1/(M-X))} = \frac{XY+Y}{M-X} \left( 1 + \frac{1}{M-X} + \frac{1}{(M-X)^2} + \cdots \right)$$

$$\leq \frac{XY+Y}{M-X} \left( 1 + \frac{1}{Y+1} + \frac{1}{(Y+1)^2} + \cdots \right)$$

$$= \frac{XY+Y}{M-X} \frac{Y+1}{Y} = \frac{(X+1)(Y+1)}{M-X}.$$

Similarly,

$$\frac{X(Y+1)}{M - (Y+1)} \le \frac{(X+1)(Y+1)}{M - Y}.$$

Thus, we always have

$$|C| \le \frac{(X+1)(Y+1)}{M - \max\{X, Y\}}.$$

The upper bounds for |A| and |B| are proved in the same way.

<span id="page-22-0"></span>**Lemma 3.20.** Let B, C, D, X > 0, Y > 0 and Z > 0 be rational integers with gcd(B, C) = 1 and  $BC \neq 0$ .

Put

$$\Sigma = \{(x, y, z) \in \mathbb{Z}^3 : 0 \le x \le X, 0 \le y \le Y, 0 \le z \le Z\}$$

and

$$M = \operatorname{Card} \{(x, y, z) \in \Sigma : By + Cz = D\}.$$

(a) We have

$$M \le (X+1)\left(1+\left\lfloor\frac{Y}{|C|}\right\rfloor\right) \quad and \quad M \le (X+1)\left(1+\left\lfloor\frac{Z}{|B|}\right\rfloor\right).$$

(b) Moreover, if we suppose that

$$M \ge \max\{X + Y + 1, X + Z + 1\},\$$

then

$$|B| \leq \frac{(X+1)(Z+1)}{M-X} \quad and \quad |C| \leq \frac{(X+1)(Y+1)}{M-X}.$$

Remark. As with Lemma 3.18(b) and noted in Remark 3.19, when we apply part (b) of this lemma, we will assume that M is (possibly) even larger. Let  $\mathcal{V} = ((X+1)(Y+1)(Z+1))^{1/2}$  and suppose that  $\chi$  is a positive real number. We will assume that

$$M > \max\{X + Y + 1, Y + Z + 1, Z + X + 1, \chi \mathcal{V}\}.$$

*Proof.* The proof is similar to that of Lemma 3.18, but simpler.

(a) Define the plane

$$\Pi = \{(x, y, z) \in \mathbb{C}^3 : By + Cz = D\}$$

and consider the map  $(x, y, z) \mapsto By + Cz$  defined on  $\mathbb{C}^3$ .

Let x be fixed with  $0 \le x \le X$  and such that the images of two distinct points (x, y, z) and (x, y', z') in  $\Sigma$  belong to  $\Pi$ . Then

$$B(y'-y) = C(z-z'),$$

where we suppose (as we may) that y is minimal (then y' > y). Hence there exists a positive integer k such that

<span id="page-23-1"></span>
$$y' - y = k|C|$$
 and  $z - z' = \pm k|B|$ .

Since y' - y = C(z - z')/B and gcd(B, C) = 1, it must be the case that B|(z - z'). This is why k is an integer.

It follows that, for x fixed, the number of  $(x, y, z) \in \Sigma$  whose image belongs to  $\Pi$  is at most  $1 + \lfloor Y/|C| \rfloor$ . Hence

$$(3.23) M \le (1+X)\left(1+\left|\frac{Y}{|C|}\right|\right),$$

which proves the first upper bound for M in the lemma.

The proof of the second upper bound for M is the same, except for fixed values of x, we bound the number of possible z-coordinates rather than the number of possible y-coordinates.

(b) We turn now to the upper bounds for |B| and |C|, starting with the upper bound for |C|. From equation (3.23), it follows that

$$M \le (1+X)\left(1 + \frac{Y}{|C|}\right).$$

Thus

$$|C| \le \frac{Y(1+X)}{M-1-X}.$$

Suppose now

$$M \geq \max\{X+Y+1, X+Z+1\}.$$

As we saw in the proof of Lemma 3.18,  $M \ge X + Y + 1$  implies that

$$|C| \le \frac{Y(1+X)}{M-1-X} \le \frac{(X+1)(Y+1)}{M-X},$$

as required.

The remaining upper bound for |B| at the end of the lemma is proved in the same way.

<span id="page-23-0"></span>**Lemma 3.21.** Let  $R_1$ ,  $S_1$  and  $T_1$  be positive integers and consider the set

$$\widetilde{\Sigma}_1 = \{(x_1, x_2) = (r + t\beta_1, s + t\beta_2) : 0 \le r \le R_1, 0 \le s \le S_1, 0 \le t \le T_1\},\$$

where  $\beta_1 = b_1/b_3$  and  $\beta_2 = b_2/b_3$  with  $b_1$ ,  $b_2$  and  $b_3$  coprime non-zero rational integers, and assume that

Card 
$$\widetilde{\Sigma}_1 = (R_1 + 1)(S_1 + 1)(T_1 + 1)$$
.

Put

$$V = ((R_1 + 1) (S_1 + 1) (T_1 + 1))^{1/2}.$$

For any  $(\lambda, \mu) \in \mathbb{C}^2 \setminus \{(0,0)\}$  and any complex number c, let  $M_c$  be the number of elements  $(x_1, x_2) \in \widetilde{\Sigma}_1$  such that  $\lambda x_1 + \mu x_2 = c$ .

(a) Let  $\chi$  be a positive real number. If

<span id="page-24-0"></span>
$$(3.24) M_c < \mathcal{M} := \max \{ R_1 + S_1 + 1, S_1 + T_1 + 1, R_1 + T_1 + 1, \chi \mathcal{V} \}$$

does not hold, then there exist rational integers  $u_1$ ,  $u_2$  and  $u_3$ , not all zero, such that

$$u_1b_1 + u_2b_2 + u_3b_3 = 0,$$

with  $gcd(u_1, u_2, u_3) = 1$  and

$$|u_1| \le \frac{(S_1+1)(T_1+1)}{\mathcal{M} - \max\{S_1, T_1\}}, \qquad |u_2| \le \frac{(R_1+1)(T_1+1)}{\mathcal{M} - \max\{R_1, T_1\}} \quad and \quad |u_3| \le \frac{(R_1+1)(S_1+1)}{\mathcal{M} - \max\{R_1, S_1\}}.$$

(b) If the upper bound (3.24) for  $M_c$  holds then, for all  $(\lambda, \mu) \in \mathbb{C}^2 \setminus \{(0,0)\}$ , we have

$$\operatorname{Card}\left\{\lambda x_1 + \mu x_2 : (x_1, x_2) \in \widetilde{\Sigma}_1\right\} \ge \frac{(R_1 + 1)(S_1 + 1)(T_1 + 1)}{\max\left\{R_1 + S_1 + 1, S_1 + T_1 + 1, R_1 + T_1 + 1, \chi \mathcal{V}\right\}}.$$

Remark. The introduction of  $\chi V$  here turns out to be very helpful to us. In many cases,  $\chi V$  is much larger than the other terms in the definition of  $\mathcal{M}$  here. So its use here gives us much smaller upper bounds on the sizes of the  $u_i$ 's. This gives us better results from the kit.

*Proof.* (a) Suppose that (3.24) does not hold for some triple  $(\lambda, \mu, c)$ . Let c be a complex number such that  $M_c$  is maximal and consider the associated values of  $\lambda$  and  $\mu$ . We distinguish the following possibilities for  $\mu$  and  $\lambda$ .

•  $\mu = 0$ : suppose that  $(x_1, x_2) \in \widetilde{\Sigma}_1$  satisfies  $\lambda x_1 + \mu x_2 = \lambda (r + t\beta_1) = c$ . So  $b_3 r + b_1 t = cb_3/\lambda$  for some integers  $0 \le r \le R_1$  and  $0 \le t \le T_1$  (since  $\mu = 0$  here and also  $(\mu, \lambda) \ne (0, 0)$ , we have  $\lambda \ne 0$ ).

We will now apply Lemma 3.20. Let (X,Y,Z) there be  $(S_1,R_1,T_1)$  and (B,C,D) there be  $(b_3/d_1,b_1/d_1,cb_3/(\lambda d_1))$ , where  $d_1=\gcd(b_1,b_3)$ . Taking r and t here as y and z, respectively, in the definition of M in Lemma 3.20, the equation By+Cz=D in the definition of M becomes our  $(b_3/d_1)r+(b_1/d_1)t=cb_3/(d_1\lambda)$ .

Using the map  $\sigma: \Sigma \to \widetilde{\Sigma}_1$  defined by  $\sigma: (s, r, t) \mapsto (r + t\beta_1, s + t\beta_2)$ , we show that the cardinalities of  $\Sigma$  and  $\widetilde{\Sigma}_1$  are equal. The map is clearly surjective. Suppose that

$$\sigma(s_1, r_1, t_1) = (r_1 + t_1\beta_1, s_1 + t_1\beta_2) = (r_2 + t_2\beta_1, s_2 + t_2\beta_2) = \sigma(s_2, r_2, t_2).$$

Then  $(r_1-r_2)+(t_1-t_2)\beta_2=(s_1-s_2)+(t_1-t_2)\beta_2=0$ , so  $r_1-r_2=s_1-s_2$ . In this case, we can write  $r_1=r_2+k$  and  $s_1=s_2+k$ . Thus  $(r_2+k+t_1\beta_1,s_2+k+t_1\beta_2)=(r_2+t_2\beta_1,s_2+t_2\beta_2)$ , which can only happen if k=0. This proves that  $\sigma$  is injective too. Hence the cardinalities of  $\Sigma$  and  $\widetilde{\Sigma}_1$  are equal

Therefore, since (3.24) does not hold, the inequality for M in Lemma 3.20(b) holds and we have

$$|b_3/d_1| = |B| \le \frac{(S_1+1)(T_1+1)}{M_c - S_1} \le \frac{(S_1+1)(T_1+1)}{\mathcal{M} - S_1}$$

and

$$|b_1/d_1| = |C| \le \frac{(S_1+1)(R_1+1)}{M_c - S_1} \le \frac{(S_1+1)(R_1+1)}{\mathcal{M} - S_1}.$$

We now use this information to obtain the linear relation we want between the  $b_i$ 's. We have the trivial relationship  $(b_1/d_1) b_3 - b_1 (b_3/d_1) = 0$ , so we can let  $u_1 = -b_3/d_1$ ,  $u_2 = 0$  and  $u_3 = b_1/d_1$ . The upper bounds above on  $|b_3/d_1|$  and  $|b_1/d_1|$  establish our lemma in this case.

Now we assume  $\mu \neq 0$  and, to simplify the notation, we take  $\mu = 1$ .

•  $\lambda = 0$ : by the same argument as for  $\mu = 0$ , we have  $b_3(\lambda x_1 + \mu x_2) = b_3 \mu x_2 = b_3(s + t\beta_2) = b_3 s + tb_2 = b_3 c$  for some  $(x_1, x_2) \in \widetilde{\Sigma}_1$ . Here we apply Lemma 3.20 with  $(R_1, S_1, T_1)$  for (X, Y, Z) and

 $(b_3/d_1, b_2/d_1, b_3c/d_1)$  for (B, C, D), where  $d_1 = \gcd(b_2, b_3)$ . As in the case of  $\mu = 0$ , Lemma 3.20(b) gives us

$$|b_3/d_1| = |B| \le \frac{(R_1+1)(T_1+1)}{\mathcal{M}-R_1}$$
 and  $|b_2/d_1| = |C| \le \frac{(R_1+1)(S_1+1)}{\mathcal{M}-S_1}$ .

As in the case of  $\mu = 0$ , we have the relationship  $u_1b_1 + u_2b_2 + u_3b_3 = 0$  with  $u_1 = 0$ ,  $u_2 = b_3/d_1$  and  $u_3 = -b_2/d_1$ .

It remains to consider  $\mu\lambda \neq 0$ . We do so with two cases.

•  $\lambda b_1 + b_2 = 0$ : we proceed in the same way as in the case of  $\lambda = 0$ . We have  $\lambda x_1 + \mu x_2 = -b_2/b_1(r+t\beta_1) + s + t\beta_2 = c$  (recalling that we take  $\mu = 1$ ). Expanding this and simplifying it, we obtain  $-b_2r + b_1s = cb_1$ , so we use Lemma 3.20 with  $(0, -b_2/d_2, b_1/d_2, cb_1/d_2)$  for (A, B, C, D), (t, r, s) for (x, y, z) and  $(T_1, R_1, S_1)$  for (X, Y, Z), where  $d_2 = \gcd(b_1, b_2)$ . Here

$$|b_2/d_2| = |B| \le \frac{(S_1+1)(T_1+1)}{\mathcal{M}-T_1}$$
 and  $|b_1/d_2| = |C| \le \frac{(T_1+1)(R_1+1)}{\mathcal{M}-T_1}$ .

Notice the denominators here differ from those for the case of  $\lambda = 0$ . This explains why we need the max in our upper bounds in the lemma.

The desired relationship,  $u_1b_1 + u_2b_2 + u_3b_3 = 0$ , holds if we take  $u_1 = b_2/d_2$ ,  $u_2 = -b_1/d_2$  and  $u_3 = 0$ .

•  $\lambda \mu (\lambda b_1 + b_2) \neq 0$ : we will show that the desired relationship between the  $b_i$ 's holds here too. To proceed, we put

$$E_1 = \{(r, s, t) \in \mathbb{Z}^3 : 0 \le r \le R_1, 0 \le s \le S_1, 0 \le t \le T_1\}.$$

Since  $M_c > T_1 + 1$  (by our assumption that (3.24) does not hold), there exist two distinct triples  $(r_1, s_1, t_0)$  and  $(r'_1, s'_1, t_0) \in E_1$  such that

$$\lambda(r_1 + \beta_1 t_0) + (s_1 + \beta_2 t_0) = \lambda(r_1' + \beta_1 t_0) + (s_1' + \beta_2 t_0),$$

recalling our assumption (stated just before considering the case  $\lambda=0$ ) that  $\mu=1$ . This gives us a trivial linear relation between the  $b_i$ 's, but it does tell us that  $\lambda\left(r_1'-r_1\right)=s_1-s_1'$ . Since  $\lambda\neq0$  and at least one of  $r_1\neq r_1'$  or  $s_1\neq s_1'$  holds, it follows that both  $r_1\neq r_1'$  and  $s_1\neq s_1'$  hold. Put  $r_1''=(r_1'-r_1)/\gcd\left(r_1-r_1',s_1-s_1'\right)$  and  $s_1''=(s_1-s_1')/\gcd\left(r_1-r_1',s_1-s_1'\right)$ , then  $\lambda=s_1''/r_1''$ .

We now use this information about  $\lambda$  to obtain a non-trivial linear relation between the  $b_i$ 's whose coefficients we can bound.

We have  $\lambda x_1 + \mu x_2 = s_1''/r_1''(r+t\beta_1) + s + t\beta_2 = c$  (recalling that we take  $\mu = 1$ ). Expanding this and simplifying it, we obtain

$$s_1''b_3r + (s_1''b_1 + r_1''b_2)t + r_1''b_3s = r_1''b_3c$$

so we use Lemma 3.18(b) with  $(s_1''b_3/\delta_1, (s_1''b_1 + r_1''b_2)/\delta_1, r_1''b_3/\delta_1, r_1''b_3c/\delta_1)$  for (A, B, C, D), (r, t, s) for (x, y, z) and  $(R_1, T_1, S_1)$  for (X, Y, Z), where

$$\delta_1 = \gcd(s_1''b_3, s_1''b_1 + r_1''b_2, r_1''b_3) = \gcd(b_3, s_1''b_1 + r_1''b_2)$$

since  $r_1''$  and  $s_1''$  are coprime. Here

$$|s_1''b_3/\delta_1| = |A| \le \frac{(Y+1)(Z+1)}{\mathcal{M} - \max\{Y, Z\}} \le \frac{(S_1+1)(T_1+1)}{\mathcal{M} - \max\{S_1, T_1\}},$$

$$|(s_1''b_1 + r_1''b_2)/\delta_1| = |B| \le \frac{(X+1)(Z+1)}{\mathcal{M} - \max\{X, Z\}} \le \frac{(R_1+1)(S_1+1)}{\mathcal{M} - \max\{R_1, S_1\}}$$

and

$$|r_1''b_3/\delta_1| = |C| \le \frac{(X+1)(Y+1)}{\mathcal{M} - \max\{X,Y\}} \le \frac{(R_1+1)(T_1+1)}{\mathcal{M} - \max\{R_1,T_1\}}.$$

Since  $\delta_1$  divides  $s_1''b_1 + r_1''b_2$ , we have  $s_1''b_1 + r_1''b_2 = k_1\delta_1$ . Multiplying this by  $b_3/\delta_1$ , we get a linear relation

$$u_1b_1 + u_2b_2 + u_3b_3 = 0$$
 with  $u_1 = s_1''b_3/\delta_1$ ,  $u_2 = r_1''b_3/\delta_1$  and  $u_3 = -(s_1''b_1 + r_1''b_2)/\delta_1$ . Thus 
$$|u_1| = |s_1''b_3/\delta_1| \le \frac{(S_1 + 1)(T_1 + 1)}{\mathcal{M} - \max\{S_1, T_1\}},$$
 
$$|u_2| = |r_1''b_3/\delta_1| \le \frac{(R_1 + 1)(T_1 + 1)}{\mathcal{M} - \max\{R_1, T_1\}} \quad \text{and}$$
 
$$|u_3| = |(s_1''b_1 + r_1''b_2)/\delta_1| \le \frac{(R_1 + 1)(S_1 + 1)}{\mathcal{M} - \max\{R_1, S_1\}}.$$

(b) For  $(\lambda, \mu) \in \mathbb{C}^2 \setminus \{(0, 0)\}$ , we consider the cardinality

$$N = \operatorname{Card} \left\{ \lambda x_1 + \mu x_2 : (x_1, x_2) \in \widetilde{\Sigma}_1 \right\}.$$

Putting  $M = \max_{c \in \mathbb{C}} M_c$ , we clearly have  $N \geq \operatorname{Card}\left(\widetilde{\Sigma}_1\right)/M$ , so part (b) of the lemma follows from the assumption in the lemma that

Card 
$$\widetilde{\Sigma}_1 = (R_1 + 1)(S_1 + 1)(T_1 + 1)$$

<span id="page-26-0"></span>and the assumption in part (b) that  $M \leq \mathcal{M}$ .

### 4. Proof of Main Result

We start by showing that we can apply our zero lemma, Proposition 3.11, to  $\Delta$ , so that we have  $\Delta \neq 0$ . This will allow us to use Proposition 3.9 to obtain a lower bound for  $|\Delta|$ .

If the N=K(K+1)L/2 rows of the matrix used to define the interpolation determinant,  $\Delta$ , in (2.6) are linearly dependent, then there exists a polynomial,  $P\left(X_1,X_2,Y\right)$ , not exactly zero, with  $P\left(r+t\beta_1,s+t\beta_2,\alpha_1^r\alpha_2^s\alpha_3^t\right)=0$  for all triples (r,s,t) with  $0\leq r< R,\ 0\leq s< S$  and  $0\leq t< T$ . Since this polynomial arises from a linear combination of the rows, the maximum exponent of  $r+t\beta_1$  plus the maximum exponent of  $s+t\beta_2$  is at most K-1 and the maximum exponent of  $\alpha_1^r\alpha_2^s\alpha_3^t$  is at most L-1,  $\deg_X(P)\leq K-1$  and  $\deg_Y(P)\leq L-1$ .

Using the definition of the  $\Sigma_j$ 's in (3.21), along with the lower bounds for R, S and T in (2.7), we use that the set of all such triples (r, s, t) contains  $\Sigma_1 + \Sigma_2 + \Sigma_3$ . Therefore, if conditions (3.17), (3.18) and (3.19) in Proposition 3.11 hold, then we find that  $P(X_1, X_2, Y)$  is the zero polynomial. This contradiction shows that the N = K(K+1)L/2 rows of the matrix used to define the interpolation determinant,  $\Delta$ , in (2.6) are not linearly dependent and hence the interpolation determinant,  $\Delta$ , is not zero.

Thus, if we can show that conditions (2.9)–(2.13) in the theorem imply conditions (3.17), (3.18) and (3.19) in Proposition 3.11 (unless conditions (2.14) or (2.15) hold), then by Proposition 3.10, the lower bound for  $\Lambda'$  in the theorem will hold (again, unless conditions (2.14) or (2.15) hold).

Condition (3.17) of Proposition 3.11 has two subconditions. The first subcondition is

(4.1) 
$$\operatorname{Card} \{ \lambda x_1 + \mu x_2 : (x_1, x_2, y) \in \Sigma_1 \} > K, \quad \forall (\lambda, \mu) \neq (0, 0).$$

Recalling the definition of  $\Sigma_1$  in (3.21) and of  $\widetilde{\Sigma_1}$  in Lemma 3.17, we have

$$\operatorname{Card} \left\{ \lambda x_1 + \mu x_2 \ : \ (x_1, x_2, y) \in \Sigma_1 \right\} = \operatorname{Card} \left\{ \lambda x_1 + \mu x_2 \ : \ (x_1, x_2) \in \widetilde{\Sigma}_1 \right\}.$$

By Lemma 3.17, we find that  $\operatorname{Card} \widetilde{\Sigma}_1 = (R_1 + 1)(S_1 + 1)(T_1 + 1)$  holds unless condition (2.14) holds. So we may now assume that  $\operatorname{Card} \widetilde{\Sigma}_1 = (R_1 + 1)(S_1 + 1)(T_1 + 1)$  holds. Thus, by Lemma 3.21(b), condition (2.9) of the theorem implies that

<span id="page-27-2"></span>Card 
$$\left\{ \lambda x_1 + \mu x_2 : (x_1, x_2) \in \widetilde{\Sigma}_1 \right\} > K, \quad \forall (\lambda, \mu) \neq (0, 0).$$

holds, unless the condition in Lemma 3.21(a) holds. This condition in Lemma 3.21(a) gives rise to condition (2.15).

The second subcondition of condition (3.17) of Proposition 3.11 is

(4.2) 
$$\operatorname{Card} \{ y : (x_1, x_2, y) \in \Sigma_1 \} > L.$$

Condition (2.10) in this theorem implies that this subcondition holds.

So we have shown that condition (3.17) of Proposition 3.11 follows from conditions (2.9) and (2.10) in this theorem, provided that conditions (2.14) and (2.15) do not hold.

We now consider condition (3.18) of Proposition 3.11.

It is also divided into two subconditions. We replace the first one by the stronger condition

(4.3) 
$$\operatorname{Card} \{ y : (x_1, x_2, y) \in \Sigma_2 \} > 2KL.$$

<span id="page-27-3"></span>Condition (2.11) in this theorem implies that this subcondition holds.

The second subcondition of condition (3.18) of Proposition 3.11 is

(4.4) 
$$\operatorname{Card}\{(x_1, x_2) : (x_1, x_2, y) \in \Sigma_2\} > K^2.$$

By Lemma 3.17,  $\operatorname{Card}\{(x_1, x_2) : (x_1, x_2, y) \in \Sigma_2\} = (R_2 + 1)(S_2 + 1)(T_2 + 1)$  holds unless condition (2.14) holds. So condition (2.12) in this theorem implies that this subcondition holds unless condition (2.14) holds.

Condition (3.19) of Proposition 3.11 is that  $\operatorname{Card}\Sigma_3 > 3K^2L$ . From the definition of w, if  $\Lambda \in i\pi\mathbb{Q}$ , then  $\Lambda = i\pi 2p/q$  where  $p \neq 0$  and  $0 < |q| \leq w$ . So, from the assumption in this theorem that  $0 < |\Lambda| < 2\pi/w$ , it follows that  $\Lambda \notin i\pi\mathbb{Q}$ . Thus the map in Lemma 3.15(a) is injective, so hypothesis (2.13) of the theorem implies condition (3.19) of Proposition 3.11 holds. This finishes the proof.

## 5. How to use Theorem 2.1

<span id="page-27-0"></span>We will first consider the multiplicative group generated by the three algebraic numbers  $\alpha_1$ ,  $\alpha_2$  and  $\alpha_3$ , which we will denote by  $\mathcal{G}$ .

5.1. About the multiplicative group  $\mathcal{G}$ . In practical examples, generally the following condition holds:

<span id="page-27-1"></span>(5.1) 
$$\begin{cases} \text{either } \alpha_1, \, \alpha_2 \text{ and } \alpha_3 \text{ are multiplicatively independent, or} \\ \text{two of them are multiplicatively independent and the third is a root of unity } \neq 1. \end{cases}$$

We now use hypothesis (5.1), which is clearly stronger than the standard hypothesis that the multiplicative group  $\mathcal{G}$  is of rank at least two. We also notice that the order in  $\mathbb{C}^{\times}$  of a root of unity  $\neq 1$  is at least equal to 2, thus the condition (4.2) is satisfied if

<span id="page-27-4"></span>(5.2) 
$$\frac{2(R_1+1)(S_1+1)(T_1+1)}{W_1+1} > L,$$

where

$$W_1 = \begin{cases} R_1, & \text{if } \alpha_1 \text{ is a root of unity,} \\ S_1, & \text{if } \alpha_2 \text{ is a root of unity,} \\ T_1, & \text{if } \alpha_3 \text{ is a root of unity,} \\ 1, & \text{otherwise,} \end{cases}$$

and recalling the definition of the  $\Sigma_i$ 's in (3.21). But see also the first remark after (5.3) below.

In the same way, we see that to satisfy the condition (4.3) it is enough to suppose that (when condition (5.1) holds)

(5.3) 
$$\frac{(R_2+1)(S_2+1)(T_2+1)}{W_2+1} > KL,$$

where  $W_2$  is defined by

<span id="page-28-0"></span>
$$W_2 = \begin{cases} R_2, & \text{if } \alpha_1 \text{ is a root of unity,} \\ S_2, & \text{if } \alpha_2 \text{ is a root of unity,} \\ T_2, & \text{if } \alpha_3 \text{ is a root of unity,} \\ 1, & \text{otherwise.} \end{cases}$$

Remark. When (for example)  $\alpha_3$  is a root of unity of order  $\nu$ , condition (5.2) above can be replaced by

$$\nu (R_1 + 1) (S_1 + 1) > L$$

(provided  $T_1 \ge \nu - 1$ ) and condition (5.3) can be replaced by

$$\nu(R_2+1)(S_2+1) > KL$$

(provided  $T_2 \geq \nu - 1$ ).

*Remark.* Under a weaker condition, one can obtain similar (but slightly weaker) conclusions (see, for instance, [31, Ex. 7.5, p. 229]).

<span id="page-28-3"></span>5.2. The choice of parameters. Here we assume that condition (5.1) holds, then by Lemma 3.16 above we know that  $\Lambda \notin i\pi\mathbb{Q}$ .

To apply Theorem 2.1, we consider an integer  $L \geq 5$  and real parameters m > 0,  $\rho \geq 2$  and  $\chi > 0$ . Note that having chosen  $\rho$ , we can set the values of the  $a_i$ 's too.

Now we put

$$(5.4) K = \lfloor mLa_1a_2a_3 \rfloor.$$

The reason for this choice of K is as follows. The main term on the left-hand side of equation (2.8) is  $KL \log(\rho)/2$ , so it must be larger than  $\mathcal{D}(K-1)\log(b)$ . This suggests that we let  $L = O(\mathcal{D}\log(b)/\log(\rho))$ . Thus our lower bound for  $\log |\Lambda|$ , which is  $-\log(\rho)KL$ , is  $O\left(a_1a_2a_3\mathcal{D}^2\log^2(b)/\log(\rho)\right)$ . This is our desired form and consistent with the bounds for linear forms in two logs that we obtain from this same technique (see, for example, [20, 19]).

We will also assume that

<span id="page-28-1"></span>
$$m > 1$$
 and  $\Omega := a_1 a_2 a_3 > 2$ .

We define

<span id="page-28-2"></span>(5.5) 
$$R_{1} = \lfloor c_{1}a_{2}a_{3} \rfloor, \qquad S_{1} = \lfloor c_{1}a_{1}a_{3} \rfloor, \qquad T_{1} = \lfloor c_{1}a_{1}a_{2} \rfloor, 
R_{2} = \lfloor c_{2}a_{2}a_{3} \rfloor, \qquad S_{2} = \lfloor c_{2}a_{1}a_{3} \rfloor, \qquad T_{2} = \lfloor c_{2}a_{1}a_{2} \rfloor, 
R_{3} = \lfloor c_{3}a_{2}a_{3} \rfloor, \qquad S_{3} = \lfloor c_{3}a_{1}a_{3} \rfloor, \qquad T_{3} = \lfloor c_{3}a_{1}a_{2} \rfloor,$$

where the parameters  $c_1$ ,  $c_2$  and  $c_3$  will be chosen so that conditions (2.9) through (2.13) of Theorem 2.1 are satisfied. The motivation for this choice of these quantities is so that all three

terms in  $a_1R + a_2S + a_3T$  on the right-hand side of equation (2.8) are roughly the same size,  $O(a_1a_2a_3)$ , and so that the  $gL(a_1R + a_2S + a_3T)$  term on the right-hand side of (2.8) is roughly the same size as the other main term on the right-hand side of (2.8),  $\mathcal{D}(K-1)\log b$ .

We first consider condition (2.9) of Theorem 2.1. Recalling that  $\mathcal{V} = ((R_1 + 1)(S_1 + 1)(T_1 + 1))^{1/2}$ , we see that  $(R_1 + 1)(S_1 + 1)(T_1 + 1) > K\chi\mathcal{V}$  holds, if  $(c_1^3(a_1a_2a_3)^2)^{1/2} \geq \chi ma_1a_2a_3L$ . I.e.,  $c_1 \geq (\chi mL)^{2/3}$ .

Next we establish conditions for

$$(R_1+1)(S_1+1)(T_1+1) > K \cdot \max\{R_1+S_1+1, S_1+T_1+1, R_1+T_1+1\}$$

to hold. We consider the special case  $a_1 \le a_2 \le a_3$  (the other cases are the same), then  $T_1 \le S_1 \le R_1$  and we want to show that

$$(R_1+1)(S_1+1)(T_1+1) > K(R_1+S_1+1).$$

Using the expressions for these quantities, this inequality will hold if

$$(R_1+1) c_1^2 a_1^2 a_2 a_3 > mLa_1 a_2 a_3 (R_1+1+c_1 a_1 a_3)$$

holds. If ax > bx + c with a, b, c > 0 holds for  $x = x_0$ , then it holds for all  $x \ge x_0$ . So it suffices to show that  $c_1^3 a_1^2 a_2^2 a_3^2 \ge mLa_1 a_2 a_3 (c_1 a_2 a_3 + c_1 a_1 a_3)$  holds. This will hold if  $c_1^2 a_1^2 a_2^2 a_3^2 \ge 2mL\Omega^2 \left(a_1^{-1} + a_2^{-1}\right)$  holds. That is, when  $c_1^2 \ge \left(a_1^{-1} + a_2^{-1}\right) mL$  holds. In the general case, the wanted condition holds if

$$c_1^2 \ge (a^{-1} + a'^{-1}) mL$$
, where  $a = \min\{a_1, a_2, a_3\}$  and  $a' = \min(\{a_1, a_2, a_3\} \setminus \{a\})$ .

Condition (2.10) of Theorem 2.1 holds when  $2c_1^2a_1a_2a_3 \cdot \min\{a_1, a_2, a_3\} = 2c_1^2\Omega a > L$ , provided that  $c_1 > 2^{1/3}$  (since  $\Omega \ge 2$ ). This inequality arises from the second part of (5.1), with the factor of 2 on the left-hand side coming from the fact that the order of the root of unity is at least 2. The condition that  $c_1 > 2^{1/3}$  ensures that condition (2.10) also holds when the first part of (5.1) holds.

Thus, since we suppose  $m \ge 1$  and also  $\Omega \ge 2$ , we can take

(5.6) 
$$c_1 = \max \left\{ 2^{1/3}, (\chi mL)^{2/3}, \left(\frac{2mL}{a}\right)^{1/2} \right\}.$$

Our treatment of condition (2.11) of Theorem 2.1 is very similar to that for condition (2.10). We want  $2c_2^2\Omega > 2KL$ . Thus  $c_2 = \sqrt{m/a}L$ .

To satisfy condition (2.12) of Theorem 2.1, we need

<span id="page-29-2"></span><span id="page-29-1"></span><span id="page-29-0"></span>
$$(R_2+1)(S_2+1)(T_2+1) > K^2$$
.

Using our expressions above, this will hold if  $c_2^3 > m^2 L^2$ .

Combining these two expressions for  $c_2$ , we require

(5.7) 
$$c_2 = \max\left\{ (mL)^{2/3}, \sqrt{m/a} L \right\}.$$

Note we do not require  $c_2 \ge 2^{1/3}$  here explicitly, since  $m \ge 1$  and  $L \ge 5$  ensures that  $(mL)^{2/3} > 2^{1/3}$ 

Finally, because of the hypothesis in (5.1), we have  $\Lambda \notin i\pi \mathbb{Q}$  by Lemma 3.16. So, by Lemma 3.15, condition (2.13) of Theorem 2.1 holds for

$$(5.8) c_3 = \left(3m^2\right)^{1/3} L.$$

Remark. When  $\alpha_1$ ,  $\alpha_2$ ,  $\alpha_3$  are multiplicatively independent then it is enough to take  $c_1$  and  $c_3$  as above and

<span id="page-30-0"></span>
$$(5.9) c_2 = (mL)^{2/3}.$$

5.3. **The degenerate case.** In this subsection, we present some informal arguments for what happens in the degenerate case. We obtain

<span id="page-30-1"></span>
$$\log |\Lambda| \gg -a_1 a_2 a_3 \min \{a_1, a_2, a_3\} (\mathcal{D} \log B)^{8/3}.$$

Remark. It is this worse dependence on  $\log B$  than in the non-degenerate case that leads to the degenerate case having an impact on the results obtained in practice. Fortunately, it is the constants that are important and our estimates should lead to good results when compared to published previously ones (e.g., [22]). See the examples in the next section for evidence of this.

From condition (2.14) in Theorem 2.1, we have

$$b_1 \le \max\left\{R_1, R_2\right\}, \quad b_2 \le \max\left\{S_1, S_2\right\} \quad \text{and} \quad b_3 \le \max\left\{T_1, T_2\right\}.$$

We now focus our attention on condition (2.15). In the remainder of this subsection we put  $\chi = 1$ . We have

$$u_1b_1 + u_2b_2 + u_3b_3 = 0,$$

with

$$|u_1| \le \frac{(S_1+1)(T_1+1)}{\mathcal{M} - \max\{S_1, T_1\}}, \quad |u_2| \le \frac{(R_1+1)(T_1+1)}{\mathcal{M} - \max\{R_1, T_1\}} \quad \text{and} \quad |u_3| \le \frac{(R_1+1)(S_1+1)}{\mathcal{M} - \max\{R_1, S_1\}}$$

where

$$\mathcal{M} = \max \left\{ R_1 + S_1 + 1, S_1 + T_1 + 1, R_1 + T_1 + 1, \chi \mathcal{V} \right\}.$$

This essentially implies that

$$|u_1| \le \sqrt{c_1}a_1/\chi$$
,  $|u_2| \le \sqrt{c_1}a_2/\chi$  and  $|u_3| \le \sqrt{c_1}a_3/\chi$ ,

since  $R_1 \approx c_1 a_2 a_3$ ,  $S_1 \approx c_1 a_1 a_3$ ,  $T_1 \approx c_1 a_1 a_2$  and typically  $\mathcal{M} = \chi \mathcal{V} \approx \chi c_1^{3/2} a_1 a_2 a_3$ . Suppose we eliminate  $b_1$ . Then

 $u_1\Lambda = u_1b_1\log\alpha_1 + u_1b_2\log\alpha_2 + u_1b_3\log\alpha_3 = b_2\left(-u_2\log\alpha_1 + u_1\log\alpha_2\right) + b_3\left(u_1\log\alpha_3 - u_3\log\alpha_1\right).$ Applying [20] to this linear form in two logs we get

$$-\log |\Lambda| \ll (|u_1| a_2 + |u_2| a_1) (|u_1| a_3 + |u_3| a_1) \mathcal{D}^2 \log^2 B,$$

where (being somewhat pessimistic)  $B = \max\{|b_1|, |b_2|, |b_3|\}$ , and the implied constant is an absolute constant. Using the upper bounds for the  $|u_1|$ 's, we get

$$-\log |\Lambda| \ll (\sqrt{c_1}a_1a_2/\chi) (\sqrt{c_1}a_1a_3/\chi) \mathcal{D}^2 \log^2 B \ll a_1^2 a_2 a_3 L^{2/3} \mathcal{D}^2 \log^2 B/\chi^2$$

since we have  $c_1 \ll L^{2/3}$ . Recalling that  $L = O(\mathcal{D} \log B)$ , we get

$$-\log|\Lambda| \ll a_1^2 a_2 a_3 (\mathcal{D}\log B)^{8/3},$$

where the implied constant is again absolute.

In the two remaining cases, where we eliminate  $b_2$  or  $b_3$ , the argument is identical and we obtain similar results:

$$-\log |\Lambda| \ll a_1 a_2 a_3 a_i (\mathcal{D} \log B)^{8/3},$$

where we eliminate  $b_i$ . This suggests eliminating  $b_i$  where  $a_i = \min\{a_1, a_2, a_3\}$ . This choice works best in our examples below too.

Of course, one could use [22] (or any log B type lower bound) instead of [20]. This would lead to a lower bound for  $\log |\Lambda|$  with  $(\log B)^{5/3}$  instead of  $(\log B)^{8/3}$ . However, it would also lead to

<span id="page-31-0"></span>a much larger constant and it is that constant that is more important than the dependence on B for our use here.

#### 6. Examples

To demonstrate how to use our kit, we give two examples here, revisiting the linear forms in three logs that arose in [9] and [10].

These examples also provide comparison for readers. In both [9] and [10], the authors used earlier versions of our kit due to the first author (see Section 12 of [9] and Section 14 of [10]). In the first example [9], the authors showed that if  $y^p = F_n$ , then  $p < 197 \cdot 10^6$ . Here we obtain  $p < 18 \cdot 10^6$ , roughly 11 times smaller than the bound in [9]. For the second example, we improve the upper bound in [10] as well as correct mistakes in [10].

We start with the following sharpening of Lemma 2.2 of [25] that we will use throughout this section and in our code. In fact, it is explicit in their proof. Roughly speaking, it removes the factor of  $2^h$  from their result, yielding bounds very close to the actual largest solution.

<span id="page-31-2"></span>**Lemma 6.1.** Let  $a \ge 0$ ,  $h \ge 1$  and  $b > (1/h)^h$  be real numbers and let  $x \in \mathbb{R}$  be the largest solution of  $x = a + b (\log x)^h$ . Put  $c = hb^{1/h}$ . Then,

$$x < \left(c\log c + \frac{\log c}{\log(c) - 1} \left(a^{1/h} + c\log\log c\right)\right)^h.$$

*Proof.* This is the inequality on the second-last line of the proof of Lemma 2.2 of [25] with a weaker condition on b, so we reprove their lemma to justify this weaker condition.

Since  $h \ge 1$ , we know that  $(z_1 + z_2)^{1/h} \le z_1^{1/h} + z_2^{1/h}$  for any positive real numbers,  $z_1$  and  $z_2$ . Applying this to our expression for x, we obtain

$$x^{1/h} \le a^{1/h} + c \log \left( x^{1/h} \right),$$

where  $c = hb^{1/h}$ , provided a > 0, c > 0 and x > 1. Put  $x^{1/h} = (1+y)c\log(c)$ . We also have  $c\log\left(x^{1/h}\right) \le x^{1/h}$  under these conditions. Hence  $c\log(c) + c\log\log\left(x^{1/h}\right) \le x^{1/h}$ . So as long as  $x > e^h$  and  $\log(c) > 0$ , we have y > 0 above.

Thus

$$(1+y)c\log(c) = x^{1/h} \le a^{1/h} + c\log(1+y) + c\log(c) + c\log\log(c)$$
  
 
$$\le a^{1/h} + cy + c\log(c) + c\log\log(c).$$

Hence

<span id="page-31-1"></span>
$$yc\left(\log(c) - 1\right) < a^{1/h} + c\log\log(c).$$

The upper bound for x in our lemma now follows, as in the proof of Lemma 2.2 of [25] except that the condition  $c > e^2$  is not needed here.

## 6.1. **Example 1:** $y^p = F_n$ .

**Theorem 6.2.** If  $y^p = F_n$  has a solution for an odd prime p and y > 1, then

$$(6.1) p < 18 \cdot 10^6.$$

*Proof.* Following Section 13 of [9], we suppose that  $y^p = F_n$ . From Proposition 10.1 of [9], we have

$$\log y > 10^{20}.$$

Here we will suppose that  $p > 10 \cdot 10^6$ , rather than  $p > 2 \cdot 10^8$  in [9]. The reason for this weaker bound on p is to accommodate the improved upper bound we obtain here. We will also use the principal branch of the logarithm throughout the proof.

### Step (1): Linear form definition and upper bound

We now define the linear form in logs we will use and obtain an upper bound for it. In Section 13 of [9], on page 1013, the authors consider

$$\Lambda = n \log(\omega) - \log \sqrt{5} - p \log(y),$$

which they rewrite as

<span id="page-32-0"></span>
$$\Lambda = p \log (\omega^k / y) - q \log(\omega) - \log \sqrt{5}.$$

Notice that  $-\Lambda$  is in the form we consider in (2.1).

Here  $\omega = (1 + \sqrt{5})/2$  and n = kp - q with  $0 \le q < p$ . Note that if q = 0, then  $\Lambda$  is a linear form in two logs and we obtain a much better upper bound on p.

They also state (see the start of the proof of Proposition 11.1 on page 1000 or the start of Section 13 on page 1013) that

$$\log |\Lambda| < -2p \log(y) + 1.$$

# Step (2): Matveev

In the notation of Theorem 3.1, we have  $D=2,\ \alpha_1=\omega^k/y,\ \alpha_2=\omega,\ \alpha_3=\sqrt{5},\ b_1=p,\ b_2=-q>-p$  and  $b_3=1.$ 

Recall that  $A_j \ge \max \{D \ln (\alpha_j), |\log \alpha_j|\}$ . Thus, we can take  $A_2 = \log(\omega)$  and  $A_3 = \log(5)$ . For  $A_1$ , we need a little more work.

From the first expression above for  $\Lambda$  and (6.3), we have

$$\frac{\log \sqrt{5}}{p} - \frac{e}{py^{2p}} < \frac{n}{p}\log(\omega) - \log(y) < \frac{\log \sqrt{5}}{p} - \frac{e}{py^{2p}}.$$

Applying n = kp - q and using  $0 \le q \le p - 1$ , we have

$$0 < \frac{\log\sqrt{5}}{p} - \frac{e}{py^{2p}} \le \frac{q}{p}\log(\omega) + \frac{\log\sqrt{5}}{p} - \frac{e}{py^{2p}} < k\log(\omega) - \log(y) < \frac{q}{p}\log(\omega) + \frac{\log\sqrt{5}}{p} + \frac{e}{py^{2p}}$$
$$\le \log(\omega) - \frac{1}{p}\log(\omega) + \frac{\log\sqrt{5}}{p} + \frac{e}{py^{2p}} \le \log(\omega) + \frac{1}{3p}.$$

<span id="page-32-1"></span>Hence

(6.4) 
$$\left|\log\left(\omega^k/y\right)\right| = \log\left|\omega^k/y\right| < \log(\omega) + 10^{-6},$$

since  $p > 10 \cdot 10^6$ .

The conjugate of  $\omega^k/y$  is  $\omega^{-k}/y < 1$ , so h  $(\omega^k/y) = (2\log(y) + k\log(\omega) - \log(y))/2 = (k/2)\log(\omega) + (1/2)\log(y)$  (the  $2\log(y)$  is because we need a factor of  $y^2$  to clear the denominator in the minimal polynomial of  $\omega^k/y$ ). From (6.4), we have  $k\log(\omega) < \log(\omega) + \log(y) + 10^{-6}$ , so

<span id="page-32-2"></span>(6.5) 
$$h(\alpha_1) = h(\omega^k/y) < (1/2)\log(\omega) + \log(y) + 10^{-6}$$

and  $A_1 = 2 \ln(\alpha_1) < 2 \log(y) + 0.4813$ . Thus  $\max\{|b_j| A_j/A_1 : 1 \le j \le 3\} = p$  and we can take B = p.

Applying Matveev's theorem (Theorem 3.1 above) with  $\chi = 1$  and the above quantities gives

$$\begin{split} \log |\Lambda| &> -\frac{5 \cdot 16^5}{6} \cdot e^3 \cdot 9(3e/2) \cdot (26.25 + \log(4\log(2e))) \cdot 4 \cdot (2\log(y) + 0.4813) \cdot \log \omega \\ & \cdot \log(5) \cdot \log \left(3ep\log(2e)\right) \\ &> -\left(7.10 \cdot 10^{10} + 2.71 \cdot 10^{10}\log(p) + 2.96 \cdot 10^{11}\log(y) + 1.13 \cdot 10^{11}\log(y)\log(p)\right). \end{split}$$

Combining this lower bound for  $\log |\Lambda|$  with the upper bound in (6.3), and dividing by  $2 \log(y)$ , we obtain

$$1.476 \cdot 10^{11} + 5.62 \cdot 10^{10} \log(p) > p$$

using (6.2).

Applying Lemma 6.1 with  $a=1.476\cdot 10^{11},\ b=5.62\cdot 10^{10},\ h=1$  and x=p, so  $c=hb^{1/h}=b$  and

(6.6) 
$$p < b\log(b) + \frac{\log(b)}{\log(b) - 1} (a + b\log(\log(b))) < 1.74 \cdot 10^{12}.$$

The reason we take this step is because we first need an upper bound on p to control simultaneously the condition in (2.8) and the degenerate cases in our main theorem.

### Step (3): Non-degenerate case

Here we apply Theorem 2.1 to reduce our bound on p.

So that our linear form is in the form (2.1), we set

$$\alpha_1 = \omega$$
,  $\alpha_2 = \sqrt{5}$ ,  $\alpha_3 = \omega^k/y$   $b_1 = q$ ,  $b_2 = 1$  and  $b_3 = p$ 

and in what follows (Steps (3) and (4)), put

$$\Lambda = b_1 \log \alpha_1 + b_2 \log \alpha_2 - b_3 \log \alpha_3 = q \log (\omega) + 1 \cdot \log \left(\sqrt{5}\right) - p \log \left(\omega^k/y\right).$$

This is -1 times the  $\Lambda$  considered above in Steps (1) and (2).

Recall that we take

$$a_i \ge \rho |\log \alpha_i| - \log |\alpha_i| + 2\mathcal{D} \operatorname{h}(\alpha_i)$$

and here  $\mathcal{D}=2$ .

We have  $h(\omega) = \log(\omega)/2$ , so we can take  $a_1 = (\rho + 1)\log(\omega)$ .

Similarly, 
$$h(\sqrt{5}) = \log(\sqrt{5})$$
, so  $a_2 = (\rho + 3) \log(\sqrt{5})$ .

In Step (2), we saw that  $\log |\alpha_3| = \log |\alpha_3|$  (recall that  $\alpha_3$  here was denoted by  $\alpha_1$  there), so  $\rho |\log \alpha_3| - \log |\alpha_3| = (\rho - 1) \log |\alpha_3|$ . Applying (6.4), we obtain

$$\rho |\log \alpha_3| - \log |\alpha_3| < (\rho - 1) \log \omega + (\rho - 1) 10^{-6}$$
.

Combining this with (6.5), we can take

$$a_3 = (\rho - 1)\log(\omega) + 2\log(\omega) + 4\log(y) + (\rho + 3)10^{-6} = (\rho + 1)\log(\omega) + 4\log(y) + (\rho + 3)10^{-6}.$$

To apply Theorem 2.1, we need to select values for all the parameters there. I.e., the positive rational integers K, L, R,  $R_1$ ,  $R_2$ ,  $R_3$ , S,  $S_1$ ,  $S_2$ ,  $S_3$ , T,  $T_1$ ,  $T_2$  and  $T_3$ , along with the real numbers  $\rho$  and  $\chi$ .

We use the work in Section 5 to reduce the amount of choice involved here.

From (5.4), we see that K depends on  $a_1$ ,  $a_2$ ,  $a_3$ , L and a real number  $m \ge 1$ .

From (5.5), we see that the  $R_i$ 's,  $S_i$ 's and  $T_i$ 's depend on  $a_1$ ,  $a_2$ ,  $a_3$  and three positive real parameters  $c_1$ ,  $c_2$  and  $c_3$ . Furthermore, we put  $R = R_1 + R_2 + R_3 + 1$ ,  $S = S_1 + S_2 + S_3 + 1$  and  $T = T_1 + T_2 + T_3 + 1$ .

From (5.6), (5.7), (5.8) and (5.9), we have values for  $c_1$ ,  $c_2$  and  $c_3$  in terms of m, L,  $a_1$ ,  $a_2$ ,  $a_3$  and  $\chi$ . For our linear form, this just leaves m, L,  $\rho$  and  $\chi$  as unspecified parameters.

To apply Theorem 2.1, we do a brute force search. To minimise the effect of the degenerate case we will use Theorem 2 of [19]. But this also involves a search to obtain the best results, so we do not want to do such an additional search for every choice of m, L,  $\rho$  and  $\chi$  that we consider. Instead we do the degenerate case only once for each value of  $\chi$ .

For each of 20 equidistributed values of  $\chi$  satisfying  $0.5 \le \chi \le 1.5$ , we proceed as follows. First, we search over integer values of L with  $100 \le L \le 200$ , 20 values of each of m and  $\rho$  evenly distributed with  $4 \le m \le 9$  and  $7 \le \rho \le 12$  that lead to (2.8) being satisfied and so that  $KL\log(\rho)$  is as small as possible. With such a minimal choice of parameters for Step 3 for each value of  $\chi$ , we find the associated bound for Step 4 (the degenerate case) for this choice of parameters. The choice of  $\chi$  that leads to the best bound for both Step 3 and Step 4 is the one we use.

There is nothing special about using 20 such values. It was only chosen to give a good balance between speed and finding small admissible values of  $KL\log(\rho)$ . The ranges on the parameters were found by experimentation.

This search led to the choice

$$\chi = 0.75, L = 167, m = 6 \text{ and } \rho = 10.$$

We have

$$K = |Lma_1a_2a_3| = |221,945\log(y)|.$$

Since  $a = a_1$  and  $a' = a_2$ , we put

$$c_1 = 82.65..., c_2 = 100.13..., c_3 = 795.28....$$

Using these values and the values of the  $R_i$ 's in (5.5), we get

$$R_1 = \lfloor c_1 a_2 a_3 \rfloor = \lfloor 3458.9 \log(y) \rfloor, \quad R_2 = \lfloor c_2 a_2 a_3 \rfloor = \lfloor 4190.2 \log(y) \rfloor,$$

and

$$R_3 = |c_3 a_2 a_3| = |33280 \log(y)|.$$

Further

 $S_1 = \lfloor c_1 a_1 a_3 \rfloor = \lfloor 1750.2 \log(y) \rfloor, \quad S_2 = \lfloor c_2 a_1 a_3 \rfloor = \lfloor 2120.2 \log(y) \rfloor, \quad S_3 = \lfloor c_3 a_1 a_3 \rfloor = \lfloor 16839 \log(y) \rfloor$  and finally

$$T_1 = |c_1 a_1 a_2| = 4577, \quad T_2 = |c_2 a_1 a_2| = 5544,$$

and

$$T_3 = |c_3 a_1 a_2| = 44,039.$$

With  $\mathcal{V} = ((R_1 + 1)(S_1 + 1)(T_1 + 1))^{1/2}$ , we have  $\chi \mathcal{V} > 124,000 \log(y)$ , while  $5210 \log(y) > R_1 + S_1 + 1 = \max\{R_1 + S_1 + 1, S_1 + T_1 + 1, R_1 + T_1 + 1\}$ , since  $\log(y) > 10^{20}$ , so  $\mathcal{M} = \chi \mathcal{V}$ .

With these choices, along with our lower bound for y and upper bound for p, we also find that

$$\log(b_3'\eta_0) < \log\left((20465\log(y) + 27080)p\right) < \log\log(y) + 38.11 \quad \text{and}$$
$$\log(b_3''\zeta_0) < \log\left((10355\log(y) - 1/2)p + 27080\right) < \log\log(y) + 37.43.$$

Combining these estimates with Lemma 3.5(a) and our expression above for K, we obtain

$$\log(b') < 54.58.$$

As seen in Subsection 5.2, these choices imply that the conditions (2.9)–(2.13) of Theorem 2.1 hold. Moreover, the above choices have been made so that condition (2.8) holds.

Thus we have

$$\log |\Lambda| \ge -KL \log \rho - \log(KL) > -8.535 \cdot 10^7 \log(y).$$

Combining this with the upper bound from (6.3), we get

$$p < 42.68 \cdot 10^6$$
.

### Step (4): Degenerate case

Under condition (2.14) of Theorem 2.1, we obtain

$$p = b_3 \le \max\{T_1, T_2\} < 5600,$$

which is excluded since we assume  $p > 10 \cdot 10^6$ .

So we now consider condition (2.15) of Theorem 2.1, where we have

$$u_1b_1 + u_2b_2 + u_3b_3 = u_1q + u_2 + u_3p = 0$$

with  $gcd(u_1, u_2, u_3) = 1$ .

We put

$$U_1 := \frac{(S_1 + 1)(T_1 + 1)}{\mathcal{M} - \max\{S_1, T_1\}}, \quad U_2 := \frac{(R_1 + 1)(T_1 + 1)}{\mathcal{M} - \max\{R_1, T_1\}} \quad \text{and} \quad U_3 := \frac{(R_1 + 1)(S_1 + 1)}{\mathcal{M} - \max\{R_1, S_1\}}.$$

From the values of the relevant quantities in Step (3) and  $\log(y) > 10^{20}$ , we obtain

$$|u_1| \le \lfloor U_1 \rfloor = 65$$
,  $|u_2| \le U_2 = 130$  and  $|u_3| \le \lfloor U_3 \rfloor < 49.87 \log(y)$ .

We will use this linear relation between the  $b_i$ 's to reduce the linear form,  $\Lambda$ , to one in two logarithms. Let us make a remark here about how we choose which  $b_i$  to eliminate.

Remark. We can only eliminate a  $b_i$  with  $U_i$  bounded above by a constant. Trying to eliminate a  $b_i$ with  $U_i$  depending on some parameter (like  $U_3$  here depending on log y) leads to both the quantities  $a_1$  and  $a_2$  in Theorem 2 of [19] depending on that parameter, so we do not get an absolute upper bound on the quantity we are interested in (i.e., p here).

Here this means that we eliminate either  $b_1 = q$  or  $b_2 = 1$ . Since  $a_1 < a_2$  here, our heuristic argument in Subsection 5.3 above suggests that we eliminate  $b_1$ .

In our Pari/GP code, we tried eliminating both possibilities  $(b_1 \text{ and } b_2)$  and the best upper bound for p comes from eliminating  $b_1 = q$ . As noted above, this is in keeping with our heuristic argument in Subsection 5.3. So we consider  $u_1\Lambda$ :

$$u_1 \Lambda = u_1 q \log(\omega) + u_1 \log\left(\sqrt{5}\right) - u_1 p \log\left(\omega^k/y\right)$$
$$= -\left(u_2 q + u_3 p\right) \log\left(\omega\right) + u_1 \log\left(\sqrt{5}\right) - u_1 p \log\left(\omega^k/y\right)$$
$$= \log\left(\sqrt{5}^{u_1} \cdot \omega^{-u_2}\right) - p \log\left(\left(\omega^k/y\right)^{u_1} \cdot \omega^{u_3}\right).$$

We will use Theorem 2 in [19] to obtain lower bounds for this linear form. We put  $\alpha_1' = \sqrt{5}^{u_1} \cdot \omega^{-u_2}$ ,  $\alpha_2' = (\omega^k/y)^{u_1} \cdot \omega^{u_3}$ ,  $b_1 = 1$  and  $b_2 = p$ . We use  $\alpha_1'$  and  $\alpha_2'$  here for  $\alpha_1$  and  $\alpha_2$  in [19] in order not to confuse it with our  $\alpha_1$  and  $\alpha_2$  above. As mentioned above, using Laurent's Theorem 2 requires a search, here for the quantities that he labels as  $\rho$  (which plays the analogous role for linear forms in two logs as our  $\rho$ ) and  $\mu$ . Once again, we do a brute force search over 20 equidistributed values of each parameter with  $7 \le \varrho \le 11$  and  $0.5 \le \mu \le 0.7$ . In this way, we take

$$\varrho = 10, \qquad \mu = 0.61, \qquad a_1 = 1368.2 \qquad \text{and} \qquad a_2 = 524 \log(y).$$

We have

$$\frac{b_1}{a_2} + \frac{b_2}{a_1} < 0.00074p.$$

So  $2\log(p) - 9.373 < h < \log(p) - 2\log(p) - 9.372$ . Thus

$$\log |\Lambda| > 423,900 (\log(p) - 4.687)^2 \log(y)$$

Combining this with the upper bound for  $\Lambda$  in (6.3), we get

$$-423,900 \left(\log(p) - 4.687\right)^{2} \log(y) < -2p \log(y) + \log|e|.$$

Dividing both sides by  $2\log(y)$ , using  $\log(y) > 10^{20}$  and again applying Lemma 6.1 with  $a = \log(e)/\left(2 \cdot 10^{20} \exp(4.687)\right) < 10^{-6}$ ,  $b = 423,900/\left(2 \exp(4.687)\right)$ , b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2 and b = 2

$$p < 34.86 \cdot 10^6$$
.

But we also have to consider the case that we cannot eliminate  $b_1$ . This is the case when  $u_1 = 0$ . We proceed in the same way as we just did, but now eliminate  $b_2$ , since  $u_2$  is bounded above by a constant. Doing so gives us the upper bound  $p < 39 \cdot 10^6$ .

Combining this with the result of Step (3), we have proved that  $p \leq 42.68 \cdot 10^6$ .

Step (5): Iteration of Steps (3) and (4)

As in [9], we repeated Steps (3) and (4) a second time to obtain the improved upper bound  $p \le 19.4 \cdot 10^6$ .

We repeat this same search a third time with this further improved upper bound for p to obtain  $p < 17.92 \cdot 10^6$ .

| iteration | initial upper bound for $p$ | L   | m    | $\rho$ | χ    | ρ   | $\mu$ | new upper bound for $p$ |
|-----------|-----------------------------|-----|------|--------|------|-----|-------|-------------------------|
| 1         | $1.8 \cdot 10^{12}$         | 167 | 6    | 10     | 0.75 | 10  | 0.61  | $43 \cdot 10^{6}$       |
| 2         | $43 \cdot 10^{6}$           | 105 | 7.25 | 9.75   | 1.03 | 10  | 0.61  | $19.4 \cdot 10^6$       |
| 3         | $19.4 \cdot 10^6$           | 104 | 7.4  | 9.4    | 1.06 | 9.8 | 0.61  | $17.92 \cdot 10^6$      |

The three iterations took 180, 187 and 70 seconds on a Windows laptop with an Intel i7-9750H  $2.60\mathrm{GHz}$  CPU and  $16\mathrm{Gb}$  of RAM.

The third iteration gives us the upper bound for p stated in the theorem.

From the table, one can see that little improvement is obtained after the second iteration.

If one could ignore the degenerate case, as we conjecture should be possible, and only consider the inequality (2.8) for the non-degenerate case, then one would obtain  $p < 12.4 \cdot 10^6$  instead. So we are within 50% of the best possible result that our transcendence argument can provide. Our kit should always provide such proximity to the optimal result when considering the real case for our linear forms in logs (as described in Subsection 2.1).

6.2. **Example 2:**  $x^2 + 7 = y^p$ . This is the case D = 7 examined in detail in Section 15 of [10]. There the authors claimed that  $p < 130 \cdot 10^6$ . Our work here suggests that the best possible bound they could have obtained was  $p < 156 \cdot 10^6$ . While our result here is over 6 times smaller than this, our improvement here is not as large as for the previous example. The reason is because in [10], the zero estimate of Laurent [18], given in Appendix A below, was used. This was an improvement over the zero estimate used in [9].

So we take the opportunity here to correct the handling of D = 7 in that paper. In addition to the above, not all of the  $R_i$ 's,  $S_i$ 's and  $T_i$ 's can be constants as stated in Section 15 of [10]. A dependence on  $\log(y)$  is required. See our correct choice of these parameters in Step (3) below.

One last note about our result here. The upper bound for p is the best possible one, given our inequality (2.8) for the non-degenerate case. The degenerate case does not adversely affect the results we obtain here. This turns out to always happen when, as here, we are considering the imaginary case for our linear forms in logs (as described in Subsection 2.1).

**Theorem 6.3.** If  $x^2 + 7 = y^p$  has a solution for a prime  $p \ge 3$  with  $x, y \in \mathbb{Z}$ , then (6.7)  $p < 25 \cdot 10^6$ .

*Proof.* We will assume that  $p > 20 \cdot 10^6$  and use the modular lower bound for y in equation (14) of [10]:

(6.8) 
$$y \ge (\sqrt{p} - 1)^2 > 19.9 \cdot 10^6.$$

We will use the principal branch of the logarithm throughout the proof.

## Step (1): Linear form definition and upper bound

In Section 15 of [10], on page 56, the authors consider

<span id="page-37-0"></span>
$$\Lambda = 2\log\left(\varepsilon_1\overline{\alpha_0}/\alpha_0\right) + p\log\left(\varepsilon_2\overline{\gamma}/\gamma\right) + iq\pi.$$

for some rational integer q with |q| < p,  $\varepsilon_1, \varepsilon_2 = \pm 1$ ,  $\alpha_0 = (1 + \sqrt{-7})/2$  and  $\gamma$  is an algebraic integer in  $\mathbb{Q}(\sqrt{-7})$  with norm y such that

<span id="page-37-1"></span>
$$\left(\frac{x-\sqrt{-7}}{x+\sqrt{-7}}\right)^k = \left(\overline{\alpha_0}/\alpha_0\right)^\kappa \left(\pm \overline{\gamma}/\gamma\right)^p.$$

This expression comes from Lemma 13.1 of [10] and its proof since  $\mathbb{Q}\left(\sqrt{-7}\right)$  has class number 1, so  $k_0 = 1$  there. As a result, their  $\kappa = 2$  and k = 1. They assert in the proof of their Lemma 13.4 that this value of  $\alpha_0$  is valid.

From their Lemma 13.3, we have

(6.9) 
$$\log |\Lambda| < -\frac{p}{2}\log(y) + \log\left(2.2\sqrt{7}\right),$$

since  $D_1 = 1$  and  $D_2 = 7$ .

This is the case (I) linear form that they consider there.

#### Step (2): Matveev

In the notation of Theorem 3.1, we have  $\alpha_1 = \varepsilon_2 \overline{\gamma}/\gamma$ ,  $\alpha_2 = \varepsilon_1 \overline{\alpha_0}/\alpha_0$ ,  $\alpha_3 = -1$ ,  $b_1 = p$ ,  $b_2 = 2$  and  $b_3 = q$ . So  $D = \chi = 2$ .

Note that we have swapped the  $\alpha_1$  term with the  $\alpha_2$  term here with those in the case (I) linear form in [10]. This will result in  $A_1$  being the largest of the  $A_i$ 's, Doing so lets us take B=p in Theorem 3.1.

Recall that  $A_j \ge \max\{D \, h(\alpha_j), |\log \alpha_j|\}$ . Since the norm of  $\gamma$  is y, we have  $h(\gamma) = \log(y)/2$  and since  $\alpha_1$  is on the unit circle, by our choice of  $\varepsilon_2$ , we have  $|\log \alpha_1| < \pi/2$ . Thus, we can take  $A_1 = \log(y)$ , since  $y > 20 \cdot 10^6$  (by (6.8)).

Similarly, for  $A_2$ , we have d=2 by Lemma 13.1 and Table 4 of [10]. So from their Lemma 13.1,  $h(\alpha_2) = \log(2)/2$ . Also,  $|\log \alpha_2| = 0.722734...$ , so we can take  $A_2 = 0.73$ .

Lastly, we can take  $A_3 = \pi$ .

Applying Matveev's theorem (Theorem 3.1 above) with the above quantities gives

$$\log |\Lambda| > -\frac{5 \cdot 16^5}{6 \cdot 2} e^3 (7 + 2 \cdot 2)(3e/2)^2 \cdot \left(26.25 + \log\left(2^2 \log(2e)\right)\right) \cdot 2^2 \log(y) 0.73\pi \log\left(1.5e \cdot 2p \log(2e)\right) \\ > -4.11 \cdot 10^{11} \log(y) \log(13.81p).$$

Combining this lower bound for  $\log |\Lambda|$  with the upper bound in (6.9), and dividing by  $\log(y)/2$ , we obtain

$$8.21 \cdot 10^{11} \log(p) + 2.16 \cdot 10^{12} > 8.21 \cdot 10^{11} \log(13.81p) + 2\log\left(2.2\sqrt{7}\right)/\log(y) > p,$$

using (6.8).

Applying Lemma 6.1 with  $a=2.16\cdot 10^{12},\,b=8.21\cdot 10^{11},\,h=1$  and x=p, so  $c=hb^{1/h}=b$  and

(6.10) 
$$p < b\log(b) + \frac{\log(b)}{\log(b) - 1} (a + b\log(\log(b))) < 2.76 \cdot 10^{13}.$$

### Step (3): Non-degenerate case

Here we apply Theorem 2.1 to reduce our bound on p.

Recall that we take  $a_i \ge \rho |\log \alpha_i| - \log |\alpha_i| + 2\mathcal{D} \operatorname{h}(\alpha_i)$  and here  $\mathcal{D} = 1$ .

Using the values of h ( $\alpha_i$ ) and  $|\log \alpha_i|$  that we found in Step (2), we can take  $a_1 = \rho \pi/2 + \log(y)$ ,  $a_2 = 0.723\rho + \log(2)$  and  $a_3 = \rho \pi$ .

To apply Theorem 2.1, we do a brute force search in the same way as we did in the first example. For each of 20 equidistributed values of  $\chi$  satisfying  $0.04 \le \chi \le 0.24$ , we proceed as follows. First, we search over integer values of L with  $30 \le L \le 200$ , 20 values of each of m and  $\rho$  evenly distributed with  $10 \le m \le 30$  and  $3 \le \rho \le 13$  that lead to (2.8) being satisfied and so that  $KL\log(\rho)$  is as small as possible. With such a minimal choice of parameters for Step 3 for each value of  $\chi$ , we find the associated bound for Step 4 (the degenerate case) for this choice of parameters. The choice of  $\chi$  that leads to the best bound for both Step 3 and Step 4 is the one we use.

This search led to the choice

$$\chi = 0.08$$
,  $L = 106$ ,  $m = 21.0$  and  $\rho = 5.5$ .

Since  $|Lma_1a_2a_3| < |300,476\log(y)|$ , we put

$$K = \lfloor 231, 600 \log(y) \rfloor.$$

We have  $a = a_2$  and  $a' = a_3$  and put

$$c_1 = 33.46..., c_2 = 243.59..., c_3 = 1163.65...$$

Using these values and the values of the  $R_i$ 's in (5.5), we get

$$R_1 = \lfloor c_1 a_2 a_3 \rfloor = 2299, \quad R_2 = \lfloor c_2 a_2 a_3 \rfloor = 16,737,$$

and

$$R_3 = |c_3 a_2 a_3| = 79,953.$$

Further,

 $S_1 = \lfloor c_1 a_1 a_3 \rfloor = \lfloor 876 \log y \rfloor, \quad S_2 = \lfloor c_2 a_1 a_3 \rfloor = \lfloor 6373 \log y \rfloor, \quad S_3 = \lfloor c_3 a_1 a_3 \rfloor = \lfloor 30440 \log y \rfloor$  and finally

$$T_1 = |c_1 a_1 a_2| = |202 \log y|, \quad T_2 = |c_2 a_1 a_2| = |1467 \log y|,$$

and

$$T_3 = |c_3 a_1 a_2| = |7006 \log y|.$$

With  $\mathcal{V} = ((R_1 + 1)(S_1 + 1)(T_1 + 1))^{1/2}$ , we have  $\chi \mathcal{V} > 1611 \log(y)$ , while  $1100 \log(y) > S_1 + T_1 + 1 = \max\{R_1 + S_1 + 1, S_1 + T_1 + 1, R_1 + T_1 + 1\}$ , since  $\log(y) > 17.4$ , so  $\mathcal{M} = \chi \mathcal{V}$ .

With these choices, along with our lower bound for y and upper bound for n, we also find that

$$\log(b_3'\eta_0) < \log((4337\log(y) + 49,500)n) < \log\log(y) + 39.85$$
 and  $\log(b_3''\zeta_0) < \log((8680 + 18,850n)\log(y)) < \log\log(y) + 40.8$ .

Combining these estimates with Lemma 3.5(a) and our expression above for K, we obtain

$$\log(b') < 59.6.$$

As seen above, these choices imply that the conditions (2.9)–(2.13) of Theorem 2.1 hold. Moreover, the above choices have been made so that condition (2.8) holds.

Thus we have

$$\log |\Lambda| \ge -KL \log \rho - \log(KL) > -4.185 \cdot 10^7 \log(y).$$

Combining this with the upper bound from (6.3), we get

$$p < 83.69 \cdot 10^6$$
.

### Step (4): Degenerate case

 $\overline{\text{Under condition } (2.14) \text{ of }}$  Theorem 2.1, we obtain

$$p = b_1 \le \max\{R_1, R_2\} < 16,800,$$

which is excluded since we assume  $p > 20 \cdot 10^6$ .

So we now consider condition (2.15) of Theorem 2.1, where we have

$$u_1b_1 + u_2b_2 + u_3b_3 = u_1q + u_2 + u_3p = 0$$

with  $gcd(u_1, u_2, u_3) = 1$ .

We put

$$U_1 := \frac{(S_1 + 1)(T_1 + 1)}{\mathcal{M} - \max\{S_1, T_1\}}, \quad U_2 := \frac{(R_1 + 1)(T_1 + 1)}{\mathcal{M} - \max\{R_1, T_1\}} \quad \text{and} \quad U_3 := \frac{(R_1 + 1)(S_1 + 1)}{\mathcal{M} - \max\{R_1, S_1\}}.$$

From the values of the relevant quantities in Step (3) and log(y) > 17.4, we obtain

$$|u_1| \le U_1 < 239.64 \log(y), \quad |u_2| \le \lfloor U_2 \rfloor = 328 \quad \text{and} \quad |u_3| \le \lfloor U_3 \rfloor = 2735.$$

Here we use this linear relation between the  $b_i$ 's to reduce the linear form,  $\Lambda$ , to one in two logarithms by eliminating  $b_2$ :

$$\begin{split} u_2 \Lambda &= 2u_2 \log \left( \varepsilon_1 \overline{\alpha_0} / \alpha_0 \right) + u_2 p \log \left( \varepsilon_2 \overline{\gamma} / \gamma \right) + u_2 q \log (-1) \\ &= - \left( u_1 p + u_3 q \right) \log \left( \varepsilon_1 \overline{\alpha_0} / \alpha_0 \right) + u_2 p \log \left( \varepsilon_2 \overline{\gamma} / \gamma \right) + u_2 q \log (-1) \\ &= p \log \left( \left( \varepsilon_2 \overline{\gamma} / \gamma \right)^{u_2} \cdot \left( \varepsilon_1 \overline{\alpha_0} / \alpha_0 \right)^{-u_1} \right) - q \log \left( \left( \varepsilon_1 \overline{\alpha_0} / \alpha_0 \right)^{u_3} \cdot (-1)^{-u_2} \right). \end{split}$$

So we put  $\alpha_1 = (\varepsilon_2 \overline{\gamma}/\gamma)^{u_2} \cdot (\varepsilon_1 \overline{\alpha_0}/\alpha_0)^{-u_1}$ ,  $\alpha_2 = (\varepsilon_1 \overline{\alpha_0}/\alpha_0)^{u_3} \cdot (-1)^{-u_2}$ ,  $b_1 = p$  and  $b_2 = q$  in Theorem 2 of [19]. In the same way as in Example 1, we take

$$\varrho = 180, \quad \mu = 0.61, \quad a_1 = 495.2 \log(y) + 565.5 \quad \text{and} \quad a_2 = 2461.3.$$

We have

$$\frac{b_1}{a_2} + \frac{b_2}{a_1} < 0.00052p,$$

since D = 1,  $\log(y) > 17.4$  and  $p > 20 \cdot 10^6$ . So  $\log(p) - 4.431 < h < \log(p) - 4.185$ . Thus

$$\log |\Lambda| > 28,100 (\log(p) - 4.185)^2 \log(y).$$

Combining this with the upper bound for  $\Lambda$  in (6.9), we get

$$-28,100 \left(\log(p) - 4.185\right)^2 \log(y) < -(p/2) \log(y) + \log \left|2.2 \sqrt{7}\right|.$$

Dividing both sides by  $-(1/2)\log(y)$  and again applying Lemma 6.1 with

$$a = \frac{\log(2.2\sqrt{7})}{(1/2)\log(19.9 \cdot 10^6)\exp(4.185)} < 0.0032,$$

 $b = 28,100/(0.5\exp(4.185)), \ h = 2 \ {\rm and} \ x = p/\exp(4.185), \ {\rm we \ get} \ c < 58.46 \ {\rm and}$ 

$$p < \exp(4.185) \cdot 347^2 < 79.2 \cdot 10^6$$

Similarly, when we consider the possibility that  $u_2 = 0$ , we find that  $p < 54.2 \cdot 10^6$ .

Combining this with the result of Step (3), we have proved that  $p < 84 \cdot 10^6$ .

Step (5): Iteration of Steps (3) and (4)

As in [10], we repeated Steps (3) and (4) a second time using the improved upper bound  $p < 84 \cdot 10^6$ .

| iteration | initial upper bound for $p$ | L   | m    | ρ    | χ    | ρ   | $\mu$ | new upper bound for $p$ |
|-----------|-----------------------------|-----|------|------|------|-----|-------|-------------------------|
| 1         | $2.76 \cdot 10^{13}$        | 106 | 21.0 | 5.5  | 0.08 | 180 | 0.61  | $84 \cdot 10^6$         |
| 2         | $84 \cdot 10^{6}$           | 59  | 18.0 | 6.0  | 0.1  | 180 | 0.61  | $29 \cdot 10^{6}$       |
| 3         | $29 \cdot 10^{6}$           | 59  | 18.0 | 5.75 | 0.1  | 180 | 0.61  | $25.4 \cdot 10^6$       |
| 4         | $25.5 \cdot 10^{6}$         | 57  | 19.0 | 5.75 | 0.1  | 180 | 0.61  | $24.94 \cdot 10^6$      |

The four iterations took 191, 188, 103 and 104 seconds on a Windows laptop with an Intel i7-9750H 2.60GHz CPU and 16Gb of RAM.

The fourth iteration gives us the upper bound for p stated in the theorem.

#### References

- <span id="page-40-20"></span>[1] Y. M. Aleksentsev, The Hilbert polynomial and linear forms in the logarithms of algebraic numbers, Izv. Math. 72 (2008), 1063–1110.
- <span id="page-40-13"></span><span id="page-40-3"></span>[2] A. Baker, Linear forms in the logarithms of algebraic numbers. I, Mathematika 12 (1966), 204–216.
- [3] A. Baker, H. Davenport, The equations  $3x^2 2 = y^2$  and  $8x^2 7 = z^2$ , Quart. J. Math. Oxford Ser. (2) 20 (1969), 129–137.
- <span id="page-40-10"></span>[4] C. D. Bennett, J. Blass, A. M. W. Glass, D. B. Meronk, R. P. Steiner, Linear forms in the logarithms of three positive rational numbers, J. Théor. Nombres Bordeaux 9 (1997), 97–136.
- <span id="page-40-15"></span>[5] M.A. Bennett, K. Győry, Mignotte, Á. Pintér, Binomial Thue equations and polynomial powers, Comp. Math. 142 (2006), 1103–1121.
- <span id="page-40-16"></span>[6] M.A. Bennett, S. Dahmen, Mignotte, S. Siksek, Shifted powers in binary recurrence sequences, Math. Proc. Camb. Phil. Soc. 158 (2015), 305–329.
- <span id="page-40-1"></span><span id="page-40-0"></span>[7] Yu. Bilu, G. Hanrot, Solving Thue Equations of High Degree, J. Number Theory 60 (1996), 373–392.
- <span id="page-40-5"></span>[8] Y. Bugeaud, Linear Forms in Logarithms and Applications, European Mathematical Society, Zurich, 2018.
- Y. Bugeaud, M. Mignotte, S. Siksek, Classical and modular approaches to exponential Diophantine equations I. Fibonacci and Lucas perfect powers, Ann. Math. 163 (2006), 969-1018.
- <span id="page-40-6"></span>[10] Y. Bugeaud, M. Mignotte, S. Siksek, Classical and Modular Approaches to Exponential Diophantine Equations II. The Lebesgue-Nagell Equation, Comp. Math. 142 (2006), 31–62.
- <span id="page-40-21"></span><span id="page-40-14"></span>[11] J. Dieudonné, Calcul infinitésimal (2nd ed), Hermann, Paris, 1980.
- [12] A. Dujella, A. Pethő, A generalization of a theorem of Baker and Davenport, Quart. J. Math. Oxford Ser. (2) 49 (1998), 291–306.
- <span id="page-40-23"></span><span id="page-40-22"></span>[13] N. Gouillon, Un lemme de zéros, Comptes Rendus Acad. Sci. Paris, Ser. I, 335 (2002), 167–170.
- [14] N. Gouillon, Minorations explicites de formes linéaires en deux logarithmes, Thèse de Docteur de l'université de la Méditerranée Aix-Marseille II, (2003) https://tel.archives-ouvertes.fr/tel-00003964.
- <span id="page-40-8"></span><span id="page-40-7"></span>[15] M. Laurent, Sur quelques résultats récents de transcendance, Astérisque 198-200 (1991), 209-230.
- [16] M. Laurent, Hauteurs de matrices d'interpolation, Approximations diophantiennes et nombres transcendants, Luminy (1990), ed. P. Philippon, de Gruyter (1992), 215–238.
- <span id="page-40-17"></span><span id="page-40-9"></span>[17] M. Laurent, Linear forms in two logarithms and interpolation determinants, Acta Arith. 66 (1994), 181–199.
- <span id="page-40-11"></span>[18] M. Laurent, Personal communication to M. Mignotte, Nov. 2003.
- [19] M. Laurent, Linear forms in two logarithms and interpolation determinants II, Acta Arith. 133 (2008), 325–348.
- <span id="page-40-18"></span>[20] M. Laurent, M. Mignotte, Y. Nesterenko, Formes linéaires en deux logarithmes et déterminants d'interpolation, J. Number Theory 55 (1995), 285–321.
- <span id="page-40-12"></span>[21] A.K. Lenstra, H.W. Lenstra Jr., L. Lovász, Factoring polynomials with rational coefficients, Math. Ann. 261 (1982), 515–534.
- <span id="page-40-19"></span>[22] E. M. Matveev, An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers. II, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180. English transl. in Izv. Math. 64 (2000), 1217– 1269.
- <span id="page-40-4"></span><span id="page-40-2"></span>[23] The PARI Group, PARI/GP version 2.14.0, Univ. Bordeaux, 2021, http://pari.math.u-bordeaux.fr/.
- <span id="page-40-25"></span>[24] A. Pethő, Perfect powers in second order linear recurrences, J. Number Theory 15 (1982), 5-13.
- [25] A. Pethő, B.M.M. de Weger, Products of Prime Powers in Binary Recurrence Sequences Part I: The hyperbolic Case, with an Application to the generalized Ramanujan-Nagell equation, Math. Comp. 47 (1986), 713–727.
- <span id="page-40-24"></span>[26] P. Philippon, Lemmes de zéros dans les groupes algébriques commutatifs, Bull. Soc. Math. France, 114 (1987), 355–383. Errata et addenda, id., 115 (1987), 397–398.

- <span id="page-41-4"></span>[27] J. B. Rosser, L. Schoenfeld, Approximate Formulas for Some Functions of Prime Numbers, Ill. J. Math. 6 (1962), 64–94.
- <span id="page-41-2"></span>[28] T. N. Shorey, C. L. Stewart, On the Diophantine equation  $ax^{2t} + bx^{t}y + cy^{2} = d$  and pure powers in recurrence sequences, Math. Scand. **52** (1983), 24–36.
- <span id="page-41-1"></span><span id="page-41-0"></span>[29] R. Tijdeman, On the equation of Catalan, Acta Arith. 29 (1976), 197-209.
- <span id="page-41-3"></span>[30] N. Tzanakis, B. M. M. de Weger, On the practical solution of the Thue equation, J. Number Theory 31 (1989), 99–132.
- [31] M. Waldschmidt, Diophantine Approximation on Linear Algebraic Groups, Springer, Berlin, 2000.

#### APPENDIX A. A ZERO ESTIMATE BY MICHEL LAURENT

We revisit the original argument due to Masser [2], establishing zero lemmas in algebraic commutative groups. Starting with a hypersurface, his approach is based on the construction of complete intersections in successive codimensions 2, 3, ..., using subsets of points  $\Sigma_1, \Sigma_2, \ldots$  as translation operators. Compared with subsequent works, see [3] for instance, the process enables us to control efficiently the possible degeneracies at each step of the construction. We take advantage of this feature to minimise the size of the sets  $\Sigma_1, \Sigma_2$  and  $\Sigma_3$  occurring in the following proposition.

<span id="page-41-6"></span>**Proposition A.1.** Let  $\mathbb{K}$  be an algebraically closed field of characteristic 0. Let  $K_1$ ,  $K_2$  and L be non-negative integers and let  $\Sigma_1$ ,  $\Sigma_2$  and  $\Sigma_3$  be finite subsets of the group  $G = \mathbb{K}^2 \times \mathbb{K}^\times$  (whose composition law is written additively). Assume that  $\Sigma_1$ ,  $\Sigma_2$  and  $\Sigma_3$  contain the origin (0,0,1) of G and that

<span id="page-41-8"></span>
$$\begin{cases} \operatorname{Card} \left\{ ax_1 + bx_2 : \exists y \in \mathbb{K}^\times \text{ with } (x_1, x_2, y) \in \Sigma_1 \right\} &> \max \left\{ K_1, K_2 \right\}, \ \forall (a, b) \in \mathbb{K}^2 \setminus \{ (0, 0) \}, \\ \operatorname{Card} \left\{ y : \exists (x_1, x_2) \in \mathbb{K}^2 \text{ with } (x_1, x_2, y) \in \Sigma_1 \right\} &> L, \end{cases}$$

<span id="page-41-9"></span>
$$\begin{cases} \operatorname{Card} \left\{ (ax_1 + bx_2, y) : (x_1, x_2, y) \in \Sigma_2 \right\} &> 2 \max \left\{ K_1, K_2 \right\} L, \ \forall (a, b) \in \mathbb{K}^2 \setminus \left\{ (0, 0) \right\}, \\ \operatorname{Card} \left\{ (x_1, x_2) : \exists y \in \mathbb{K}^\times \ with \ (x_1, x_2, y) \in \Sigma_2 \right\} &> 2K_1K_2, \end{cases}$$
and

(A.3) 
$$\operatorname{Card}\Sigma_3 > 6K_1K_2L.$$

Let s be a non-zero polynomial of  $\mathbb{K}[X_1, X_2, Y]$ , whose partial degrees in the variables  $X_1, X_2$  and Y are bounded by  $K_1$ ,  $K_2$  and L, respectively. Then s does not vanish identically on the set  $\Sigma_1 + \Sigma_2 + \Sigma_3$ .

Notice that a similar result has been obtained by Gouillon [1] for polynomials s of total degree in  $X_1$  and  $X_2$  bounded by  $2 \max \{K_1, K_2\}$ , with a constant 12 instead of 6 in the above main condition (A.3) and where  $\mathbb{K} = \mathbb{C}$ .

# <span id="page-41-7"></span>A.1. Geometrical preliminaries. We embed naturally the group G in the product

<span id="page-41-5"></span>
$$\mathbf{P} = \mathbf{P}^1(\mathbb{K}) \times \mathbf{P}^1(\mathbb{K}) \times \mathbf{P}^1(\mathbb{K}).$$

For any closed irreducible subvarieties  $V \subseteq \mathbf{P}$  of codimension  $0 \le r \le 3$ , and any triple of integers (a, b, c) with

$$a \in \{0,1\}, b \in \{0,1\}, c \in \{0,1\} \text{ and } a+b+c=r,$$

we define the multidegrees  $\delta_{a,b,c}(V)$  as the intersection degree

$$\delta_{a,b,c}(V) = \operatorname{Card} \left\{ V \cap \pi_1^{-1}(L_a) \cap \pi_2^{-1}(L_b) \cap \pi_3^{-1}(L_c) \right\},\,$$

where  $L_a$ ,  $L_b$  and  $L_c$  stand for generic linear subvarieties in  $\mathbf{P}^1(\mathbb{K})$  with respective dimensions a, b and c (thus  $L_1 = \mathbf{P}^1(\mathbb{K})$  and  $L_0$  is a point) and where the maps  $\pi_j : \mathbf{P} \to \mathbf{P}^1(\mathbb{K})$  denote the three

canonical projections. We also extend to cycles (meaning formal linear combinations with integer coefficients of closed irreducible subvarieties of codimension r in  $\mathbf{P}$ ) the above definition of the multidegrees  $\delta_{a,b,c}$ . Let Z be a cycle of codimension  $r \leq 2$  in  $\mathbf{P}$  and let  $s \in \mathbb{K}[X_1, U_1; X_2, U_2; Y, V]$  be a non-zero polynomial which is homogeneous of respective degrees  $D_{X_1}$ ,  $D_{X_2}$ ,  $D_Y$  in each of the three pairs of variables  $(X_1, U_1)$ ,  $(X_2, U_2)$  and (Y, V). Assume that s does not vanish identically on each component of Z. Then Bezout's Theorem gives us the multidegrees of the intersection cycle  $Z \cdot (s)$  of codimension r+1 in  $\mathbf{P}$ . For any a, b and c as above with a+b+c=r+1, we have the equalities:

<span id="page-42-0"></span>(A.4) 
$$\delta_{a,b,c}(Z \cdot (s)) = D_{X_1} \delta_{a-1,b,c}(Z) + D_{X_2} \delta_{a,b-1,c}(Z) + D_Y \delta_{a,b,c-1}(Z),$$

where the multidegrees  $\delta$  appearing on the right-hand side are understood to be zero whenever the indices a-1 or b-1 or c-1 are negative.

Now the above Bezout equalities on **P** induce upper bounds on G in the following way. For any irreducible subvarieties  $V \subseteq G$ , we denote by  $\delta_{a,b,c}(V)$  the corresponding multidegree  $\delta_{a,b,c}(\overline{V})$  of its Zariski closure  $\overline{V}$  in **P**, and if Z is any cycle in G, that is to say some formal linear combination of irreducible subvarieties of G of the same codimension, we define  $\delta_{a,b,c}(Z)$  by linearity.

Let  $s_1$ ,  $s_2$  and  $s_3$  be three non-zero polynomials of  $\mathbb{K}[X_1, X_2, Y]$  with partial degrees in  $X_1$ ,  $X_2$  and Y respectively bounded by  $K_1$ ,  $K_2$  and L. Denote by  $Z_1 = (s_1)$  the (eventually null) divisor of the zeroes of  $s_1$  on G and assume that  $s_2$  does not vanish identically on any component of  $Z_1$ . Let  $Z_2 = Z_1 \cdot (s_2)$  be the (eventually null) intersection cycle on G of codimension 2. Assume again that  $s_3$  does not vanish identically on any component of  $Z_2$  and put  $Z_3 = Z_2 \cdot (s_3)$ . Notice that our assumptions mean equivalently that the sequence  $(s_1, s_2, s_3)$  is a regular sequence in the local ring of any common zero of  $s_1$ ,  $s_2$  and  $s_3$  on G. Then the above trihomogeneous version of Bezout's theorem in equation (A.4) implies inductively the upper bounds for the multidegrees of the intersection cycles  $Z_1$ ,  $Z_2$  and  $Z_3$ :

<span id="page-42-2"></span>(A.5) 
$$\delta_{1,0,0}(Z_1) \leq K_1, \quad \delta_{0,1,0}(Z_1) \leq K_2, \quad \delta_{0,0,1}(Z_1) \leq L,$$

<span id="page-42-3"></span>(A.6) 
$$\delta_{1,1,0}(Z_2) \le 2K_1K_2$$
,  $\delta_{0,1,1}(Z_2) \le 2K_2L$ ,  $\delta_{1,0,1}(Z_2) \le 2K_1L$  and

(A.7) 
$$\delta_{1,1,1}(Z_3) \le 6K_1K_2L.$$

A.2. **Proof of Proposition A.1.** Suppose on the contrary that there exists a non-zero polynomial  $s \in \mathbb{K}[X_1, X_2, Y]$  with partial degrees in  $X_1$ ,  $X_2$  and Y bounded by  $K_1$ ,  $K_2$  and L and vanishing on  $\Sigma_1 + \Sigma_2 + \Sigma_3$ . Then we plan to construct polynomials  $s_1$ ,  $s_2$  and  $s_3$  as in Section A.1 and vanishing moreover respectively on the subsets  $\Sigma_1 + \Sigma_2 + \Sigma_3$ ,  $\Sigma_2 + \Sigma_3$  and  $\Sigma_3$ . Since

<span id="page-42-1"></span>
$$\delta_{1,1,1}(Z_3) \geq \operatorname{Card} \Sigma_3$$
,

the assumption (A.3) of the proposition will contradict equation (A.7).

We start with  $s_1 = s$ . Notice that the cycle  $Z_1 = (s_1)$  is non-zero since the points  $\Sigma_1 + \Sigma_2 + \Sigma_3$  are contained in its support.

Let us construct  $s_2$ . Observe first that for any component V of  $Z_1$ , there exists a translated variety g + V, for some  $g \in \Sigma_1$ , which is not a component of  $Z_1$ . Otherwise by equation (A.5), we should have the upper bounds

Card 
$$(\Sigma_1/H) \, \delta_{1,0,0}(V) \leq \delta_{1,0,0}(Z_1) \leq K_1$$
,  
Card  $(\Sigma_1/H) \, \delta_{0,1,0}(V) \leq \delta_{0,1,0}(Z_1) \leq K_2$  and  
Card  $(\Sigma_1/H) \, \delta_{0,0,1}(V) \leq \delta_{0,0,1}(Z_1) \leq L$ ,

where  $H = \{g \in G : g + V = V\}$  is the stabiliser of V. Clearly H is an algebraic subgroup of G and dim  $H \leq 2$ .

When  $H = W \times \mathbb{K}^{\times}$ , where W is either  $\{0\}$  or a line  $aX_1 + bX_2 = 0$  in  $\mathbb{K}^2$ , at least one of the degrees  $\delta_{1,0,0}(V)$  or  $\delta_{0,1,0}(V)$  is positive and we get a contradiction with the first lower bound of (A.1).

When  $H = W \times \mu$ , with a finite multiplicative group  $\mu$ , then  $\delta_{0,0,1}(V) \geq \operatorname{Card}(\mu)$ , and we deduce from the last upper bound

$$\operatorname{Card}\left\{y: \exists (x_1, x_2) \in \mathbb{K}^2 \text{ with } (x_1, x_2, y) \in \Sigma_1\right\} \leq \operatorname{Card}\left(\Sigma_1/(W \times \{1\})\right)$$
$$\leq \operatorname{Card}\left(\Sigma_1/(W \times \mu)\right) \operatorname{Card}(\mu) \leq L,$$

which contradicts the second lower bound of (A.1).

Therefore, for some  $g \in \Sigma_1$ , the translated polynomial  $s_1 \circ \tau_g$  does not vanish identically on V. Now a generic linear combination  $s_2$  of the polynomials  $s_1 \circ \tau_g$ ,  $g \in \Sigma_1$  has the required properties.

We construct  $s_3$  in a similar way, proving first that for any component V of  $Z_2 = Z_1 \cdot (s_2)$ , the translated varieties  $g + V, g \in \Sigma_2$ , are not all components of  $Z_2$ . Otherwise we should deduce from (A.6) the upper bounds

<span id="page-43-3"></span>(A.8) 
$$\operatorname{Card}(\Sigma_{2}/H) \, \delta_{1,1,0}(V) \leq \delta_{1,1,0}(Z_{2}) \leq 2K_{1}K_{2},$$
  
 $\operatorname{Card}(\Sigma_{2}/H) \, \delta_{1,0,1}(V) \leq \delta_{1,0,1}(Z_{2}) \leq 2K_{1}L \text{ and }$   
 $\operatorname{Card}(\Sigma_{2}/H) \, \delta_{0,1,1}(V) \leq \delta_{0,1,1}(Z_{2}) \leq 2K_{2}L,$ 

where  $H = \{g \in G : g+V = V\}$  is again the stabiliser of V. Now dim  $H \le 1$ . When  $H = \{0\} \times \mathbb{K}^{\times}$ , the curve V is some line  $(u, v, \mathbb{K}^{\times})$  and  $\delta_{1,1,0}(V) = 1$ . Then the first upper bound in (A.8) contradicts the second lower bound of (A.2).

Suppose now that  $H = W \times \mu$ , where  $\mu$  is a finite multiplicative group and W is either  $\{0\}$  or a line  $aX_1 + bX_2 = 0$ . The projection  $\pi_1 \times \pi_2$  restricted to V is then a finite map on to its image in  $\mathbb{K}^2$  of degree  $\geq \operatorname{Card}(\mu)$ . Then at least one of the multidegrees  $\delta_{1,0,1}(V)$  or  $\delta_{0,1,1}(V)$  is  $\geq \operatorname{Card}(\mu)$ . Thus we find the upper bounds

$$\operatorname{Card} \{ (ax_1 + bx_2, y) : (x_1, x_2, y) \in \Sigma_2 \} \leq \operatorname{Card} (\Sigma_2 / (W \times \{1\}))$$
  
$$\leq \operatorname{Card} (\Sigma_2 / (W \times \mu)) \operatorname{Card}(\mu) \leq 2 \max \{ K_1, K_2 \} L,$$

which contradict the first lower bound of (A.2).

Finally, we take for  $s_3$  a generic linear combination of the polynomials  $s_1 \circ \tau_g$  and  $s_2 \circ \tau_g$ , for  $g \in \Sigma_2$ .

#### References

- <span id="page-43-2"></span><span id="page-43-0"></span>[1] N. Gouillon, Un lemme de zéros, Comptes Rendus Acad. Sci. Paris, Ser. I, 335 (2002), 167-170.
- <span id="page-43-1"></span>[2] D. W. Masser, On polynomials and exponential polynomials in several variables, Invent. Math. 63 (1981), 81–95.
- [3] P. Philippon, Lemmes de zéros dans les groupes algébriques commutatifs, Bull. Soc. Math. France, 114 (1987), 355–383. Errata et addenda, id., 115 (1987), 397–398.

Maurice Mignotte, Université Louis Pasteur, U. F. R. de mathématiques, 7, rue René Descartes, 67084 Strasbourg Cedex, France

 $Email\ address: {\tt mignotte@math.unistra.fr}$ 

PAUL VOUTIER, LONDON, UK

 $Email\ address:$  paul.voutier@gmail.com

MICHEL LAURENT, AIX-MARSEILLE UNIVERSITÉ, INSTITUT DE MATHÉMATIQUES DE MARSEILLE, 163 AVENUE DE LUMINY, CASE 907, 13288 MARSEILLE CÉDEX 9, FRANCE

Email address: michel-julien.laurent@univ-amu.fr