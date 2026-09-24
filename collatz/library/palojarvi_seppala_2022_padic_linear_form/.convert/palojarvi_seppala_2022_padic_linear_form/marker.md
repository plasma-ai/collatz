# A p-adic lower bound for a linear form in logarithms

Neea Palojärvi∗1 and Louna Seppälä∗2

1,2Department of Mathematics and Statistics, University of Helsinki, P.O. Box 68, 00014 Helsinki

<sup>1</sup>neea.palojarvi@helsinki.fi 2 louna.seppala@helsinki.fi

#### Abstract

Linear forms in logarithms have an important role in the theory of Diophantine equations. In this article, we prove explicit p-adic lower bounds for linear forms in p-adic logarithms of rational numbers using Padé approximations of the second kind.

Keywords: p-adic, logarithm, linear form, lower bound, explicit estimate

MSC2020: 11J61

## 1 Introduction

When certain numbers are linearly independent, it is of interest to study how small their linear combination can be. Lower bounds for linear forms are closely tied to measures of irrationality and transcendence which are an essential part of transcendental number theory. Baker's famous work [\[2](#page-25-0)[–4\]](#page-25-1) in generalising the Gel'fond-Schneider theorem started an entire branch of number theory concentrating on linear forms in logarithms. An important application of these is found in the theory of Diophantine equations, where linear forms in logarithms can be used to find bounds for the possible solutions (see, e.g., [\[6–](#page-26-0)[8,](#page-26-1) [10\]](#page-26-2).)

The p-adic theory of logarithmic forms has also been developed regularly. In 1935, Mahler [\[14\]](#page-26-3) established the p-adic analogue of the Gel'fond-Schneider theorem. Gel'fond [\[10\]](#page-26-2) proved a quantitative estimate for linear forms in two p-adic logarithms, later refined by Schinzel [\[18\]](#page-26-4). Several researchers have made advances in estimates for linear forms in an arbitrary number of p-adic logarithms; see, e.g., [\[5,](#page-26-5)[6,](#page-26-0)[9,](#page-26-6)[13,](#page-26-7)[21–](#page-26-8)[26\]](#page-27-0). Some of the results are even explicit: In a series of papers, Yu [\[21–](#page-26-8)[26\]](#page-27-0) proved lower bounds for p-adic linear forms in logarithms in an algebraic number field. Further, Väänänen and Xu [\[20\]](#page-26-9) proved lower bounds for linear forms in G-functions, including logarithms, in certain rational points in the p-adic case.

<sup>∗</sup>The work of both authors was supported by The Emil Aaltonen Foundation.

In this article, we derive an explicit lower bound for the p-adic absolute value of a linear form in p-adic logarithms of given rational numbers by using Padé approximations. Our results are of type

<span id="page-1-1"></span>
$$\left|\Lambda_p\right|_p > cH^{-\omega},\tag{1}$$

where Λ<sup>p</sup> is a linear form in p-adic logarithms, H is the largest absolute value of the coefficients of the linear form, c is a positive constant which does not depend on H, and ω is an exponent which may depend on H. In some sense we present a p-adic analogue to the work of Rhin and Toffin [\[16\]](#page-26-10), where they study logarithms of algebraic numbers in the Archimedean case. Our work can also be seen as a continuation of the work by Heimonen, Matala-aho and Väänänen [\[12\]](#page-26-11) where they proved effective results for linear forms containing one logarithm.

As, for example, Flicker mentions [\[11,](#page-26-12) p. 397], the best possible exponent for H is of the form −m − 1 − ε, where m + 1 is the number of terms in the linear form Λ<sup>p</sup> and ε is an arbitrarily small real number when H is large enough. We obtain this result in some of the cases (see Corollary [2.3](#page-3-0) and Theorem [2.10\)](#page-4-0) even though the exponents may not always be the best possible.

Compared to Väänänen and Xu [\[20,](#page-26-9) Corollary 2], our results do not depend on that many different terms. Also, in order to apply our results, there is no need to know the functions' representations as G-functions or their system of linear differential equations as they are needed in order to apply Väänänen and Xu's result. The detailed formulation of Väänänen and Xu's Corollary 2 and some more precise comparison can be found in Appendix [A.1.](#page-28-0)

In his work (see e.g. [\[26\]](#page-27-0)), Yu considered more general cases and hence the bounds proved by Yu are considerably smaller in the case of rational numbers compared to our results. See Appendix [A.2](#page-29-0) for more details.

We approach the problem as follows: In Section [2,](#page-1-0) the results are described in a more detailed way. Section [3](#page-5-0) contains the general idea of the proofs. Sections [4](#page-6-0) to [7](#page-12-0) are devoted to some preliminary results which are used in Section [8](#page-15-0) to prove the main theorems. At the end of the paper, in Section [9,](#page-23-0) we give some examples of the results.

## <span id="page-1-0"></span>2 Results

In this section we formulate the main results. First of all a few definitions are needed: Fix a prime number p. The logarithm series

$$\log(1+t) = \sum_{n=0}^{\infty} \frac{(-1)^n}{n+1} t^{n+1}$$

converges p-adically when |t|<sup>p</sup> < 1. The boldface log(x) is used to denote the p-adic logarithm, whereas non-bolded logarithms are usual real valued logarithms with base e.

Let α1, . . . , α<sup>m</sup> be rational numbers and λ0, λ1, . . . , λ<sup>m</sup> be integers. We denote

$$\Lambda_p := \lambda_0 + \lambda_1 \log(1 + \alpha_1) + \ldots + \lambda_m \log(1 + \alpha_m)$$

and

$$M \coloneqq \max_{1 \le i \le m} |\alpha_i|, \quad \alpha \coloneqq \max_{1 \le i \le m} |\alpha_i|_p, \quad \text{and} \quad H \coloneqq \max_{0 \le i \le m} |\lambda_i|.$$

Throughout the article, we assume  $\alpha < 1$  and thus  $M \neq 1$ . Furthermore, let Q > 0 be an integer such that  $Q\alpha_i \in \mathbb{Z}$  for all i = 1, 2, ..., m. Denote also

<span id="page-2-5"></span>
$$f(m, M, Q, \alpha) := 2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-m-1}.$$
 (2)

#### <span id="page-2-3"></span>2.1 Case M > 1

In this section, we describe the results for the case M > 1. Denote

$$R_1(m, M, Q, \alpha) = 1.03883m + m \log Q + \log(m+1) + (m-1) \log 2 + (m+1) \log M - \log(M-1) + \log(m+2) + \log \alpha - \log \log f(m, M, Q, \alpha), \quad (3)$$

$$c_1(m,M,Q,\alpha) = \frac{M-1}{6^m(m+1)e^{2.07766m}Q^{2m}M^{2m+1}} \cdot e^{\left(\frac{(m+1)\log\alpha}{\log f(m,M,Q,\alpha)}+1\right)(R_1(m,M,Q,\alpha)+1)},$$

and

$$\omega_1(m, M, Q, \alpha, H) = \left( -\frac{(m+1)\log \alpha}{\log f(m, M, Q, \alpha)} - 1 \right) \cdot \left( 1 + \frac{\log (\log H + R_1(m, M, Q, \alpha))}{\log H} \right) + 1.$$

<span id="page-2-0"></span>Using this notation, the first main result is stated as follows:

**Theorem 2.1.** Let  $m \ge 1$ . Let  $\lambda_0, \lambda_1, \ldots, \lambda_m \in \mathbb{Z}$  and  $\alpha_1, \ldots, \alpha_m \in \mathbb{Q}$  be given numbers such that  $\lambda_i \ne 0$  for some i and the numbers  $\alpha_i$  are pairwise distinct and non-zero. Assume also that M > 1,  $\alpha < 1$ , H > 1,

<span id="page-2-4"></span><span id="page-2-2"></span>
$$f(m, M, Q, \alpha) > 1 \tag{4}$$

and

<span id="page-2-1"></span>
$$-\frac{1}{e^{R_1(m,M,Q,\alpha)}H} = \frac{-\log f(m,M,Q,\alpha)}{2^{m-1}e^{1.03883m}Q^mH \cdot \frac{M^{m+1}}{M-1} \cdot (m+1)(m+2)\alpha} \ge -\frac{1}{e}.$$
 (5)

Then

$$|\Lambda_p|_p > c_1(m, M, Q, \alpha) H^{-\omega_1(m, M, Q, \alpha, H)}$$

We would like to give a more concrete idea of how the exponent in Theorem 2.1 looks like when the number H is large enough. Hence, in the next corollaries we provide some results which follow from Theorem 2.1 and may describe the result better but are not as sharp as Theorem 2.1. The first of these corollaries emphasizes that the exponent of H in Theorem 2.1 essentially consists of a term which does not depend on H plus a term of size  $\log \log H/\log H$  when  $H \to \infty$ :

<span id="page-2-6"></span>Corollary 2.2. Assume that the conditions of Theorem 2.1 hold, and also that

$$H \ge \max\left\{3, e^{R_1(m, M, Q, \alpha)}\right\}.$$

Then

$$|\Lambda_p|_n > c_1(m, M, Q, \alpha) H^{\frac{(m+1)\log\alpha}{f(m,M,Q,\alpha)} + 11.633 \cdot \left(1 + \frac{(m+1)\log\alpha}{f(m,M,Q,\alpha)}\right) \frac{\log\log H}{\log H}}$$

For any real number  $\varepsilon$ , we have  $|\Lambda_p|_p \gg H^{-1-m-\varepsilon}$ , and, as mentioned in the Introduction, this is the best possible exponent for H. The next corollary shows that our Theorem 2.1 leads to this estimate in some cases.

<span id="page-3-0"></span>Corollary 2.3. Let  $\varepsilon \in (0,3]$  be a real number. Assume that the numbers m,  $\lambda_i$   $(i=0,1,\ldots,m), \ \alpha_j \ (j=0,1,\ldots,m), \ M, \ Q, \ \alpha \ and \ H \ satisfy \ all \ of \ the \ conditions in Theorem 2.1. Suppose also that$ 

<span id="page-3-1"></span>
$$\frac{(m+1)\log\alpha}{\log f(m,M,Q,\alpha)} \ge -m - 1 - \frac{\varepsilon}{3} \tag{6}$$

and

<span id="page-3-5"></span>
$$H \ge \max \left\{ \left( c_1(m, M, Q, \alpha) \right)^{-3/\varepsilon}, \frac{1}{2} e^{-(3m/\varepsilon + 1)W_{-1}\left(-2^{-\varepsilon/(3m+\varepsilon)}\frac{\varepsilon}{3m+\varepsilon}\right)} \right\}.$$
 (7)

Then

$$|\Lambda_p|_p > H^{-m-1-\varepsilon}.$$

Remark 2.4. The assumption  $\varepsilon \leq 3$  is not necessary in Corollary 2.3; it is included only to relax the assumptions for the number H.

<span id="page-3-2"></span>Remark 2.5. We note that the conditions of Corollary 2.3 can be satisfied:

First of all, if  $\alpha$  is small enough, the terms  $\varepsilon$  and m do not change and the term Q is bounded. Then the expression  $1/f(m,M,Q,\alpha)$  is essentially of the form  $c\alpha$ , where c is a constant. Since we also have

$$\lim_{x \to 0} \frac{(m+1)\log(x)}{\log(cx)} = (m+1)$$

for all constants c > 0, condition (6) is satisfied when  $\alpha$  is small enough.

After finding an  $\alpha$  small enough, we also know the terms  $\varepsilon, m, M$  and Q. Hence we can find a number H large enough, and all of the conditions in Corollary 2.3 are satisfied. This is illustrated in Example 9.1.

Theorem 2.1 and Corollary 2.3 are quite long and may be a little bit difficult to interpret, so we also mention the following corollary giving a shorter but not that sharp result:

<span id="page-3-3"></span>Corollary 2.6. Let m,  $\lambda_0, \lambda_1, \ldots, \lambda_m$ ,  $\alpha_1, \ldots, \alpha_m$ , M, and  $\alpha$  be defined as in Theorem 2.1. Further, assume that condition (5) holds,

<span id="page-3-4"></span>
$$\log f(m, M, Q, \alpha) \ge 1 \tag{8}$$

and

$$\log H \ge \max \{1.03883m, (m+1)\log M, \log(m+2), m\log Q\}.$$

Then

$$|\Lambda_p|_p > \frac{M-1}{6^m(m+1)e^{2.07766m}Q^{2m}M^{2m+1}}H^{-1-14\log 2-14m\log(3e^{1.03883}QM)}.$$

Remark 2.7. Using similar reasoning as in Remark 2.5, it can be seen that the case in Corollary 2.6 is possible.

#### <span id="page-4-3"></span>2.2 Case M < 1

In this section, we describe our results for the case M < 1. Since a similar type of result as in Theorem 2.1, where we do not have additional conditions for the number H or for the term  $f(m, M, Q, \alpha)$ , would be quite long in this case, we do not present it. Instead, we formulate analogous results to Corollaries 2.3 and 2.6. A result similar to Theorem 2.1 can be obtained from the proof of Theorem 2.8, and this is left to the interested reader.

For M < 1, we write

$$c_2(m, M, Q, \alpha) := \left(26m(m+1)\left(6Q^2e^{2.07766}\right)^m e^{\frac{5\log\left(2.3^mQ^me^{1.03883m}\right)}{\log f(m, M, Q, \alpha)}}\right)^{-1}$$

and

$$\omega_2(m, M, Q, \alpha, H) := 1 + \frac{\log \log H}{\log H} + \frac{11 \log (2 \cdot 3^m Q^m e^{1.03883m})}{\log f(m, M, Q, \alpha)}.$$

<span id="page-4-1"></span>The following result is similar to Corollary 2.6:

**Theorem 2.8.** Let  $m \geq 1$ . Let  $\lambda_0, \lambda_1, \ldots, \lambda_m \in \mathbb{Z}$  and  $\alpha_1, \ldots, \alpha_m \in \mathbb{Q}$  be given numbers such that  $\lambda_i \neq 0$  for some i and the numbers  $\alpha_i$  are pairwise distinct and non-zero. Assume also that M < 1,  $\alpha < 1$ , condition (8) holds,

<span id="page-4-2"></span>
$$\frac{\log^2 f(m, M, Q, \alpha)}{2^m e^{1.03883m} Q^m H m(m+1)(m+2)\alpha} \le \frac{4}{e^2},\tag{9}$$

and

<span id="page-4-4"></span>
$$\log H > \max \left\{ \left( \frac{m}{2} + 1 \right) \log 2, 0.519415m, \frac{m}{2} \log Q, \log(m+2), e \right\}. \tag{10}$$

Then

$$|\Lambda_p|_p > c_2(m, M, Q, \alpha)H^{-\omega_2(m, M, Q, \alpha, H)}$$

Remark 2.9. Using same kind of reasoning as in the proofs of Corollary 2.3 and Theorem 2.10 and noting that the case is possible as in Remark 2.5, we see that the previous result is of size  $H^{-11m-1-\varepsilon}$  when H is large and  $\alpha$  small enough. The extra coefficient 11 comes from simplification of the results. As we shall see in the next theorem, it can be removed.

Next we formulate the result in the form where the exponent of H is of the best possible form  $m+1+\varepsilon$ . For that, we denote

$$R_2(m, Q, \alpha) := \left(\frac{m}{2} + 1\right) \log 2 + 0.519415m + \frac{m}{2} \log Q + \frac{1}{2} (\log m + \log(m+1) + \log(m+2) + \log \alpha).$$

<span id="page-4-0"></span>**Theorem 2.10.** Let  $\varepsilon \in (0,3]$  be a real number. Assume that the numbers m,  $\lambda_i$   $(i=0,1,\ldots,m)$ ,  $\alpha_j$   $(j=0,1,\ldots,m)$ ,  $M,Q,\alpha$ , and H satisfy the conditions given in Theorem 2.8, including condition (9). In addition, suppose that

<span id="page-4-5"></span>
$$\frac{\log(M^m \alpha^{m+1})}{\log f(m, M, Q, \alpha)} \ge -m - 1 - \frac{\varepsilon}{3},\tag{11}$$

<span id="page-5-1"></span>
$$H \ge \left(2^{m+4+2R_2(m,Q,\alpha)} \cdot 9^{R_2(m,Q,\alpha)+1} \left(e^{1.03883}Q\right)^{(2R_2(m,Q,\alpha)+3)m} m(m+1)\right)^{3/\varepsilon}, \tag{12}$$

and

<span id="page-5-2"></span>
$$H \ge e^{-\frac{6(m+1+\varepsilon/3)}{\varepsilon}W_{-1}\left(-\frac{\varepsilon}{6(m+1+\varepsilon/3)}\right)}.$$
 (13)

Then

$$|\Lambda_p|_p > H^{-m-1-\varepsilon}$$
.

Remark 2.11. Similarly as in the case of Corollary 2.3, the assumption  $\varepsilon \leq 3$  is not necessary.

## <span id="page-5-0"></span>3 Overview of the proofs

Before going to the actual proofs, let us look at the general idea behind them. The key concepts are Padé approximations for the individual functions and the p-adic product formula. This method is familiar from earlier works in this area (see, e.g., [12, 20]), but since the general idea is rarely explained, we took the opportunity to do so here.

Our target is to bound  $|\Lambda_p|_p$  from below. First, we derive Padé approximations for the terms  $\log(1 + \alpha_j)$ ; this is done in Section 4. For  $k, \mu, j \in \mathbb{Z}$ ,  $0 \le \mu \le m$ , and  $j \in [1, m]$ , we get

$$B_{k,\mu,0}(t) \cdot \log(1 + \alpha_j t) - B_{k,\mu,j}(t) = S_{k,\mu,j}(t),$$

where  $B_{k,\mu,0}(t)$ ,  $B_{k,\mu,j}(t)$ , and  $S_{k,\mu,j}(t)$  are certain series such that the numbers  $Q^{mk+m}B_{k,\mu,0}(1)$  and  $Q^{mk+m}B_{k,\mu,0}(1)$  are integers. The idea is to write the expression  $\Lambda_p$  using the previous functions and then estimate these functions. The estimates for the terms  $B_{k,\mu,0}(1)$ ,  $B_{k,\mu,j}(1)$ , and  $S_{k,\mu,j}(1)$  are derived in Section 6. The general idea how these estimates are used is described below and done in detail in Section 8.

We can write

$$Q^{mk+m}B_{k,\mu,0}(1)\Lambda_p = \sum_{j=0}^m \lambda_j Q^{mk+m}B_{k,\mu,j}(1) - \sum_{j=1}^m \lambda_j Q^{mk+m}S_{k,\mu,j}(1)$$
$$:= T(k,\mu) - \sum_{j=1}^m \lambda_j Q^{mk+m}S_{k,\mu,j}(1),$$

where we have multiplied by  $Q^{mk+m}$  to obtain integers. According to the previous paragraph,  $T(k,\mu) \in \mathbb{Z}$ , and in Section 5 we show that for every k there exists a  $\mu$  such that  $T(k,\mu) \neq 0$ . We would like to find a lower bound for the p-adic absolute value of the term  $Q^{mk+m}B_{k,\mu,0}(1)\Lambda_p$ , and continue by showing that  $|T(k,\mu)|_p = |Q^{mk+m}B_{k,\mu,0}(1)\Lambda|_p$ . Then it is sufficient to estimate the term  $T(k,\mu)$ .

We make the assumption that

$$|B_{k,\mu,0}(1)\Lambda_p|_p \le |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p.$$

This implies  $|T(k,\mu)|_p \leq |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$ . Then, using the product formula and the estimates for the terms  $B_{k,\mu,j}(1)$  and  $S_{k,\mu,j}(1)$  proved in Section 6, we

get

$$1 = |T(k,\mu)| \prod_{q \in \mathbb{P}} |T(k,\mu)|_{q}$$

$$\leq |T(k,\mu)||T(k,\mu)|_{p}$$

$$\leq Q^{mk+m} |\lambda_{0}B_{k,\mu,0}(1) + \ldots + \lambda_{m}B_{k,\mu,m}(1)| \cdot |\lambda_{1}S_{k,\mu,1}(1) + \ldots + \lambda_{m}S_{k,\mu,m}(1)|_{p}$$

$$\leq Q^{mk+m} \left(\sum_{i=0}^{m} |\lambda_{i}|\right) \max_{0 \leq j \leq m} \{|B_{k,\mu,j}(1)|\} \cdot \max_{1 \leq j \leq m} \{|S_{k,\mu,j}(1)|_{p}\}.$$

$$\leq \ldots$$

$$< 1$$

when k is large enough, which is a contradiction. Therefore we must have

$$|B_{k,\mu,0}(1)\Lambda_p|_p > |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$$

for big k, from which it follows that  $|T(k,\mu)|_p = |Q^{mk+m}B_{k,\mu,0}(1)\Lambda|_p$ . So we get

$$1 \le |T(k,\mu)||T(k,\mu)|_p = |T(k,\mu)||Q^{mk+m}B_{k,\mu,0}(1)\Lambda_p|_p \le |T(k,\mu)||\Lambda_p|_p.$$

This gives a lower bound for  $|\Lambda_p|_p$  when we just bound the term  $|T(k,\mu)|$ .

A detailed proof for the previous contradiction is done in Section 7, and the proofs for the main results can be found in Section 8.

## <span id="page-6-0"></span>4 Padé approximations

First, we mention a useful lemma which is needed later. Let  $m, k \in \mathbb{Z}_{\geq 1}$ . For  $i = 0, \ldots, mk$ , we define

$$\sigma_i = \sigma_i(k, \overline{\alpha}) := (-1)^i \sum_{i_1 + \dots + i_m = i} {k \choose i_1} \cdots {k \choose i_m} \cdot \alpha_1^{k - i_1} \cdots \alpha_m^{k - i_m}.$$

<span id="page-6-1"></span>**Lemma 4.1.** [19, Lemma 4.1, estimate (15)] For  $\sigma_i$  defined as above, we have

$$\sum_{i=0}^{mk} |\sigma_i| t^i \le \prod_{j=1}^m (|\alpha_j| + t)^k.$$

Now we derive the Padé approximations. The following proof is similar to that of [15, Theorem 2.2].

**Lemma 4.2.** Let  $m, k \in \mathbb{Z}_{\geq 1}$  and  $\mu \in \{0, 1, ..., m\}$ . Set

$$A_{k,\mu,0}(z) := (-1)^{mk} \sum_{i=0}^{mk} {i+k+\mu \choose k} \sigma_i(k,\overline{\alpha}) z^{mk-i}.$$

Then there exist polynomials  $A_{k,\mu,j}(z)$  and remainders  $R_{k,\mu,j}(z)$ , where  $j=1,\ldots,m$ , defined as

<span id="page-7-1"></span>
$$A_{k,\mu,j}(z) := \sum_{N=0}^{mk+\mu-1} \sum_{i=mk-\min\{N,mk\}}^{mk} (-1)^{mk} {i+k+\mu \choose k} \frac{\sigma_i(k,\overline{\alpha}) \, \alpha_j^{N-mk+i}}{N-mk+i+1} z^N$$
 (14)

and

<span id="page-7-2"></span>
$$R_{k,\mu,j}(z) := \sum_{N=mk+k+\mu}^{\infty} \sum_{i=0}^{mk} (-1)^{mk} {i+k+\mu \choose k} \frac{\sigma_i(k,\overline{\alpha}) \, \alpha_j^{N-mk+i}}{N-mk+i+1} z^N, \tag{15}$$

for which we have

<span id="page-7-0"></span>
$$A_{k,\mu,0}(z) \cdot \frac{\log(1 - \alpha_j z)}{-\alpha_j z} - A_{k,\mu,j}(z) = R_{k,\mu,j}(z)$$
(16)

with

<span id="page-7-3"></span>
$$\begin{cases}
\deg A_{k,\mu,0}(z) = mk; \\
\deg A_{k,\mu,j}(z) \le mk + \mu - 1; \\
\operatorname{ord}_{t=0} R_{k,\mu,j}(z) \ge mk + k + \mu.
\end{cases}$$
(17)

*Proof.* Let us prove the claim by considering the first term on the left-hand side of (16). We have

$$\frac{\log(1-\alpha_j z)}{-\alpha_j z} = \sum_{n=0}^{\infty} \frac{(\alpha_j z)^n}{n+1}.$$

Let us write  $A_{k,\mu,0}(z) = (-1)^{mk} \sum_{h=0}^{mk} {mk-h+k+\mu \choose k} \sigma_{mk-h}(k,\overline{\alpha}) z^h$ . Then

$$A_{k,\mu,0}(z) \cdot \frac{\log(1 - \alpha_j z)}{-\alpha_j z} = \sum_{N=0}^{\infty} r_{N,j} z^N,$$

where

$$r_{N,j} = \sum_{n+h=N} (-1)^{mk} \binom{mk - h + k + \mu}{k} \frac{\sigma_{mk-h}(k, \overline{\alpha}) \alpha_j^n}{n+1}$$

$$= \sum_{h=0}^{\min\{N, mk\}} (-1)^{mk} \binom{mk - h + k + \mu}{k} \frac{\sigma_{mk-h}(k, \overline{\alpha}) \alpha_j^{N-h}}{N - h + 1}$$

$$= \sum_{i=mk-\min\{N, mk\}}^{mk} (-1)^{mk} \binom{i + k + \mu}{k} \frac{\sigma_i(k, \overline{\alpha}) \alpha_j^{N-mk+i}}{N - mk + i + 1}.$$

These give expressions (14) and (15).

To fulfil (17), we need to show that  $r_{N,j} = 0$  when  $mk + \mu \le N \le mk + \mu + k - 1$ . So let  $N = mk + \mu + a$ , where  $0 \le a \le k - 1$ . Then the expression

$$\binom{i+k+\mu}{k} \cdot \frac{1}{N+i-mk+1} = \frac{(i+\mu+k)!}{k!(i+\mu)!} \cdot \frac{1}{i+\mu+a+1}$$

$$= \frac{(i+\mu+k)(i+\mu+a+1)}{k!(i+\mu+a+1)}$$

$$=: P(i)$$

is a polynomial in i of degree k-1. From the properties of the coefficients  $\sigma_i$  it follows that  $\sum_{i=0}^{mk} P(i) \cdot \alpha_j^i \cdot \sigma_i(k, \overline{\alpha}) = 0$  (see [15, Lemma 2.1] or [19, Lemma 4.1]). Now we have  $r_{N,j} = 0$  when  $mk + \mu \leq N \leq mk + \mu + k - 1$ , and the proof is done.

Let us finally multiply both sides of equation (16) by  $d_{mk+\mu}$  to ensure that the numerator polynomials  $A_{k,\mu,j}(z)$  have integer coefficients too. Denote

<span id="page-8-2"></span>
$$B_{k,\mu,0}(t) := d_{mk+\mu} A_{k,\mu,0}(-t), \tag{18}$$

<span id="page-8-3"></span>
$$B_{k,\mu,j}(t) := d_{mk+\mu}\alpha_j t A_{k,\mu,j}(-t), \tag{19}$$

and

<span id="page-8-4"></span>
$$S_{k,\mu,j}(t) := d_{mk+\mu}\alpha_j t R_{k,\mu,j}(-t). \tag{20}$$

Then our approximation functions become

$$B_{k,\mu,0}(t) \cdot \log(1 + \alpha_j t) - B_{k,\mu,j}(t) = S_{k,\mu,j}(t).$$

## <span id="page-8-0"></span>5 Existence of the term $T(k, \mu) \neq 0$

In this section we establish the important detail that for each positive integer k there is a number  $\mu \in [0, m]$  such that  $T(k, \mu) \neq 0$ .

Recall that the function  $T(k, \mu)$  is a linear combination of the terms  $B_{k,0,j}(1)$ , where  $j = 0, 1, \ldots, m$ . The idea is that if a determinant of a matrix whose (j+1)th row consists of the terms  $B_{k,j,0}(1), B_{k,j,1}(1), \ldots, B_{k,j,m}(1)$  is non-zero, then all of the rows cannot be zero.

<span id="page-8-1"></span>First we compute the determinant. From the work of Rhin and Toffin [16], we get the following lemma:

**Lemma 5.1.** [16, Proposition, p. 290] Let

$$\Delta(t) := \begin{vmatrix} B_{k,0,0}(t) & B_{k,0,1}(t) & \cdots & B_{k,0,m}(t) \\ B_{k,1,0}(t) & B_{k,1,1}(t) & \cdots & B_{k,1,m}(t) \\ \vdots & \vdots & \ddots & \vdots \\ B_{k,m,0}(t) & B_{k,m,1}(t) & \cdots & B_{k,m,m}(t) \end{vmatrix}.$$

Then

$$\Delta(t) = \pm \frac{(k!)^m}{(mk+m)!} \left( t^{\frac{m(m+1)}{2}} \alpha_1 \alpha_2 \cdots \alpha_m \prod_{1 \le i < j \le m} (\alpha_i - \alpha_j) \right)^{2k+1}.$$

<span id="page-8-5"></span>Using the previous formula for the determinant, the needed result follows:

**Lemma 5.2.** Let us assume that the numbers  $\alpha_i$  are non-zero and pairwise distinct. For every k, there is  $\mu \in \{0, 1, ..., m\}$  such that

$$\lambda_0 B_{k,\mu,0}(1) + \lambda_1 B_{k,\mu,1}(1) + \ldots + \lambda_m B_{k,\mu,m}(1) \neq 0.$$

Indeed, for every positive integer k there must be a number  $\mu$  such that  $T(k,\mu) \neq 0$ .

Proof. We see from Lemma 5.1 that  $\Delta(t)$  is non-zero for a non-zero t when the numbers  $\alpha_j$  are non-zero and pairwise different. In particular, the matrix defining  $\Delta(1)$  is invertible, and since the coefficient vector  $(\lambda_0, \lambda_1, \ldots, \lambda_m)$  is not the zero vector, one must have  $\lambda_0 B_{k,\mu,0}(1) + \lambda_1 B_{k,\mu,1}(1) + \ldots + \lambda_m B_{k,\mu,m}(1) \neq 0$  for some  $\mu \in \{0, 1, \ldots, m\}$ . By the definition of the term  $T(k,\mu)$ , this also implies that for every number k, there is a number  $\mu$  such that  $T(k,\mu) \neq 0$ 

### <span id="page-9-0"></span>6 Estimates for the polynomials and the remainders

To prove a lower bound for the linear form in logarithms  $\Lambda_p$  in Section 8, we need to have

$$|B_{k,\mu,0}(1)\Lambda_p|_p > |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$$

for k large enough. This is shown via contradiction, and for that, we need upper bounds for the terms  $B_{k,\mu,0}(1)$ ,  $B_{k,\mu,j}(1)$ , and  $S_{k,\mu,j}(1)$ , where  $j=1,\ldots,m$ . They are derived below.

<span id="page-9-1"></span>**Lemma 6.1.** Let  $\alpha_1, \alpha_2, \ldots, \alpha_m$  be real numbers and let  $\mu \in [0, m]$ ,  $j \in [1, m]$ , and k > 0 be integers. Then

$$|B_{k,\mu,0}(1)| \le 2^{k+m-1} \cdot 3^{mk} d_{mk+m} \cdot \begin{cases} 1 & \text{if } M < 1; \\ M^{mk} & \text{if } M > 1. \end{cases}$$

*Proof.* According to to definition (18) of the term  $B_{k,\mu,0}(1)$ , we have

$$|B_{k,\mu,0}(1)| = d_{mk+\mu} |A_{k,\mu,0}(-1)| \le d_{mk+\mu} \sum_{i=0}^{mk} {i+k+\mu \choose k} |\sigma_i(k,\overline{\alpha})|.$$

Let us first estimate the term  $\binom{i+k+\mu}{k}$ . Keeping in mind that  $\sum_{h=0}^{n} \binom{n}{h} = 2^n$  and  $\binom{n}{h} = \binom{n}{n-h}$ , we can write

$$\binom{i+k+\mu}{k} \le 2^{i+k+\mu-1}$$

if  $i+k+\mu \neq 2k$ , since the sum  $\sum_{h=0}^{n} \binom{n}{h}$  can be divided into two parts and the term  $\binom{i+k+\mu}{k}$  is in the part which is at most as large as the other one. Further, since  $\binom{2k}{k} \leq 2\binom{2k}{k-1}$ , we can estimate

$$2\binom{i+k+\mu}{k} = 2^{i+k+\mu} - \sum_{\substack{h=0\\h\neq k-1,k,k+1}}^{i+k+\mu} \binom{i+k+\mu}{h} \le 2^{i+k+\mu},$$

and thus the wanted estimate holds also when  $i + k + \mu = 2k$ .

We have obtained

$$|B_{k,\mu,0}(1)| \le 2^{k+\mu-1} d_{mk+\mu} \sum_{i=0}^{mk} 2^i |\sigma_i(k,\overline{\alpha})|.$$

By Lemma 4.1, the right-hand side is

$$\leq 2^{k+\mu-1} d_{mk+\mu} \prod_{i=1}^{m} (|\alpha_i| + 2)^k \leq 2^{k+\mu-1} d_{mk+\mu} \prod_{i=1}^{m} (M+2)^k.$$

The claim follows from the estimates M+2<3 for M<1 and  $M+2\leq 3M$  for M>1, and the fact  $\mu\leq m$ .

<span id="page-10-1"></span>We are ready with the term  $B_{k,\mu,0}(1)$  and move on to estimate the term  $B_{k,\mu,j}(1)$  for  $j \in \{1,\ldots,m\}$ .

**Lemma 6.2.** Assume  $k \geq 1$ ,  $\mu \in [0, m]$ , and  $j \in [1, m]$  are integers. We have

$$|B_{k,\mu,j}(1)| \le 2^{k+m-1} \cdot 3^{mk} d_{mk+m} \cdot \frac{M^{mk+m+1} - M}{M-1},$$

keeping in mind that  $M \neq 1$ .

*Proof.* This proof is quite similar to the proof of Lemma 6.1: First we use the definition of the term  $B_{k,\mu,j}(1)$ , then estimate a certain binomial coefficient and the term  $\sigma_i$  to establish the claim.

By definition (19) of the term  $B_{k,\mu,j}(1)$ , we have

<span id="page-10-0"></span>
$$|B_{k,\mu,j}(1)| = \left| \alpha_{j} d_{mk+\mu} \sum_{N=0}^{mk+\mu-1} r_{N,j} (-1)^{N} \right|$$

$$\leq |\alpha_{j} d_{mk+\mu}| \sum_{N=0}^{mk+\mu-1} \sum_{i=mk-\min\{N,mk\}}^{mk} {i+k+\mu \choose k} \cdot \frac{|\sigma_{i}(k,\overline{\alpha})| |\alpha_{j}^{N-mk+i}|}{|N-mk+i+1|}.$$
(21)

As was mentioned in the proof of Lemma 6.1, it holds

$$\binom{i+k+\mu}{k} \le 2^{i+k+\mu-1}.$$

Further, since  $N - mk + i \ge 0$ , the right-hand side of (21) is

$$\leq 2^{k+\mu-1} M d_{mk+\mu} \sum_{N=0}^{mk+\mu-1} M^{N-mk} \sum_{i=0}^{mk} |\sigma_i(k, \overline{\alpha})| (2M)^i.$$

By Lemma 4.1, this can be further estimated as

$$\leq 2^{k+\mu-1} M d_{mk+\mu} \sum_{N=0}^{mk+\mu-1} M^{N-mk} \prod_{i=0}^{m} (|\alpha_i| + 2M)^k$$
  
$$\leq 2^{k+\mu-1} \cdot 3^{mk} M d_{mk+\mu} \sum_{N=0}^{mk+\mu-1} M^N.$$

Recall that  $M \neq 1$  since  $\alpha < 1$ . As

$$\sum_{N=0}^{mk+\mu-1} M^N = \frac{M^{mk+\mu} - 1}{M-1}$$

and  $\mu \leq m$ , the claim follows.

<span id="page-11-0"></span>**Lemma 6.3.** Assume  $k \geq 1$ ,  $\mu \in [0, m]$ , and  $j \in [1, m]$  are integers. We have

$$|S_{k,\mu,j}(1)|_p \le (mk+k+1) \alpha^{mk+k+1}$$
.

*Proof.* We use representation (20). First we note that for all integers  $i \in [mk - \min\{N, mk\}, mk]$ , we have

$$\begin{aligned} \left| \sigma_{i} \left( k, \overline{\alpha} \right) \right|_{p} &= \left| (-1)^{i} \sum_{i_{1} + \dots + i_{m} = i} \binom{k}{i_{1}} \cdots \binom{k}{i_{m}} \cdot \alpha_{1}^{k - i_{1}} \cdots \alpha_{m}^{k - i_{m}} \right|_{p} \\ &\leq \max_{i_{1} + \dots + i_{m} = i} \left| \binom{k}{i_{1}} \cdots \binom{k}{i_{m}} \cdot \alpha_{1}^{k - i_{1}} \cdots \alpha_{m}^{k - i_{m}} \right|_{p} \\ &\leq \alpha^{mk - i} \end{aligned}$$

and

$$\frac{1}{|N - mk + i + 1|_p} \le p^{\log_p(N - mk + i + 1)} \le N - mk + i + 1.$$

Using the previous estimates,

$$|S_{k,\mu,j}(1)|_{p} = \left| d_{mk+\mu} \alpha_{j} \sum_{N=mk+k+\mu}^{\infty} r_{N,j} (-1)^{N} \right|_{p}$$

$$\leq |\alpha_{j}|_{p} \max_{N \geq mk+k+\mu} |r_{N,j}|_{p}$$

$$= |\alpha_{j}|_{p} \max_{N \geq mk+k+\mu} \left| \sum_{i=0}^{mk} (-1)^{mk} \binom{i+k+\mu}{k} \frac{\sigma_{i} (k, \overline{\alpha}) \alpha_{j}^{N-mk+i}}{N-mk+i+1} \right|_{p}$$

$$\leq |\alpha_{j}|_{p} \max_{N \geq mk+k+\mu} \left\{ \max_{0 \leq i \leq mk} \left| \binom{i+k+\mu}{k} \frac{\sigma_{i} (k, \overline{\alpha}) \alpha_{j}^{N-mk+i}}{N-mk+i+1} \right|_{p} \right\}$$

$$\leq |\alpha_{j}|_{p} \max_{N \geq mk+k+\mu} \left\{ \max_{0 \leq i \leq mk} \left\{ (N-mk+i+1) \alpha^{mk-i} \cdot \alpha^{N-mk+i} \right\} \right\}$$

$$\leq \alpha \max_{N \geq mk+k+\mu} \left\{ (N+1) \alpha^{N} \right\}.$$

The function  $(N+1)\alpha^N$  is decreasing for  $N \ge -\frac{1}{\log \alpha} - 1$ . Further, since  $\alpha < 1$ , we also have  $\alpha \le \frac{1}{n}$ , and hence

$$-\frac{1}{\log \alpha} - 1 \le \frac{1}{\log p} - 1 \le \frac{1}{\log 2} - 1 < 1.$$

Thus, the maximum value for  $(N+1)\alpha^N$  is obtained at  $N=mk+k+\mu$ . Keeping in ming that  $\mu \geq 0$ , we get the claim.

# <span id="page-12-0"></span>7 Computing $|B_{k,\mu,0}(1)\Lambda_p|_p$

As was described in Section 3, we shall show that  $|Q^{mk+m}B_{k,\mu,0}(1)\Lambda|_p = |T(k,\mu)|_p$ . Since we have

$$T(k,\mu) = Q^{mk+m} B_{k,\mu,0}(1) \Lambda_p + \sum_{j=1}^m \lambda_j Q^{mk+m} S_{k,\mu,j}(1),$$

from the properties of the p-adic absolute value it follows that it suffices to show that we have

$$|B_{0,k,\mu}(1)\Lambda|_p > |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$$

This is done via contradiction; namely, if

<span id="page-12-1"></span>
$$|B_{0,k,\mu}(1)\Lambda|_p \le |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p,$$
 (22)

where  $T(k, \mu) \neq 0$ , then a certain product has to be greater than one and smaller than one at the same time. Hence inequality (22) is impossible. The result is needed in Section 8 to prove the main theorems.

The proof in this section contains two main steps: First, in Lemma 7.2, we show that from inequality (22), it follows that a certain product has to be greater than one. Then, in Lemmas 7.4 and 7.6, the contradiction is derived.

On several occasions, estimates for terms of the form  $xe^x$  will be needed. A branch  $W_{-1}(x)$  of the Lambert W function will be used which is defined for all real numbers  $x \in \left[-\frac{1}{e}, 0\right)$  and for which we have

$$W_{-1}\left(-\frac{1}{e}\right) = -1$$
 and  $\lim_{x \to 0^{-}} W_{-1}(x) = -\infty$ .

# 7.1 Preliminaries for the term $|B_{k,\mu,0}(1)\Lambda_p|_p$

<span id="page-12-3"></span>Before going to the actual proofs, we shortly mention a lemma that is needed in the coming estimates to deal with the term  $d_{mk+\mu} = \text{lcm}(1, 2, \dots, mk + \mu)$ .

**Lemma 7.1.** [17, Theorem 12] Let n be a positive integer and  $n \leq x$ . Then

$$\log(\text{lcm}(1, 2, \dots, n)) < 1.03883x.$$

<span id="page-12-2"></span>Now we are ready to prove the first step where we apply the fact that for each positive integer k there exists a number  $\mu$  such that  $T(k, \mu) \neq 0$  (Lemma 5.2).

**Lemma 7.2.** Let  $\lambda_1, \lambda_2, \ldots, \lambda_m$  be integers and  $\alpha_1, \alpha_2, \ldots, \alpha_m$  non-zero and pairwise distinct rational numbers with  $\alpha < 1$ . Let  $k \geq 1$  be an integer and  $\mu \in [0, m]$  be an integer such that  $T(k, \mu) \neq 0$ . Assume

$$|B_{0,k,\mu}(1)\Lambda|_p \le |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p.$$

Then

$$1 < e^{1.03883(mk+m)} Q^{mk+m} H(m+1) 2^{k+m-1} 3^{mk} \cdot \frac{M^{mk+m+1} - M}{M-1}$$

$$\cdot (mk+k+1) \alpha^{mk+k+1} =: \Omega_1$$
(23)

<span id="page-13-2"></span>when M > 1, and

$$1 < e^{1.03883(mk+m)} Q^{mk+m} H(m+1) 2^{k+m-1} 3^{mk} (mk+m)$$

$$\cdot (mk+k+1) \alpha^{mk+k+1} =: \Omega_2$$
(24)

when M < 1.

*Proof.* The claim follows by using the product formula. Since  $T(k, \mu) \neq 0$ , we get, as described in Section 3,

$$1 \le \left(\sum_{i=0}^{m} |\lambda_i|\right) Q^{mk+m} \max_{0 \le j \le m} \{|B_{k,\mu,j}(1)|\} \cdot \max_{1 \le j \le m} \{|S_{k,\mu,j}(1)|_p\}.$$

Let us bound the terms on the right-hand side of the previous inequality.

First, by the definition of the number H, we have  $\sum_{i=0}^{m} |\lambda_i| \leq (m+1)H$ . As for the terms  $B_{k,\mu,j}(1)$ , we combine the information from Lemmas 6.1 and 6.2. When M > 1, we have

$$M^{mk} < \frac{M^{mk+m+1} - M}{M-1},$$

SO

<span id="page-13-3"></span>
$$\max_{0 \le j \le m} \{ |B_{k,\mu,j}(1)| \} \le 2^{k+m-1} 3^{mk} d_{mk+m} \cdot \frac{M^{mk+m+1} - M}{M-1} \quad \text{for } M > 1.$$
 (25)

When M < 1, it holds

$$\max \left\{ 1, \frac{M^{mk+m+1} - M}{M-1} \right\} \le \max \left\{ 1, M(mk+m) \right\} < mk + m.$$

Hence, we have

<span id="page-13-4"></span>
$$\max_{0 \le j \le m} \{ |B_{k,\mu,j}(1)| \} < 2^{k+m-1} 3^{mk} d_{mk+m}(mk+m) \quad \text{for } M < 1.$$
 (26)

Finally, from Lemma 6.3, we get

$$\max_{1 \le j \le m} \{ |S_{k,\mu,j}(1)|_p \} \le (mk + k + 1) \alpha^{mk + k + 1}.$$

The claim follows from the previous estimates and Lemma 7.1.

## 7.2 Computing $|B_{k,\mu,0}(1)\Lambda_p|_p$ when M>1

<span id="page-13-1"></span>Next we prove that inequality (22) cannot hold when M > 1. We need the following small lemma concerning the Lambert W function:

**Lemma 7.3.** Let x < 0 and y be real numbers. If  $y \ge -\frac{1}{e}$  and  $x < W_{-1}(y)$ , then we have  $xe^x > y$ .

*Proof.* Because the function  $W_{-1}(x)$  is an inverse of the function  $xe^x$  and is decreasing for  $x \in \left[-\frac{1}{e}, 0\right)$ , the claim follows.

<span id="page-13-0"></span>We move on to prove the case M > 1:

**Lemma 7.4.** Let the numbers  $\alpha_j$ ,  $\lambda_j$ , p, and M > 1 be given as in Theorem 2.1. Assume that  $T(k, \mu) \neq 0$  and that conditions (4) and (5) hold. Let k be an integer such that

$$k \ge \max \left\{ 1, \frac{1}{\log \left( 2 \cdot 3^{m} e^{1.03883m} Q^{m} M^{m} \alpha^{m+1} \right)} \cdot W_{-1} \left( \frac{\log \left( 2 \cdot 3^{m} e^{1.03883m} Q^{m} M^{m} \alpha^{m+1} \right)}{2^{m-1} e^{1.03883m} Q^{m} H(m+1) \cdot \frac{M^{m+1}}{M-1} \cdot (m+2) \alpha} \right) \right\}.$$

$$(27)$$

<span id="page-14-0"></span>Then we have

$$|B_{k,\mu,0}(1)\Lambda|_p > |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p.$$

*Proof.* Suppose that

$$|B_{k,\mu,0}(1)\Lambda|_p \leq |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$$

By Lemma 7.2, we have  $1 < \Omega_1$ . Our goal is to show that  $\Omega_1 < 1$  which gives the wanted contradiction.

Since  $k \geq 1$ , it holds

$$\Omega_{1} = e^{1.03883(mk+m)}Q^{mk+m}H(m+1)2^{k+m-1}3^{mk} \cdot \frac{M^{mk+m+1} - M}{M-1} \cdot (mk+k+1)\alpha^{mk+k+1}$$

$$< 2^{m-1}e^{1.03883m}Q^{m}H(m+1) \cdot \frac{M^{m+1}}{M-1} \cdot (m+2)\alpha \cdot k \left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)^{k}$$

$$= \frac{2^{m-1}e^{1.03883m}Q^{m}H(m+1) \cdot \frac{M^{m+1}}{M-1} \cdot (m+2)\alpha}{\log\left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)}$$

$$\cdot \log\left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right) k \left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)^{k}.$$

Due to assumption (27) and Lemma 7.3, the above expression is less than 1, giving the wanted contradiction.

## 7.3 Computing $|B_{k,\mu,0}(1)\Lambda_p|_p$ when M<1

The idea of the proof in the case M < 1 is exactly the same as in the previous section, just with a bit more complicated formula. Again we need a property of the Lambert W function:

<span id="page-14-1"></span>**Lemma 7.5.** Let x > 0 and y > 0 be real numbers. If  $y \le \frac{4}{e^2}$  and  $x \ge -2W_{-1}\left(-\frac{\sqrt{y}}{2}\right)$ , then we have  $x^2e^{-x} \le y$ .

*Proof.* Let us solve the inequality  $x^2e^{-x} \leq y$ . We can write it in the form

$$xe^{-x/2} \le \sqrt{y} \quad \Longleftrightarrow \quad -\frac{x}{2}e^{-x/2} \ge -\frac{\sqrt{y}}{2}$$

since x, y > 0. The branch  $W_{-1}(z)$  is decreasing for all  $-\frac{1}{e} \le z < 0$ . Hence we get  $-\frac{x}{2} \le W_{-1}\left(-\frac{\sqrt{y}}{2}\right)$ , and the claim follows.

<span id="page-15-1"></span>Finally, we can continue to the case M < 1:

**Lemma 7.6.** Let the numbers  $\alpha_j$ ,  $\lambda_j$ , p, and M < 1 be given as in Theorem 2.8. Assume that  $T(k, \mu) \neq 0$  and that conditions (4) and (9) hold. Let k be an integer such that

$$k \ge \max \left\{ 1, -2W_{-1} \left( -\frac{1}{2} \sqrt{\frac{\left(\log\left(2 \cdot 3^{m} e^{1.03883m} Q^{m} M^{m} \alpha^{m+1}\right)\right)^{2}}{2^{m} e^{1.03883m} Q^{m} H(m+1) \cdot m(m+2)\alpha}} \right) \cdot \left(\log\left(2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-(m+1)}\right)\right)^{-1} \right\}. \quad (28)$$

Then we have

<span id="page-15-2"></span>
$$|B_{k,\mu,0}(1)\Lambda|_p > |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$$

*Proof.* We use similar ideas as in the proof of Lemma 7.4. Suppose that

$$|B_{k,\mu,0}(1)\Lambda|_p \leq |\lambda_1 S_{k,\mu,1}(1) + \ldots + \lambda_m S_{k,\mu,m}(1)|_p$$

Then, by Lemma 7.2, we have  $1 < \Omega_2$ , where  $\Omega_2$  is given as in formula (24). Our goal is to show  $\Omega_2 < 1$ .

Since  $k \geq 1$ , we have

$$\begin{split} \Omega_2 &= e^{1.03883(mk+m)} Q^{mk+m} H(m+1) 2^{k+m-1} 3^{mk} (mk+m) \cdot (mk+k+1) \, \alpha^{mk+k+1} \\ &< 2^{m-1} e^{1.03883m} Q^m H(m+1) \cdot m(m+2) \alpha \cdot k(k+1) \cdot \left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)^k \\ &\leq 2^{m-1} e^{1.03883m} Q^m H(m+1) \cdot m(m+2) \alpha \cdot 2k^2 e^{k \log\left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)} \\ &= \frac{2^m e^{1.03883m} Q^m H m(m+1)(m+2) \alpha}{\left(\log\left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)\right)^2} \\ & \cdot \left(k \log\left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)\right)^2 e^{k \log\left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)}. \end{split}$$

Again, assumption (28) and Lemma 7.5 together ensure that the above expression is less than 1, giving a contradiction.  $\Box$ 

#### <span id="page-15-0"></span>8 Proofs for the main results

In this section, we shall prove the main results and corollaries mentioned in Section 2. The following lemma is needed to bound the branch of the Lambert W function that we use:

<span id="page-15-3"></span>**Lemma 8.1.** [1, Theorem 3.2] Let t be a non-negative real number. Then

$$-\log(t+1) - t - 2 + \log(e-1) < W_{-1}\left(-e^{-t-1}\right) \le -\log(t+1) - t - 1.$$

#### 8.1 Proofs of the case M > 1

In this section, we prove the results mentioned in Section 2.1. We start with the main result which provides an explicit estimate for the linear form  $\Lambda_p$  for all integers H.

#### 8.1.1 Proof of the main theorem

Proof of Theorem 2.1. As was described in Section 3, it is sufficient to prove an upper bound for the function  $T(k, \mu)$ .

By the definition of the number  $T(k,\mu)$  and estimate (25), we get

<span id="page-16-0"></span>
$$|T(k,\mu)| \leq Q^{mk+m} \left( \sum_{j=0}^{m} |\lambda_{j}| \right) \max_{0 \leq j \leq m} |B_{k,\mu,j}(1)|$$

$$\leq e^{1.03883m} Q^{mk+m} H(m+1) 2^{k+m-1} 3^{mk} \cdot \frac{M^{mk+m+1} - M}{M-1}$$

$$< e^{1.03883m} Q^{m} H(m+1) 2^{m-1} \cdot \frac{M^{m+1}}{M-1} \cdot \left( 2 \cdot 3^{m} e^{1.03883m} Q^{m} M^{m} \right)^{k}$$

$$= e^{1.03883m} Q^{m} H(m+1) 2^{m-1} \cdot \frac{M^{m+1}}{M-1} \cdot e^{k \log \left( 2 \cdot 3^{m} e^{1.03883m} Q^{m} M^{m} \right)}.$$
(29)

We take a closer look at the terms containing k on the last line of (29). Following condition (27), we choose

$$k = \left\lceil \frac{1}{\log\left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)} \cdot W_{-1} \left( \frac{\log\left(2 \cdot 3^m e^{1.03883m} Q^m M^m \alpha^{m+1}\right)}{2^{m-1} e^{1.03883m} Q^m H(m+1) \cdot \frac{M^{m+1}}{M-1} \cdot (m+2)\alpha} \right) \right\rceil.$$

Taking the ceiling function of a positive term, we have  $k \geq 1$ . Let us bound k from above by considering the function inside the ceiling function.

We use Lemma 8.1 to estimate the term

$$W_{-1}\left(\frac{\log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)}{2^{m-1}e^{1.03883m}Q^{m}H(m+1)\cdot \frac{M^{m+1}}{M-1}\cdot (m+2)\alpha}\right).$$

First, we have

$$\begin{split} &\frac{\log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)}{2^{m-1}e^{1.03883m}Q^{m}H(m+1)\cdot\frac{M^{m+1}}{M-1}\cdot(m+2)\alpha}\\ &=\frac{-\log\left(2^{-1}\cdot 3^{-m}e^{-1.03883m}Q^{-m}M^{-m}\alpha^{-m-1}\right)}{e^{1.03883m+m\log Q+\log H+\log(m+1)+(m-1)\log 2+(m+1)\log M-\log(M-1)+\log(m+2)+\log \alpha}}\\ &=-e^{-t-1}, \end{split}$$

where

$$t = 1.03883m + m \log Q + \log H + \log(m+1) + (m-1) \log 2 + (m+1) \log M$$
$$-\log(M-1) + \log(m+2) + \log \alpha - \log \log \left(2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-m-1}\right) - 1$$
$$= \log H + R_1(m, M, Q, \alpha) - 1$$

and where  $R_1(m, M, Q, \alpha)$  is defined as in (3). Because of assumption (5), we have t > 0.

Hence, by Lemma 8.1, we can estimate

$$\left\lceil \frac{1}{\log\left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)} \cdot W_{-1} \left( \frac{\log\left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)}{2^{m-1}e^{1.03883m}Q^{m}H(m+1) \cdot \frac{M^{m+1}}{M-1} \cdot (m+2)\alpha} \right) \right\rceil$$

$$< \frac{-\log(t+1) - t - 2 + \log(e-1)}{\log\left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)} + 1$$

$$< \frac{\log(t+1) + t + 2}{\log\left(2^{-1} \cdot 3^{-m}e^{-1.03883m}Q^{m}M^{-m}\alpha^{-m-1}\right)} + 1.$$

Now, the exponent of e on the last line of estimate (29) can be bounded as

$$\begin{split} k\log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\right) &< \left(\frac{\log\left(\log H + R_{1}(m,M,Q,\alpha)\right) + \log H + R_{1}(m,M,Q,\alpha) + 1}{\log\left(2^{-1}\cdot 3^{-m}e^{-1.03883m}Q^{m}M^{-m}\alpha^{-m-1}\right)} + 1\right) \\ &\cdot \log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\right) \\ &= \left(\log H\right)\cdot \frac{\log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\right)}{\log f\left(m,M,Q,\alpha\right)} \left(1 + \frac{\log\left(\log H + R_{1}(m,M,Q,\alpha)\right)}{\log H}\right) \\ &+ \left(\frac{R_{1}(m,M,Q,\alpha) + 1}{\log f\left(m,M,Q,\alpha\right)} + 1\right)\log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\right) \\ &= \left(\log H\right)\left(-\frac{(m+1)\log\alpha}{\log f\left(m,M,Q,\alpha\right)} - 1\right)\left(1 + \frac{\log\left(\log H + R_{1}(m,M,Q,\alpha)\right)}{\log H}\right) \\ &+ \left(\frac{R_{1}(m,M,Q,\alpha) + 1}{\log f\left(m,M,Q,\alpha\right)} + 1\right)\log\left(2\cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\right), \end{split}$$

where  $f(m, M, Q, \alpha)$  is defined as in (2).

From (29) we have now obtained

$$|T(k,\mu)| < \frac{H^{\omega(m,M,Q,\alpha,H)}}{c(m,M,Q,\alpha)},$$

where

$$c(m, M, Q, \alpha) = \left(2^{m-1}(m+1)e^{1.03883m}Q^m \frac{M^{m+1}}{M-1}\right)^{-1} \cdot \left(2 \cdot 3^m e^{1.03883m}Q^m M^m\right)^{-\frac{R_1(m, M, Q, \alpha)+1}{\log f(m, M, Q, \alpha)}-1}$$

and

$$\omega(m, M, Q, \alpha, H) = \left(-\frac{(m+1)\log\alpha}{\log f(m, M, Q, \alpha)} - 1\right) \cdot \left(1 + \frac{\log(\log H + R_1(m, M, Q, \alpha))}{\log H}\right) + 1.$$

The claim follows by simplifying the previous expressions.

#### 8.1.2 Proofs for the corollaries

Let us now move to the corollaries of Section 2.1, starting with Corollary 2.2 which illustrates the size of the exponent of H more concretely.

Proof of Corollary 2.2. The claim follows from Theorem 2.1 by estimating the exponent  $\omega_1(m, M, Q, \alpha, H) = \left(-\frac{(m+1)\log\alpha}{\log f(m, M, Q, \alpha)} - 1\right) \left(1 + \frac{\log(\log H + R_1(m, M, Q, \alpha))}{\log H}\right) + 1.$ 

We have

$$-\frac{(m+1)\log\alpha}{\log f(m,M,Q,\alpha)} - 1 = \frac{\log(2\cdot 3^m \cdot e^{1.03883m}Q^mM^m)}{\log f(m,M,Q,\alpha)} > 0$$

due to assumption (4). Also

<span id="page-18-0"></span>
$$\frac{\log(\log H + R_1(m, M, Q, \alpha))}{\log H} \ge 0 \tag{30}$$

when H > 1 because of assumption (5). A lower bound for  $H^{-\omega(m,M,Q,\alpha,H)}$  can therefore be found by finding an upper bound for the term in (30). For  $R_1(m,M,Q,\alpha) \leq 0$ , an upper bound can be  $\log \log H/\log H$ . For  $R_1(m,M,Q,\alpha) > 0$ , the mean value theorem implies

$$\frac{\log(\log H + R_1(m, M, Q, \alpha))}{\log H} < \frac{\log\log H + R_1(m, M, Q, \alpha)/\log H}{\log H}.$$

Using the assumptions  $\log H \geq R_1(m, M, Q, \alpha)$  and  $H \geq 3$ , the right-hand side is equal to

$$\frac{\log \log H}{\log H} \left( 1 + \frac{R_1(m, M, Q, \alpha)}{(\log H) \log \log H} \right) \le \frac{\log \log H}{\log H} \left( 1 + \frac{1}{\log \log 3} \right) < \frac{11.633 \log \log H}{\log H}.$$

Using this estimate for the term in (30), it follows that

$$\omega_1(m, M, Q, \alpha, H) < \frac{(m+1)\log\alpha}{f(m, M, Q, \alpha)} + 11.633 \cdot \left(1 + \frac{(m+1)\log\alpha}{f(m, M, Q, \alpha)}\right) \frac{\log\log H}{\log H},$$

and we are done.

Next is the case where the exponent of H is  $-(m+1+\varepsilon)$ :

Proof of Corollary 2.3. The goal is to prove that

$$c_1(m, M, Q, \alpha)H^{-\omega(m, M, Q, \alpha, H)} \ge H^{-m-1-\varepsilon}$$
.

Then the result follows using Theorem 2.1.

First of all, since we have assumed  $H \ge (c_1(m, M, Q, \alpha))^{-3/\varepsilon}$ , we also have  $c_1(m, M, Q, \alpha) \ge H^{-\varepsilon/3}$ . Hence we are done with the coefficient  $c_1(m, M, Q, \alpha)$ .

Let us now move on to the exponent  $\omega_1(m, M, Q, \alpha, H)$ . From assumption (7), we get  $H \ge e^{R_1(m,M,Q,\alpha)}$ , and hence

$$-\omega_1(m, M, Q, \alpha, H)$$

$$= -\left(-\frac{(m+1)\log\alpha}{\log f(m,M,Q,\alpha)} - 1\right)\left(1 + \frac{\log(\log H + R_1(m,M,Q,\alpha))}{\log H}\right) - 1$$

$$\geq \frac{(m+1)\log\alpha}{\log f(m,M,Q,\alpha)} + \left(\frac{(m+1)\log\alpha}{\log f(m,M,Q,\alpha)} + 1\right)\frac{\log\log(2H)}{\log H}.$$

By assumption (6), the last line is

<span id="page-19-0"></span>
$$\geq -(m+1) - \frac{\varepsilon}{3} + \left(-m - \frac{\varepsilon}{3}\right) \frac{\log\log(2H)}{\log H}.$$
 (31)

The assumption

$$H \geq \frac{1}{2} e^{-(3m/\varepsilon + 1)W_{-1}\left(-2^{-\varepsilon/(3m+\varepsilon)}\frac{\varepsilon}{3m+\varepsilon}\right)}$$

now implies

$$\frac{\log\log(2H)}{\log H} \le \frac{\varepsilon}{3m + \varepsilon}.$$

Hence the last term in estimate (31) is at least  $-\frac{\varepsilon}{3}$ , and the claim follows.

Finally, we prove Corollary 2.6:

Proof of Corollary 2.6. The claim can be proved similarly as Theorem 2.1. Let t be as in the proof of Theorem 2.1. Since condition (8) holds and we have assumed

$$\log H \ge \max \{1.03883m, (m+1)\log M, \log(m+2), m\log Q\},\$$

we also have

$$\log H \ge \max \left\{ \log(m+1), (m-1) \log 2 \right\}.$$

Thus  $t \leq 7 \log H - 1$ . Due to Lemma 8.1, condition (8), and since  $x - 1 > \log x$  for all x > 0, we can estimate

The claim follows from (29) by using the bound  $k < 14 \log H + 1$ .

#### 8.2 Proofs of the case M < 1

Let us now move to the case M < 1. We start with the first result in Section 2.2:

Proof of Theorem 2.8. We proceed similarly as in the proof of Theorem 2.1, taking into account the different estimates for  $|B_{k,\mu,j}(1)|$ . Now, by estimate (26) and using  $k \geq 1$ , we have

<span id="page-20-0"></span>
$$|T(k,\mu)| \leq Q^{mk+m} \left( \sum_{j=0}^{m} |\lambda_{j}| \right) \max_{0 \leq j \leq m} |B_{k,\mu,j}(1)|$$

$$\leq Q^{mk+m} (m+1) H 2^{k+m-1} 3^{mk} d_{mk+m} (mk+m)$$

$$\leq Q^{m} (m+1) H 2^{m-1} e^{1.03883m} k \left( m + \frac{m}{k} \right) \left( 2 \cdot 3^{m} Q^{m} e^{1.03883m} \right)^{k}$$

$$\leq 2m(m+1) Q^{m} H 2^{m-1} e^{1.03883m} k e^{k \log \left( 2 \cdot 3^{m} Q^{m} e^{1.03883m} \right)}.$$
(32)

We concentrate on the terms containing the number k on the last row of the previous inequality.

Along Lemma 7.6, we choose

$$k = \left[ -2W_{-1} \left( -\frac{1}{2} \sqrt{\frac{\left(\log\left(2 \cdot 3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)\right)^{2}}{2^{m}e^{1.03883m}Q^{m}H(m+1) \cdot m(m+2)\alpha}} \right) \cdot \left( \log\left(2^{-1} \cdot 3^{-m}e^{-1.03883m}Q^{-m}M^{-m}\alpha^{-(m+1)}\right)\right)^{-1} \right].$$

Since the formula inside the ceiling function is positive, we have k > 1. Now

$$k \leq -2W_{-1} \left( -\frac{1}{2} \sqrt{\frac{\left(\log\left(2 \cdot 3^{m} e^{1.03883m} Q^{m} M^{m} \alpha^{m+1}\right)\right)^{2}}{2^{m} e^{1.03883m} Q^{m} H(m+1) \cdot m(m+2) \alpha}} \right)$$
$$\cdot \left(\log\left(2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-(m+1)}\right)\right)^{-1} + 1.$$

First we estimate  $W_{-1}$  using Lemma 8.1:

$$W_{-1}\left(-\frac{1}{2}\sqrt{\frac{\left(\log\left(2\cdot3^{m}e^{1.03883m}Q^{m}M^{m}\alpha^{m+1}\right)\right)^{2}}{2^{m}e^{1.03883m}Q^{m}H(m+1)\cdot m(m+2)\alpha}}\right)$$

$$=W_{-1}\left(-e^{-t-1}\right)$$

$$>-\log(t+1)-t-2+\log(e-1),$$

where

$$t = \log \left( \frac{2\sqrt{2^m e^{1.03883m} Q^m H(m+1) \cdot m(m+2)\alpha}}{\log \left( 2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-(m+1)} \right)} \right) - 1$$

$$= \log \left( 2^{\frac{m}{2} + 1} e^{0.519415m} Q^{\frac{m}{2}} H^{\frac{1}{2}} m^{\frac{1}{2}} (m+1)^{\frac{1}{2}} (m+2)^{\frac{1}{2}} \alpha^{\frac{1}{2}} \right)$$

$$- \log \log \left( 2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-(m+1)} \right) - 1$$

$$= \frac{1}{2} \log H + \left( \frac{m}{2} + 1 \right) \log 2 + 0.519415m + \frac{m}{2} \log Q$$

$$+ \frac{1}{2} (\log m + \log(m+1) + \log(m+2) + \log \alpha) - \log \log (2^{-1} \cdot 3^{-m} e^{-1.03883m} Q^{-m} M^{-m} \alpha^{-(m+1)}) - 1.$$

According to condition (10), we have

$$\log H > \max \left\{ \left( \frac{m}{2} + 1 \right) \log 2, 0.519415m, \frac{m}{2} \log Q, \log(m+2) \right\}.$$

It is also assumed that  $f(m, M, Q, \alpha) \geq e$ , so

$$-\log\log\left(2^{-1}\cdot 3^{-m}e^{-1.03883m}Q^{-m}M^{-m}\alpha^{-(m+1)}\right) \le 0.$$

Hence  $t < 5 \log H - 1$ .

Combining the results above, we get

<span id="page-21-1"></span>
$$k < \frac{2t + 2\log(t+1) + 4 - 2\log(e-1)}{\log(2^{-1} \cdot 3^{-m}e^{-1.03883m}Q^{-m}M^{-m}\alpha^{-(m+1)})} + 1$$

$$< \frac{2(5\log H - 1) + 2\log(5\log H) + 4 - 2\log(e-1) + \log f(m, M, Q, \alpha)}{\log f(m, M, Q, \alpha)}$$

$$< \frac{10\log H + 2\log\log H + 2\log 5 + 2 - 2\log(e-1) + \log f(m, M, Q, \alpha)}{\log f(m, M, Q, \alpha)}$$

$$< \frac{10\log H + 2\log\log H + 5 + \log f(m, M, Q, \alpha)}{\log f(m, M, Q, \alpha)}$$

$$= \frac{\left(10 + \frac{2\log\log H}{\log H}\right)\log H + 5 + \log f(m, M, Q, \alpha)}{\log f(m, M, Q, \alpha)}.$$
(33)

In (10), we assumed that  $H > e^e$ , so  $\frac{2 \log \log H}{\log H} < \frac{2}{e}$ . It follows that

<span id="page-21-0"></span>
$$k < \frac{11\log H + 5 + \log f(m, M, Q, \alpha)}{\log f(m, M, Q, \alpha)}.$$
(34)

Now we bound  $e^{k \log(2 \cdot 3^m Q^m e^{1.03883m})}$  using (34):

$$\begin{split} e^{k \log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)} &< \left(e^{11 \log H + 5 + \log f(m, M, Q, \alpha)}\right)^{\frac{\log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m, M, Q, \alpha)}} \\ &= \left(H^{11} \cdot e^5 \cdot f(m, M, Q, \alpha)\right)^{\frac{\log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m, M, Q, \alpha)}} \,. \end{split}$$

It remains to estimate the rest of the terms on the last line of estimate (32). For that, we further estimate k using (33) and the fact that  $\log f(m, M, Q, \alpha) \ge 1$ :

$$k < \frac{\left(10 + \frac{2\log\log H}{\log H} + \frac{5}{\log H}\right)\log H + \log f(m, M, Q, \alpha)}{\log f(m, M, Q, \alpha)}$$
$$< \left(10 + \frac{2\log\log H}{\log H} + \frac{5}{\log H}\right)\log H + 1$$

$$< \left(10 + \frac{2\log\log H}{\log H} + \frac{6}{\log H}\right)\log H$$
  
$$< 13\log H,$$

where we again made use of the fact  $\frac{2 \log \log H}{\log H} < \frac{2}{e}$ .

Let us finally continue from (32). According to the previous estimates, we have

$$\begin{split} |T(k,\mu)| &\leq Q^m m(m+1) H 2^m e^{1.03883m} k e^{k \log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)} \\ &< Q^m m(m+1) H 2^m e^{1.03883m} \cdot 13 \log H \\ & \cdot \left(H^{11} e^5 \cdot f(m,M,Q,\alpha)\right)^{\frac{\log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m,M,Q,\alpha)}} \\ &= 13 m(m+1) (2Q e^{1.03883})^m \cdot \left(e^5 \cdot f(m,M,Q,\alpha)\right)^{\frac{\log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m,M,Q,\alpha)}} \\ & \cdot H^{\frac{11 \log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m,M,Q,\alpha)} + \frac{\log \log H}{\log H} + 1} \\ &= \left(26 m(m+1) \left(6Q^2 e^{2.07766}\right)^m e^{\frac{5 \log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m,M,Q,\alpha)}}\right) \\ & \cdot H^{\frac{11 \log \left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m,M,Q,\alpha)} + \frac{\log \log H}{\log H} + 1} \\ &= \frac{H^{\omega(m,M,Q,\alpha,H)}}{c(m,M,Q,\alpha)}, \end{split}$$

where we denote

$$c(m, M, Q, \alpha) := \left(26m(m+1)\left(6Q^2e^{2.07766}\right)^m e^{\frac{5\log\left(2.3^mQ^me^{1.03883m}\right)}{\log f(m, M, Q, \alpha)}}\right)^{-1}$$

and

$$\omega(m,M,Q,\alpha,H) := \frac{11\log\left(2\cdot 3^mQ^me^{1.03883m}\right)}{\log f(m,M,Q,\alpha)} + \frac{\log\log H}{\log H} + 1.$$

The wanted result follows from the upper bound for  $T(k, \mu)$ .

Finally we have Theorem 2.10, where the exponent of H is of the best possible form:

Proof of Theorem 2.10. The idea of the proof is to divide the estimate for the term  $|T(k,\mu)|$  into different parts based on how they depend on the number H. The proof is similar to the proof of Corollary 2.3.

According to the first three paragraphs of the proof of Theorem 2.8, we can find an upper bound (32) for the term  $|T(k,\mu)|$ . We bound the number k which depends on the number t, where both k and t are given as in the first three paragraphs of the proof of Theorem 2.8. Since  $\log f(m, M, Q, \alpha) \geq 1$ , we have

$$t = \frac{1}{2}\log H + \left(\frac{m}{2} + 1\right)\log 2 + 0.519415m + \frac{m}{2}\log Q$$
$$+ \frac{1}{2}(\log m + \log(m+1) + \log(m+2) + \log\alpha)$$

$$-\log\log\left(2^{-1}\cdot3^{-m}e^{-1.03883m}Q^{-m}M^{-m}\alpha^{-(m+1)}\right) - 1$$

$$< \frac{1}{2}\log H + \left(\frac{m}{2} + 1\right)\log 2 + 0.519415m + \frac{m}{2}\log Q$$

$$+ \frac{1}{2}\left(\log m + \log(m+1) + \log(m+2) + \log\alpha\right) - 1$$

$$= \frac{1}{2}\log H + R_2(m, Q, \alpha) - 1.$$

Note that  $R_2(m, Q, \alpha) \geq 0$  since  $Q\alpha \geq 1$  because of the assumption M < 1.

Combining the previous estimate and the results in the first three paragraphs of the proof of Theorem 2.8, and noting that from (12) it also follows  $H \ge e^{2R_2(m,Q,\alpha)}$ , we get

$$k < \frac{2t + 2\log(t+1) + 4 - 2\log(e-1)}{\log(2^{-1} \cdot 3^{-m}e^{-1.03883m}Q^{-m}M^{-m}\alpha^{-(m+1)})} + 1$$

$$< \frac{\log H + 2R_2(m, Q, \alpha) + 2\log\log H + 1}{\log f(m, M, Q, \alpha)} + 1.$$
(35)

<span id="page-23-2"></span>Keeping mind that  $\log f(m, M, Q, \alpha) \ge 1$  and  $H \ge \max\{e^{2R_2(m, Q, \alpha)}, e^e\}$  and using the bound (35) for k, we get from (32) that

$$\begin{split} |T(k,\mu)| &\leq Q^m m(m+1) H 2^m e^{1.03883m} k e^{k \log\left(2 \cdot 3^m Q^m e^{1.03883m}\right)} \\ &< (2Q)^m m(m+1) e^{1.03883m} H \cdot 2 \left(\log H + \log\log H + 1\right) \\ &\cdot e^{\left(\frac{\log H + 2R_2(m,Q,\alpha) + 2\log\log\log H + 1}{\log f(m,M,Q,\alpha)} + 1\right) \log\left(2 \cdot 3^m Q^m e^{1.03883m}\right)} \\ &\leq 2^{m+4+2R_2(m,Q,\alpha)} \cdot 9^{R_2(m,Q,\alpha)+1} \left(e^{1.03883}Q\right)^{\left(2R_2(m,Q,\alpha) + 3\right)m} m(m+1) \\ &\cdot H^{\frac{\log\left(2 \cdot 3^m Q^m e^{1.03883m}\right)}{\log f(m,M,Q,\alpha)} \left(1 + \frac{2\log\log H}{\log H}\right) + \frac{\log\log H + \log\log\log H}{\log H} + 1}. \end{split}$$

By assumption (12), the second last line on the previous estimate is at most  $H^{\varepsilon/3}$ . Further, according to assumption (11), we have

$$\frac{\log(2 \cdot 3^m Q^m e^{1.03883m})}{\log f(m, M, Q, \alpha)} + 1 = -\frac{\log(M^m \alpha^{m+1})}{\log f(m, M, Q, \alpha)} \le m + 1 + \frac{\varepsilon}{3}.$$

and by assumption (13), we have  $H \geq e^e$ , so

$$\frac{\log\left(2\cdot 3^{m}Q^{m}e^{1.03883m}\right)}{\log f\left(m,M,Q,\alpha\right)}\cdot \frac{2\log\log H}{\log H} + \frac{\log\log H + \log\log\log H}{\log H}$$

$$< \left(2\left(m + \frac{\varepsilon}{3}\right) + 2\right)\frac{\log\log H}{\log H}$$

$$< \frac{\varepsilon}{3}.$$

Putting these together, we get the wanted result.

### <span id="page-23-0"></span>9 Examples

<span id="page-23-1"></span>Let us finally take a look at a few examples of the results, starting with a case where m = 1 and we use Corollary 2.3:

**Example 9.1.** Let  $\varepsilon = 0.1$ . Let p be a prime,  $a \ge 1$ , and  $\lambda_0$  and  $\lambda_1$  be integers such that  $p^a \ge (6e^{1.03883})^{21} \approx 7 \cdot 10^{25}$  and

$$H = \max\{|\lambda_0|, |\lambda_1|\} \ge \max\left\{ \left(c_1(1, p^a, 1, 1/p^a)\right)^{-31}, \frac{1}{2}e^{-31W_{-1}\left(-2^{-1/31}/31\right)} \right\}.$$

For example, if p = 11 and a = 25, it is sufficient that  $H \ge 3 \cdot 10^{1672}$ . By Corollary 2.3, we have

$$|\lambda_1 \log (1+p^a) - \lambda_0|_p > H^{-2-0.1}.$$

In the next example, we consider the case m=2 and use Theorem 2.1:

**Example 9.2.** Let  $p \geq 149$  be a prime number and  $\lambda_0, \lambda_1$ , and  $\lambda_2$  be integers. By Theorem 2.1, we have

$$|\lambda_{0} + \lambda_{1} \log(1+p) + \lambda_{2} \log(1-p)|_{p}$$

$$> \frac{2}{9e^{1.07766}p^{3} \log f(2, p, 1, 1/p)} \cdot e^{\frac{-3\log p}{\log f(2, p, 1, 1/p)}(R_{1}(2, p, 1, 1/p) + 1)}$$

$$\cdot H^{-\left(\frac{3\log p}{\log f(2, p, 1, 1/p)} - 1\right)\left(1 + \frac{\log(\log H + R_{1}(2, p, 1, 1/p))}{\log H}\right) - 1},$$
(36)

<span id="page-24-0"></span>where  $H = \max\{|\lambda_0|, |\lambda_1|, |\lambda_2|\},\$ 

$$f(2, p, 1, 1/p) = \frac{p}{18e^{2.07766}}$$

and

$$R_1(2, p, 1, 1/p) = 2.07766 + \log 24 + \log \frac{p^2}{p-1} - \log \log f(2, p, 1, 1/p).$$

For example, if p = 149, then the right-hand side of (36) is

$$\frac{2e^{\frac{-3\log 149}{\log(149/(18e^{2.07766}))}\left(3.07766 + \log\frac{6\cdot149^2}{37} - \log\log\frac{149}{18e^{2.07766}}\right)}}{9\cdot149^3e^{1.07766}\log\left(149/(18e^{2.07766})\right)} - \left(\frac{3\log 149}{\log(149/(18e^{2.07766}))} - 1\right)\left(1 + \frac{\log\left(\log H + 2.07766 + \log\frac{6\cdot149^2}{37} - \log\log\frac{149}{18e^{2.07766}}\right)}{\log H}\right) - 1}{\log H}$$

$$\approx \frac{1}{10^{2050}}H^{-418\cdot\left(1 + \frac{\log(\log H + 14)}{\log H}\right)}.$$

Let us finally look at an example concerning the case M < 1:

**Example 9.3.** We consider the linear form

$$\lambda_0 + \lambda_1 \log \left( 1 + \frac{p^a}{1 + p^a} \right), \quad \lambda_0, \lambda_1 \in \mathbb{Z},$$

where the numbers a and  $H = \max\{\lambda_0, \lambda_1\}$  are assumed to be such that

$$p^a > 6e^{2.03883} \approx 46.09$$

and

$$H \ge \left\{ \frac{e^2 \left( \log \left( \frac{6e^{1.03883}}{p^a} \right) \right)^2}{48e^{1.03883} \left( 1 + \frac{1}{p^a} \right)}, \sqrt{1 + p^a}, e^e \right\}.$$

The conditions of Theorem 2.8 are fulfilled; in addition we need

$$\frac{\log\left(\frac{1}{p^a(1+p^a)}\right)}{\log\left(\frac{6e^{1.03883}}{p^a}\right)} \ge -2 - \frac{\varepsilon}{3},$$

$$H \ge \left(2^{6+2R_2(m,Q,\alpha)} \cdot 9^{R_2(m,Q,\alpha)+1} \left(e^{1.03883} (1+p^a)\right)^{2R_2(m,Q,\alpha)+3}\right)^{3/\varepsilon}$$

with

$$R_2 = 2\log 2 + \frac{1}{2}\log 3 + 0.519415 + \frac{1}{2}\left(\log(1+p^a) - \log(p^a)\right),$$

and

$$H \ge e^{-\frac{6(2+\varepsilon/3)}{\varepsilon}W_{-1}\left(-\frac{\varepsilon}{6(2+\varepsilon/3)}\right)}$$

Then Theorem 2.10 gives

$$\left|\lambda_0 + \lambda_1 \log\left(1 + \frac{p^a}{1 + p^a}\right)\right|_p > \frac{1}{H^{2+\varepsilon}}.$$

For example, for  $\varepsilon = 0.1$ , p = 11, and a = 25 as in Example 9.1, having  $H \ge 3.6 \cdot 10^{6482}$  gives the lower bound  $\frac{1}{H^{2+0.1}}$ .

# Acknowledgements

We would like to thank Tapani Matala-aho for his support during the research process. We are also grateful to the anonymous referee for their comments that helped to improve the manuscript.

# <span id="page-25-2"></span>References

- [1] F. Alzahrani and A. Salem: Sharp bounds for the Lambert W function, *Integral Transforms Spec. Funct.* 29 (2018), 321–339.
- <span id="page-25-0"></span>[2] A. Baker: Linear forms in the logarithms of algebraic numbers I, *Mathematika* 13 (1966), 204–216.
- [3] A. Baker: Linear forms in the logarithms of algebraic numbers II, *Mathematika* 14 (1966), 102–107.
- <span id="page-25-1"></span>[4] A. Baker: Linear forms in the logarithms of algebraic numbers III, *Mathematika* 14 (1967), 220–228.

- <span id="page-26-5"></span>[5] F. Ballaÿ: Mesures d'indépendance linéaire de logarithmes dans un groupe algeébrique commutatif dans la cas rationnel, Dissertationes Mathematicue 543 (2019), 1–78.
- <span id="page-26-0"></span>[6] Y. Bugeaud: Linear forms in two m-adic logarithms and applications to Diophantine problems, Compositio Math. 132 (2002), 137–158.
- [7] Y. Bugeaud: Linear forms in logarithms and applications, IRMA Lectures in Mathematics and Theoretical Physics 28, European Mathematical Society (EMS), Zürich, 2018, xvi+224 pp.
- <span id="page-26-1"></span>[8] S. Bujačić and A. Filipin: Linear forms in logarithms, in: Diophantine Analysis: Course Notes from a Summer School, Trends in Mathematics, Birkhäuser, 2016, xi+232 pp.
- <span id="page-26-6"></span>[9] P. Dong: Minorations de combinaisons linéaires de logarithmes de p-adiques de nombers algébriques, Dissertationes Math. (Rozprawy Mat.) 343 (1995), 97 pp.
- <span id="page-26-2"></span>[10] A. Gelfond: Sur la divisibilité de la différence des puissances de deux nombres entiers par une puissance d'un idéal premier, Rec. Math. [Mat. Sbornik] N.S. 7 (1940), 7-–25.
- <span id="page-26-12"></span><span id="page-26-11"></span>[11] Y. Z. Flicker: On p-adic G-functions, J. London Math. Soc. (2) 15 (1977), 395-–402.
- [12] A. Heimonen, T. Matala-aho, and K. Väänänen: On irrationality measures of the values of Gauss hypergeometric function, Manuscripta Math. 81 (1993), 183–202.
- <span id="page-26-7"></span>[13] R. M. Kaufman: An estimate of a linear form of logarithms of algebraic numbers in a p-adic metric, Vestnik Moskov. Univ. Ser. I Mat. Meh. 26 (1971), 3–10.
- <span id="page-26-3"></span>[14] K. Mahler: Über transzendente P-adische Zahlen (German), Compositio Math. 2 (1935), 259–275.
- <span id="page-26-14"></span>[15] T. Matala-aho: Type II Hermite-Padé approximations of generalized hypergeometric series, Constr. Approx. 33 (2011), 289–312.
- <span id="page-26-10"></span>[16] G. Rhin and P. Toffin: Approximants de Padé simultanés de logarithmes, J. Number Theory 24 (1986), 284–297.
- <span id="page-26-15"></span>[17] J. Rosser and L. Schoenfeld: Approximate formulas for some functions of prime numbers, Illinois J. Math. 6 (1962), 64–94.
- <span id="page-26-4"></span>[18] A. Schinzel: On two theorems of Gelfond and some of their applications, Acta Arith. 13 (1967/1968), 177–236.
- <span id="page-26-13"></span>[19] L. Seppälä: Euler's factorial series at algebraic integer points, J. Number Theory 206 (2020), 250–281.
- <span id="page-26-9"></span><span id="page-26-8"></span>[20] K. Väänänen and G. S. Xu: On linear forms of G-functions, Acta Arith. 50 (1988), 251–263.
- [21] K. Yu: Linear forms in p-adic logarithms, Acta Arith. 53 (1989), 107–186.

- [22] K. Yu: Linear forms in p-adic logarithms. II, Compositio Math. 74 (1990), 15–113.
- [23] K. Yu: Linear forms in p-adic logarithms. III, Compositio Math. 91 (1994), 241–276.
- [24] K. Yu: p-adic logarithmic forms and group varieties. I, J. Reine Angew. Math. 502 (1998), 29–92.
- <span id="page-27-0"></span>[25] K. Yu: p-adic logarithmic forms and group varieties. II, Acta Arith. 4 (1999), 337– 378.
- [26] K. Yu: p-adic logarithmic forms and group varieties. III, Forum Math. 19 (2007), 187–280.

## <span id="page-28-0"></span>A Appendix: Comparison to the results of others

#### A.1 Väänänen & Xu

Väänänen and Xu [20] use Padé approximations of the second kind to prove a lower bound for a linear form in the values of G-functions at points from an algebraic number field. In their result, the exponent of H is the best possible form  $m+1+\varepsilon$  whereas in our results it is of that type only in some of the cases. However, in order to apply the result proved by Väänänen and Xu, one needs to know the coefficients of the system of linear differential equations that the functions  $y_i(z)$  satisfy (see the theorem below); in our results these are not needed.

In the p-adic case they prove:

**Theorem A.1.** [20, Corollary 2] Let  $\lambda_1 y_1(z) + \ldots + \lambda_m y_m(z)$  be a linear form in  $\mathbb{Q}G$ functions  $y_i(z)$ , where the coefficients  $\lambda_i$  are integers. Let  $\frac{a}{b}$  be a rational number satisfying  $\gcd(a,b)=1$ ,  $\frac{a}{b}T\left(\frac{a}{b}\right)\neq 0$ , and

$$\left|\frac{a}{b}\right|_p \le \frac{1}{2C}.$$

Here T(z) is the common denominator of the coefficients of the system of linear differential equations that the functions  $y_i$  satisfy, and  $C \ge 1$  is a constant related to the size of the coefficients of the functions  $y_i$  present in the definition of G-functions.

Let u > 0 and  $\varepsilon < 1$  be given. There exists an explicit constant  $C_1$  depending only on  $u, \varepsilon$ , and the functions  $y_i$  such that if

$$\left(\max\left\{|a|,|b|\right\}\right)^{u\varepsilon} > C_1 \left(\left|\frac{a}{b}\right|_p \max\left\{|a|,|b|\right\}\right)^{(m+1)(m+\varepsilon)},$$

then

$$\left|\lambda_0 + \lambda_1 y_1\left(\frac{a}{b}\right) + \ldots + \lambda_m y_m\left(\frac{a}{b}\right)\right|_p > \frac{1}{H^{m+1+\varepsilon}}$$

for all

$$H = \max \{\lambda_0, \lambda_1, \dots, \lambda_m\} > \max \{C_1, \frac{2B}{(1-u)\varepsilon}\}.$$

Above

$$B = \frac{(\mu_1 + 1 + 2\delta ms)\log\left(\prod_p \max\left\{1, \left|\frac{a}{b}\right|_p\right\}\right)}{\mu_1\log\left(\prod_p \max\left\{1, \left|\frac{a}{b}\right|_p\right\}\right) - A} \cdot \log\left(4^{\frac{1}{\delta m}}(m+1)\right) + A + (1 + 2\delta ms)\log\left(\prod_p \max\left\{1, \left|\frac{a}{b}\right|_p\right\}\right),$$

where  $\delta$  and  $\delta_1$  are given numbers such that  $0 < \delta < \frac{1}{3m^2(s+1)}$  and  $0 < \delta_1 < 1$ , s is the maximum of the degrees of T(z) and of T(z) multiplied by the coefficients of the mentioned differential system, and

$$\mu_1 = \frac{1}{m} + 3\delta\delta_1 m - \delta m(2s+3) - \delta_1 \left(1 + \frac{1}{m}\right),$$

$$A = \frac{3\left(1 + \frac{1}{m}\right)\log C + 2}{\delta m} + 2\delta m \log \left(\prod_{p} \max\left\{1, |T|_{p}\right\}\right).$$

#### <span id="page-29-0"></span>A.2 Yu

In his papers [21–26], Yu has established many results for linear forms in p-adic logarithms. His results are mainly more general than ours since they handle algebraic numbers  $\alpha_1 - 1, \alpha_2 - 1, \ldots, \alpha_n - 1$  instead of rational numbers, even though he also proves results specially for rational numbers.

Using formulation (1) in Yu's results, the exponent  $\omega$  is at least of size  $e^{2m}m^{3/2}$  when H (or B in Yu's notation) is large enough whereas our results are of the best possible type  $m+1+\varepsilon$  in some of the cases.

Precisely, in [26] Yu proves the following:

**Theorem A.2.** [26] Let p be a prime number and  $m \ge 2$  an integer. Let  $\frac{x_1}{y_1}, \ldots, \frac{x_m}{y_m}$  be non-zero rational numbers and  $A_1, \ldots, A_m$  real numbers such that

$$A_i \ge \max\{|x_i|, |y_i|, e\}, \quad 1 \le i \le m.$$

Let  $b_1, \ldots, b_m$  be non-zero integers such that  $\left(\frac{x_1}{y_1}\right)^{b_1} \cdots \left(\frac{x_m}{y_m}\right)^{b_m} \neq 1$ . Let B and  $B_m$  be real numbers such that

$$B \ge \max\{|b_1|, \dots, |b_m|, 3\}, \quad B \ge B_m \ge |b_m|.$$

Suppose that  $v_p(b_n) \le v_p(b_i)$  for all  $1 \le i \le m$ . Let  $\delta$  be a real number with  $0 < \delta \le \frac{1}{2}$ . Then

$$v_{p}\left(\left(\frac{x_{1}}{y_{1}}\right)^{b_{1}}\cdots\left(\frac{x_{m}}{y_{m}}\right)^{b_{m}}-1\right)<(16e)^{2(m+1)}m^{\frac{3}{2}}(\log(2m))^{2}\cdot\frac{p}{(\log p)^{2}}$$

$$\cdot\max\left\{(\log A_{1})\cdots(\log A_{m})(\log T),\frac{\delta B}{B_{m}}\right\},\quad(37)$$

where

<span id="page-29-1"></span>
$$T = \frac{2B_n}{\delta} \cdot e^{(m+1)(6m+5)} p^{m+1} (\log A_1) \cdots (\log A_{m-1}).$$

As Yu explains in [21, Section 1.1], we have

$$v_p\left(\left(\frac{x_1}{y_1}\right)^{b_1}\cdots\left(\frac{x_m}{y_m}\right)^{b_m}-1\right)=v_p\left(b_1\log\left(\frac{x_1}{y_1}\right)+\ldots+b_m\log\left(\frac{x_m}{y_m}\right)\right)$$

when  $v_p\left(\frac{x_i}{y_i}-1\right) > \frac{1}{p-1}$  for all  $1 \leq i \leq m$ . Hence the upper bound in (37) translates into a lower bound

$$\left| b_1 \log \left( \frac{x_1}{y_1} \right) + \ldots + b_m \log \left( \frac{x_m}{y_m} \right) \right|_p$$

$$> p^{-(16e)^{2(m+1)} m^{\frac{3}{2}} (\log(2m))^2 \cdot \frac{p}{(\log p)^2} \cdot \max \left\{ (\log A_1) \cdots (\log A_m) (\log T), \frac{\delta B}{B_m} \right\}}.$$