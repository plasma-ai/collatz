# On the Values of Heine Series at Algebraic Points

Olli Sankilampi and Keijo Väänänen

**Abstract.** The paper considers linear independence measures of the values of certain  $q$ -hypergeometric series and their derivatives at algebraic points. The results are given both in the archimedean and  $p$ -adic case.

**Mathematics Subject Classification (2000).** Primary 11J72; Secondary 11J82.

**Keywords.** Heine series, measure of linear independence.

## 1. Introduction and main results

Let  $K$  denote an algebraic number field. Assume that  $d, n$  and  $N$  are natural numbers satisfying  $N \leq n < d$ , and that  $q$  and  $b_j$ ,  $j = N + 1, \dots, n$ , are elements of  $K$  such that  $b_j \neq q^k$  for all  $k = 0, -1, -2, \dots$ . Our aim in the present work is to consider linear independence measures of the values of Heine series

$$f(z) := \sum_{k=0}^{\infty} \frac{\prod_{j=0}^{k-1} P(q^j)}{\prod_{j=0}^{k-1} Q(q^j)} z^k, \quad (1)$$

and its derivatives at the points  $\alpha \in K$ , where  $P(x)$  and  $Q(x)$  are the polynomials

$$P(x) = x^d, \quad Q(x) = (1 - q^{\beta_1}x) \cdots (1 - q^{\beta_N}x)(1 - b_{N+1}x) \cdots (1 - b_nx), \quad (2)$$

where  $\beta_1, \dots, \beta_N \in \mathbb{N} \setminus \{0\}$ . Our results generalize the works of Stihl [10] and Katsurada [6], where  $K$  equals  $\mathbb{Q}$  or an imaginary quadratic number field. Furthermore, we shall consider both the archimedean and  $p$ -adic case.

Let  $w$  be any place of  $K$  and  $\|_w$  the corresponding valuation normalized in the usual way. The absolute heights of  $\alpha \in K$  and  $\underline{\alpha} \in K^k$  are defined by

$$h(\alpha) = \prod_w \max \{1, |\alpha|_w^{s_w/s}\}, \quad h(\underline{\alpha}) = \prod_w \max \{1, |\underline{\alpha}|_w^{s_w/s}\},$$

where  $s = [K : \mathbb{Q}]$ ,  $s_w = [K_w : \mathbb{Q}_w]$  and  $|\underline{\alpha}|_w = \max\{|\alpha_i|_w\}$  for  $\underline{\alpha} = (\alpha_1, \dots, \alpha_k)$ .

We now fix a place  $v$  of  $K$  and assume that  $|q|_v < 1$ . Then the series (1) and its derivatives converge in the completion  $K_v$  of  $K$  at  $v$  and satisfy the functional equation

$$\{Q(q^{-1}J_z) - zP(J_z)\}f(z) = Q(q^{-1}), \quad (3)$$

of order  $d$ , where  $J_z$  denotes the shift operator  $(J_z f)(z) := f(qz)$  (see Katsurada [6] or Stihl [10]). Thus it is natural to consider linear independence of  $f$  and its derivatives at the points  $\alpha, q\alpha, \dots, q^{d-1}\alpha$  with different  $\alpha \in K$ . The condition  $|q|_v < 1$  is not enough for our general result, but we have to assume a further restriction for  $q$  given in terms of

$$\gamma = \gamma(q, v) := \frac{s \log h(1/q)}{s_v \log |1/q|_v}, \quad (4)$$

see the condition (5). Furthermore, to state our theorem we introduce a differential operator  $\vartheta_z = z \frac{d}{dz}$  and denote

$$f^{<u>}(z) = \vartheta_z^u f(z).$$

**Theorem 1.** *Let  $\alpha_1, \dots, \alpha_D$  be nonzero elements of  $K$  satisfying  $\alpha_i/\alpha_j \notin q^{\mathbb{Z}}$  for all  $i \neq j$ , and let  $U \in \mathbb{N} \setminus \{0\}$ . Suppose that*

$$\gamma < \frac{M}{M-1}, \quad (5)$$

where

$$M := \frac{d}{2(d-n)^2} \left\{ (1 + 2dDU)(d-n) + n^2DU - N + \sqrt{\tilde{M}} \right\} \quad (6)$$

with

$$\tilde{M} := (n + n^2DU - N - d)^2 + 4(d-n)(1 + dDU)(n^2DU - N) + 4d^2D^2U^2(d-n)^2. \quad (7)$$

Then the numbers  $1, f^{<u>}(\alpha_t q^p), p = 0, 1, \dots, d-1; t = 1, \dots, D; u = 0, 1, \dots, U-1$ , belonging to  $K_v$  are linearly independent over  $K$ . Further, if  $\varepsilon > 0$  is given, then there exists a positive constant  $H_0 := H_0(v, q, \alpha, d, D, U, f, \varepsilon)$  such that for any nonzero  $\underline{V} = (A, B^{(0,1,0)}, \dots, B^{(d-1,D,U-1)}) \in K^{dDU+1}$  we have

$$\left| A + \sum_{p=0}^{d-1} \sum_{t=1}^D \sum_{u=0}^{U-1} B^{(p,t,u)} f^{<u>}(\alpha_t q^p) \right|_v > H^{-\theta-\varepsilon} \cdot \max\{1, |\underline{V}|_v\}, \quad (8)$$

where  $H = \max\{h(\underline{V}), H_0\}$  and

$$\theta = \frac{s}{s_v} \frac{M}{M - \gamma(M-1)}.$$

This theorem is a generalization of the works of Katsurada [6] and Stihl [10], who considered the case  $K = \mathbb{Q}$  or an imaginary quadratic number field and the archimedean metric. If  $q = \frac{r_1}{s_1} \in \mathbb{Q}$ , then

$$\gamma = \gamma\left(\frac{r_1}{s_1}, \infty\right) := \frac{\log |s_1|}{\log |s_1| - \log |r_1|} = \frac{1}{1 - \gamma_1}, \quad \gamma_1 := \frac{\log |r_1|}{\log |s_1|}.$$

By using this and comparing Katsurada's bound [6] to our measure we see that they are the same in this special case. Our result also generalizes Theorem 1 of the recent paper [7], where the special case  $Q(x) \equiv 1$  giving the Tschakaloff function was treated both in the archimedean and  $p$ -adic case. On the other hand, we assume  $n < d$ , and therefore our theorem does not apply, e.g., to the important  $q$ -exponential function case  $P(x) = x$ ,  $Q(x) = 1 - qx$ . We note that there are qualitative linear independence results containing also the case  $n = d$  and more general  $Q(x) \in K[x]$ , in particular see [1, 2] and [3]. Also a quantitative result in this more general case for

$$A + \sum_{t=1}^D B^{(t)} f(\alpha_t)$$

is obtained in [11] and [13]. If we compare these results to our theorem in the case  $n < d$  and  $\gamma = 1$ , we see that the dependence of our  $\theta = c(d)D$  on  $D$  is better than  $c_1(d)D^3$  in [11] or  $c_2(d)D^2$  in [13].

Note that  $\gamma \geq 1$  always, and  $\gamma = 1$ , e.g., in the following important cases:  $K = \mathbb{Q}$  or an imaginary quadratic number field,  $v$  is infinite and  $q^{-1}$  is an integer in  $K$ ;  $K = \mathbb{Q}$ ,  $v = p$ , and  $q = p^l$  with some positive integer  $l$ ;  $K = \mathbb{Q}(q)$ , where  $q^{-1}$  is a so-called  $PV$ -number (see [9], p. 3). Clearly the inequality (5) holds in all these cases.

Further, since  $\vartheta_z J_z = J_z \vartheta_z$  and

$$\vartheta_z^u = \sum_{k=0}^u a_{uk} z^k \left( \frac{d}{dz} \right)^k$$

for some integers  $a_{uk}$  with  $a_{uu} = 1$  (see [6], p. 451), our theorem implies an analogous result for linear forms, where  $f^{<u>}(\alpha_t q^p)$  are replaced by  $f^{(u)}(\alpha_t q^p)$ .

The following proof of our theorem is a generalization of [7]. It is based on explicit Padé-approximation constructions given by Katsurada [6] and the use of absolute height along the lines of [4] and [11].

## 2. Padé approximations

We prove Theorem 1 by applying the Padé approximations of the second kind for the functions

$$f^{<u>}(\alpha_t q^p z) = (\vartheta_z^u J_z^p)(f(\alpha_t z)),$$

where  $1 \leq t \leq D$ ,  $0 \leq p < d$ ,  $0 \leq u < U$ . These Padé approximations are obtained in Katsurada [6], Lemma 1, which immediately implies the following lemma.

**Lemma 1.** *Let  $l, \lambda \in \mathbb{N}$  be large parameters defined later and let  $A_{l,\lambda}(z)$  be the polynomial*

$$A_{l,\lambda}(z) := \sum_{i=0}^L z^{L-i} \sigma_{i,l}^{(U)} q^{-d(i+\lambda)} \prod_{j=0}^{i+\rho-L-1} Q(q^j), \quad (9)$$

where  $L := DUl$ ,  $\rho := \lfloor \frac{l}{d} \rfloor + L + \lambda - 1$  and  $\sigma_{i,l}^{(U)}$  are defined by the identity

$$\prod_{t=1}^D (\alpha_t - \omega; q^{-1})_l^U = \sum_{i=0}^L \sigma_{i,l}^{(U)} \omega^i, \quad (10)$$

where we write

$$(a + b; c)_k = \begin{cases} (a + b)(a + bc) \cdots (a + bc^{k-1}), & \text{if } k \in \mathbb{Z}_+, \\ 1, & \text{if } k = 0. \end{cases}$$

Furthermore, let

$$B_{l,\lambda}^{(p,t,u)}(z) := \sum_{k=0}^{L+\lambda-1} E_k^{(p,t,u)} z^k, \quad (11)$$

where  $E_k^{(p,t,u)}$ ,  $k = 0, 1, 2, \dots$ , are given by

$$\begin{aligned} E_k^{(p,t,u)} := & \sum_{\substack{i=0 \\ i+k-L \geq 0}}^L \sigma_{i,l}^{(U)} (i + k - L)^u (\alpha_t q^p)^{i+k-L} \\ & \times q^{d\{({}^{i+k-L}) - ({}^{i+\lambda})\}} \frac{\prod_{j=0}^{i+\rho-L-1} Q(q^j)}{\prod_{j=0}^{i+k-L-1} Q(q^j)}. \end{aligned} \quad (12)$$

For all  $1 \leq t \leq D, 0 \leq p < d$  and  $0 \leq u < U$  we then have

$$A_{l,\lambda}(z) f^{<u>}(\alpha_t q^p z) - B_{l,\lambda}^{(p,t,u)}(z) = \sum_{k=\rho+1}^{\infty} E_k^{(p,t,u)} z^k =: R_{l,\lambda}^{(p,t,u)}(z). \quad (13)$$

In order to make our considerations successful we need to find estimates for the approximation polynomials  $A_{l,\lambda}(z)$  and  $B_{l,\lambda}^{(p,t,u)}(z)$ . Note, that here and in the sequel we denote by  $c_1, c_2, \dots$  effective positive constants that are independent of  $l$  and  $\lambda$ .

**Lemma 2.** All the coefficients of  $P(l, \lambda, q)A_{l,\lambda}(z)$  and  $P(l, \lambda, q)B_{l,\lambda}^{(p,t,u)}(z)$  are polynomials in  $\mathbb{Z}[q^{-1}, \underline{\alpha}, \underline{b}]$  of degrees  $\leq DUl + \lambda$  in  $\underline{\alpha}$ , of degrees  $\leq \rho n$  in  $\underline{b}$  and of degrees  $\leq e(l, \lambda) + f(l, \lambda) + c_1(l + \lambda)$  in  $q^{-1}$ , where

$$\begin{aligned} f(l, \lambda) &:= (n(1 + DUn) - N) \frac{l^2}{2d^2} + \frac{n}{d} \lambda l, \\ e(l, \lambda) &:= \{(dD^2U^2 + DU)l^2 + 2dDUl\lambda + d\lambda^2\}/2, \\ P(l, \lambda, q) &:= q^{-f(l, \lambda) - c_2(l + \lambda)} (1 - q; q)_{\lfloor l/d \rfloor}^{-N}, \end{aligned} \quad (14)$$

and we have denoted  $\underline{\alpha} = (\alpha_1, \dots, \alpha_D)$ ,  $\underline{b} = (b_{N+1}, \dots, b_n)$ . Further, for any valuation  $w$  of  $K$  we have

$$\begin{aligned} & \max \{ |P(l, \lambda, q) A_{l, \lambda}(z)|_w, |P(l, \lambda, q) B_{l, \lambda}^{(p, t, u)}(z)|_w \} \\ & \leq c_3^{\delta(l+\lambda)} \max \{ 1, |q|_w^{-1} \}^{e(l, \lambda) + f(l, \lambda) + c_1(l+\lambda)} \\ & \quad \times \max \{ 1, |\underline{b}|_w \}^{\rho n} \left( \max \{ 1, |\underline{\alpha}|_w \} \max \{ 1, |z|_w \} \right)^{DUl+\lambda}, \end{aligned} \quad (15)$$

where

$$\delta = \begin{cases} 1, & \text{if } w | \infty, \\ 0, & \text{if } w \text{ is finite.} \end{cases}$$

*Proof.* For all  $0 \leq i \leq L$ ,  $0 \leq k \leq L + \lambda + 1$  we have

$$\begin{aligned} E_k^{(p, t, u)} &= \sum_{\substack{i=0 \\ i+k-L \geq 0}}^L \sigma_{i, l}^{(U)} (i+k-L)^u (\alpha_t q^p)^{i+k-L} q^d \{ \binom{i+k-L}{2} - \binom{i+\lambda}{2} \} \\ &\quad \times \prod_{j=1}^N (1 - q^{\beta_j + i + k - L}; q)_{\rho-k} \prod_{j=N+1}^N (1 - b_j q^{i+k-L}; q)_{\rho-k}. \end{aligned} \quad (16)$$

It is well known (see [10]) that

$$(\alpha_t - \omega; q^{-1})_l = \sum_{j=0}^l (-1)^j q^{-jl} \begin{bmatrix} l \\ j \end{bmatrix}_q q^{\binom{j+1}{2}} \alpha_t^{l-j} \omega^j,$$

where the  $q$ -binomial coefficient  $\begin{bmatrix} l \\ j \end{bmatrix}_q$  is a polynomial in  $\mathbb{Z}[q]$  of degree  $j(l-j)$ 

and length  $\leq 2^l$  by [5] and [8]. Therefore the identity (10) implies

$$\sigma_{i, l}^{(U)} = (-1)^i q^{-il} S_{i, l}^{(U)} \quad (17)$$

with

$$S_{i, l}^{(U)} = \sum_{\substack{\nu_1 + \dots + \nu_{DU} = i \\ 0 \leq \nu_j \leq l}} \begin{bmatrix} l \\ \nu_1 \end{bmatrix}_q \dots \begin{bmatrix} l \\ \nu_{DU} \end{bmatrix}_q q^{(\nu_1 + 1) + \dots + (\nu_{DU} + 1)} \prod_{t=1}^D \alpha_t^{Ul - (\nu_{(t-1)U+1} + \dots + \nu_t U)}$$

This  $S_{i, l}^{(U)}$  is a polynomial in  $\mathbb{Z}[q, \alpha_1, \dots, \alpha_D]$  satisfying the conditions

$$\deg_{\underline{\alpha}} S_{i, l}^{(U)} \leq DUl - i, \quad \text{ord}_q S_{i, l}^{(U)} \geq \frac{i^2}{2DU} + \frac{i}{2}, \quad \deg_q S_{i, l}^{(U)} \leq li - \frac{i^2}{2DU} + \frac{i}{2}. \quad (18)$$

Furthermore, in (16) we have

$$\begin{aligned} \prod_{j=1}^N (1 - q^{\beta_j + i + k - L}; q)_{\rho-k} &= \prod_{j=1}^N \left\{ \begin{bmatrix} \beta_j + i + \rho - L - 1 \\ \beta_j + i + k - L - 1 \end{bmatrix}_q \right. \\ &\quad \left. \times (1 - q^{\lfloor l/d \rfloor + 1}; q)_{\rho-k - \lfloor l/d \rfloor} (1 - q; q)_{\lfloor l/d \rfloor} \right\}, \end{aligned}$$

since  $\rho - k \geq \lfloor l/d \rfloor, 0 \leq k \leq L + \lambda - 1$ . By (9) the numerator of each coefficient of  $A_{l,\lambda}(z)$  contains the factor

$$\prod_{j=0}^{i+\rho-L-1} Q(q^j) = \prod_{j=1}^N (1 - q^{\beta_j}; q)_{i+\rho-L} \prod_{j=N+1}^n (1 - b_j; q)_{i+\rho-L},$$

where  $0 \leq i \leq L$ , and by similar considerations as above we see that

$$\begin{aligned} \prod_{j=1}^N (1 - q^{\beta_j}; q)_{i+\rho-L} &= \prod_{j=1}^N \left\{ \begin{bmatrix} \beta_j + i + \rho - L - 1 \\ \beta_j - 1 \end{bmatrix}_q \right. \\ &\quad \times (1 - q^{\lfloor l/d \rfloor + 1}; q)_{i+\rho-L - \lfloor l/d \rfloor} (1 - q; q)_{\lfloor l/d \rfloor} \left. \right\}, \end{aligned}$$

since now  $i + \rho - L \geq \lfloor l/d \rfloor + \lambda, 0 \leq i \leq L$ . Therefore we can cancel the common factor  $(1 - q; q)_{\lfloor l/d \rfloor}^N$  from every coefficient of  $A_{l,\lambda}(z)$  and  $B_{l,\lambda}^{(p,t,u)}(z)$ .

In this case  $(1 - q; q)_{\lfloor l/d \rfloor}^{-N} E_k^{(p,t,u)}$  may be presented as a sum of the form  $\sum_j e_j q^j$ , where  $e_j \in K$ . The largest power of  $q$  in this sum has an upper bound (we have  $0 \leq i \leq L, 0 \leq k \leq L + \lambda - 1, 0 \leq i + k - L \leq L + \lambda - 1$ )

$$\begin{aligned} &-il + d \binom{i+k-L}{2} - d \binom{i+\lambda}{2} + p(i+k-L) + \deg_q S_{i,l}^{(U)} \\ &+ \sum_{j=1}^N \left( (\rho - k)(\beta_j + i + k - L - 1) + \binom{\rho - k + 1}{2} - \binom{\lfloor l/d \rfloor + 1}{2} \right) \\ &+ \sum_{j=N+1}^n \left( \binom{i + \rho - L}{2} - \binom{i + k - L}{2} \right) \\ &\leq -\frac{n}{2}(i + \lambda)^2 - \frac{i^2}{2DU} + \frac{n}{2}(i + \rho - L)^2 - N \frac{l^2}{2d^2} + c_2(l + \lambda) \\ &\leq (n(1 + DUn) - N) \frac{l^2}{2d^2} + \frac{n}{d} \lambda l + c_2(l + \lambda) = f(l, \lambda) + c_2(l + \lambda). \end{aligned}$$

Furthermore, the smallest power of  $q$  in  $(1 - q; q)_{\lfloor l/d \rfloor}^{-N} E_k^{(p,t,u)}$  is at least

$$\begin{aligned} \text{ord}_q S_{i,l}^{(U)} - il + d \binom{i+k-L}{2} - d \binom{i+\lambda}{2} + p(i+k-L) \\ \geq \frac{i^2}{2DU} + \frac{i}{2} - il - \frac{d}{2}(i+\lambda)^2 - c_4(l+\lambda) \geq -e(l, \lambda) - c_4(l+\lambda). \end{aligned}$$

Thus the above estimates together with (9), (11) and (12) give that the coefficients of  $P(l, \lambda, q)A_{l,\lambda}(z)$  and  $P(l, \lambda, q)B_{l,\lambda}^{(p,t,u)}(z)$  are polynomials in  $\mathbb{Z}[q^{-1}, \underline{\alpha}, \underline{b}]$  of degrees  $\leq DUl + \lambda$  in  $\underline{\alpha}$ , of degrees  $\leq \rho n$  in  $\underline{b}$  and of degrees  $\leq e(l, \lambda) + f(l, \lambda) + c_1(l + \lambda)$  in  $q^{-1}$ . This proves the first part of Lemma 2, and the second part follows immediately.  $\square$ 

Our following task is to find an estimate for the  $v$ -adic value of the remainder term  $R_{l,\lambda}^{(p,t,u)}(z)$ , for which we have the following

**Lemma 3.** *For all  $l \geq c_5$  we have*

$$|R_{l,\lambda}^{(p,t,u)}(z)|_v \leq c_6^{l+\lambda} |q|_v^{\lambda l + \frac{1}{2d} l^2} |z|_v^{\rho+1}. \quad (19)$$

*Proof.* If  $v|\infty$ , then Lemma 2 of Katsurada [6] gives our lemma. If  $v$  is finite, then we use a deduction analogous to the proofs of Lemma 3 in [7] and Lemma 4 in [12]. For shortness we denote  $b_j := q^{\beta_j}$ ,  $j = 1, \dots, N$ . By (9) and (10) we then have

$$\begin{aligned} |R_{l,\lambda}^{(p,t,u)}(z)|_v &\leq \max_{k \geq \rho+1} |E_k^{(p,t,u)} z^k|_v \\ &\leq \max_{\substack{k \geq \rho+1 \\ 0 \leq i \leq L}} \left| \sigma_{i,l}^{(U)}(\alpha_t q^p)^{i+k-L} q^{d\{(i+k-L)-(i+\lambda)\}} \right| \frac{z^k}{\prod_{j=1}^n (1 - b_j q^{i+\rho-L}; q)_{k-\rho}} \Big|_v \\ &\leq \max_{\substack{0 \leq i \leq L}} \left| \sigma_{i,l}^{(U)}(\alpha_t q^p)^{i+\lfloor l/d \rfloor + \lambda} q^{d\{(i+\lfloor l/d \rfloor + \lambda)-(i+\lambda)\}} \right| z^{\rho+1} \Big|_v \times \\ &\quad \max_{k \geq \rho+1} \left| (\alpha_t q^p z)^{k-(\rho+1)} q^{d\{(i+k-L)-(i+\lfloor l/d \rfloor + \lambda)\}} \right| \frac{1}{\prod_{j=1}^n (1 - b_j q^{i+\rho-L}; q)_{k-\rho}} \Big|_v. \end{aligned}$$

Here the product in the denominator has  $v$ -adic value 1, since  $0 < |q|_v < 1$  and for all  $l$  large enough we have  $|b_j q^{i+\lfloor l/d \rfloor + \lambda-1}|_v < 1$ . Therefore Lemma 3 now follows completely analogously to the proof of Lemma 3 in [7].  $\square$ 

We also need the following lemma, which is proved in Katsurada [6], pp. 457–459, see also [10], pp. 35–37, to prove our Theorem 1.

**Lemma 4.** *Let  $I := dDU$  and  $\eta > 0$  a real number to be fixed later. We set  $l_i = l+di$  and  $\lambda_i = \lfloor \eta l \rfloor - idDU - i$ , where  $i = 0, 1, \dots, I$ . Then for all  $l \geq c_7$  the determinant*

$$\Delta_l(z) := \begin{vmatrix} A_{l_0,\lambda_0}(z) & B_{l_0,\lambda_0}^{(0,1,0)}(z) & \cdots & B_{l_0,\lambda_0}^{(d-1,D,U-1)}(z) \\ A_{l_1,\lambda_1}(z) & B_{l_1,\lambda_1}^{(0,1,0)}(z) & \cdots & B_{l_1,\lambda_1}^{(d-1,D,U-1)}(z) \\ \vdots & \vdots & \ddots & \vdots \\ A_{l_I,\lambda_I}(z) & B_{l_I,\lambda_I}^{(0,1,0)}(z) & \cdots & B_{l_I,\lambda_I}^{(d-1,D,U-1)}(z) \end{vmatrix} = z^J \delta(z)$$

with certain  $J \in \mathbb{N}$  and  $\delta(z) \in K[z]$  with  $\delta(0) \neq 0$  and of degree

$$\deg \delta(z) < \binom{dDU+1}{2}.$$

Lemma 3 allows us to multiply the equation (13) by  $P(l, \lambda, q) = q^{-f(l,\lambda)-c_2(l+\lambda)} (1-q; q)_{\lfloor l/d \rfloor}^{-N}$  to get an equation

$$\overline{A}_{l,\lambda}(z) f^{<u>}(\alpha_t q^p z) - \overline{B}_{l,\lambda}^{(p,t,u)}(z) = \sum_{k=\rho+1}^{\infty} P(l, \lambda, q) E_k^{(p,t,u)} z^k =: \overline{R}_{l,\lambda}^{(p,t,u)}(z), \quad (20)$$

where we denote  $\overline{A}_{l,\lambda}(z) := P(l, \lambda, q)A_{l,\lambda}(z)$ ,  $\overline{B}_{l,\lambda}^{(p,t,u)}(z) := P(l, \lambda, q)B_{l,\lambda}^{(p,t,u)}(z)$  and  $\overline{R}_{l,\lambda}^{(p,t,u)}(z) := P(l, \lambda, q)R_{l,\lambda}^{(p,t,u)}(z)$ . Furthermore, the division by  $(1 - q; q)_{\lfloor l/d \rfloor}^{-N}$  has no effect on the estimate of  $|R_{l,\lambda}^{(p,t,u)}(z)|_v$  in Lemma 3, since  $|(1 - q; q)_{\lfloor l/d \rfloor}^{-N}|_v = 1$ , if  $v$  is finite, and

$$\left| \frac{1}{(1 - q; q)_{\lfloor l/d \rfloor}^N} \right|_v \leq \left( \frac{1}{1 - |q|_v} \right)^{N\lfloor l/d \rfloor} \leq c_8^l,$$

if  $v|\infty$ . Now we can directly apply formula (15) of Lemma 2 and also restate formula (19) of Lemma 3 as

$$|\overline{R}_{l,\lambda}^{(p,t,u)}(z)|_v \leq c_9^{l+\lambda} |q|_v^{\lambda l + \frac{1}{2d} l^2 - f(l, \lambda)} |z|_v^{\rho+1}, \quad (21)$$

where  $\lambda l + \frac{1}{2d} l^2 - f(l, \lambda) > 0$ , if we choose  $\lambda = \lfloor \eta l \rfloor - c_{10}$  (as in Lemma 4) with

$$\eta > \frac{1}{2d(d - n)} (n(1 + nDU) - N - 1). \quad (22)$$

### 3. Proof of Theorem 1

In this section we shall prove Theorem 1. We consider a linear form

$$L := A + \sum_{p=0}^{d-1} \sum_{t=1}^D \sum_{u=0}^{U-1} B^{(p,t,u)} f^{<u>}(\alpha_t q^p) \quad (23)$$

where  $\underline{V} = (A, B^{(0,1,0)}, \dots, B^{(d-1,D,U-1)}) \in K^{dDU+1}$ ,  $\underline{V} \neq \underline{0}$ . Lemma 4 tells us that the number of zeros of  $\Delta_l(z)$  different from  $z = 0$  is less than  $\binom{dDU+1}{2}$ , and in our proof we shall use a point  $z_0 \neq 0$ , for which  $\Delta_l(z_0) \neq 0$ . In order to work at such a point we shall iterate the functional equation (3)  $k \in \mathbb{N}$  times by the operator  $J_z$ .

We denote  $P(x) = x^d$  and  $Q(x) = 1 + q_1 x + \dots + q_n x^n$ ,  $n < d$ , and then (3) implies

$$\{1 + q_1 q^{-1} J_z + \dots + q_n q^{-n} J_z^n - z J_z^d\} f(z) = Q(q^{-1}),$$

which leads us to an equation

$$z f(q^d z) = -Q(q^{-1}) + f(z) + a_1 f(qz) + \dots + a_n f(q^n z), \quad (24)$$

where  $a_j = q_j/q^j$ ,  $j = 1, \dots, n$ . This equation gives us a matrix representation

$$J_z F(z) = \mathcal{A}(z) F(z), \quad (25)$$

where  $F(z) = (1, f(z), f(zq), \dots, f(zq^{d-1}))^T$  and

$$\mathcal{A}(z) = \begin{pmatrix} 1 & 0 & 0 & \cdots & 0 & \cdots & 0 \\ 0 & 0 & 1 & \cdots & 0 & \cdots & 0 \\ 0 & 0 & 0 & \cdots & 0 & \cdots & 0 \\ \vdots & & \vdots & \ddots & \vdots & & \vdots \\ 0 & 0 & 0 & \cdots & & & 1 \\ -z^{-1}Q(q^{-1}) & z^{-1} & a_1z^{-1} & \cdots & a_nz^{-1} & \cdots & 0 \end{pmatrix}. \quad (26)$$

Then we clearly have  $\det(J_z^k \mathcal{A}(z)) = (-1)^{d+3}q^{-k}z^{-1} \neq 0$  for all  $k \in \mathbb{N}$ . By (25) we get

$$J_z^k F(z) = \mathcal{B}_k(z)F(z), \quad (27)$$

where  $\mathcal{B}_k(z) := J_z^{k-1} \mathcal{A}(z) \cdots J_z \mathcal{A}(z) \mathcal{A}(z) F(z)$  and therefore we have  $\det \mathcal{B}_k(z) = (-1)^{k(d-1)}q^{-k(k-1)/2}z^{-k} \neq 0$ . Then  $\mathcal{B}_k(z)$  is an invertible matrix and, by (27), we have

$$F(z) = \mathcal{C}_k(z)J_z^k F(z), \quad (28)$$

where  $\mathcal{C}_k(z) = \mathcal{B}_k(z)^{-1}$ . In particular,

$$C_1(z) = \mathcal{A}(z)^{-1} = \begin{pmatrix} 1 & 0 & 0 & \cdots & 0 & \cdots & 0 & 0 \\ Q(q^{-1}) & -a_1 & -a_2 & \cdots & -a_n & \cdots & 0 & z \\ 0 & 1 & 0 & \cdots & 0 & \cdots & 0 & 0 \\ 0 & 0 & 1 & \cdots & 0 & \cdots & 0 & 0 \\ \vdots & & & & & \ddots & & \vdots \\ 0 & 0 & 0 & \cdots & 0 & \cdots & 1 & 0 \end{pmatrix}. \quad (29)$$

By (24) or (29) we obtain

$$f(z) = Q(q^{-1}) - a_1 f(qz) - \cdots - a_n f(q^n z) + z f(q^d z). \quad (30)$$

We apply  $u$  times ( $0 \leq u < U$ ) the operator  $\vartheta_z = z \frac{d}{dz}$  to (30) to obtain

$$\begin{aligned} f^{<u>}(z) &= \delta_{u,0}Q(q^{-1}) - a_1 f^{<u>}(qz) - \cdots - a_{d-1} f^{<u>}(q^{d-1}z) \\ &+ \sum_{i=0}^u \binom{u}{i} z f^{<i>}(q^d z), \end{aligned} \quad (31)$$

where  $a_j = 0$  for all  $j > n$ . Let us consider a linear form

$$L = A + \sum_{p=0}^{d-1} \sum_{u=0}^{U-1} B^{(p,u)} f^{<u>}(q^p \alpha),$$

where at least one  $B^{(p,u)} \neq 0$ , and denote  $r := \max\{u \mid \exists p \text{ such that } B^{(p,u)} \neq 0\}$ . By applying (31) we then obtain

$$\begin{aligned} L &= A + \sum_{p=0}^{d-1} \sum_{u=0}^{r-1} B^{(p,u)} f^{<u>}(q^p \alpha) + B^{(0,r)} \sum_{u=0}^{r-1} \binom{r}{u} \alpha f^{<u>}(q^d \alpha) \\ &\quad + \sum_{p=0}^{d-2} \left( B^{(p+1,r)} - a_{p+1} B^{(0,r)} \right) f^{<r>}(q^{p+1} \alpha) \\ &\quad + B^{(0,r)} \alpha f^{<r>}(q^d \alpha) + \delta_{r,0} B^{(0,r)} Q(q^{-1}) \\ &= (*) + \sum_{p=0}^{d-1} \tilde{B}^{(p,r)} f^{<r>}(q^{p+1} \alpha), \end{aligned} \tag{32}$$

where  $\tilde{B}^{(p,r)} = B^{(p+1,r)} - a_{p+1} B^{(0,r)}$ ,  $0 \leq p \leq d-2$ , and  $\tilde{B}^{(d-1,r)} = B^{(0,r)} \alpha$  and  $(*)$  contains the derivatives of order  $< r$ . If  $B^{(0,r)} = 0$ , then  $B^{(p+1,r)} \neq 0$  for some  $0 \leq p \leq d-2$ , and  $\tilde{B}^{(p,r)} \neq 0$ . Furthermore, if  $B^{(0,r)} \neq 0$ , then  $\tilde{B}^{(d-1,r)} \neq 0$ . So also in this case at least one of  $\tilde{B}^{(p,r)} \neq 0$ .

By using (28) we may transform our linear form (23) into

$$L := \tilde{A} + \sum_{p=0}^{d-1} \sum_{t=1}^D \sum_{u=0}^{U-1} \tilde{B}^{(p,t,u)} f^{<u>}(\alpha_t q^{p+k}), \tag{33}$$

where  $\underline{W} := (\tilde{A}, \tilde{B}^{(0,1,0)}, \dots, \tilde{B}^{(d-1,D,U-1)}) \in K^{dDU+1}$ . Furthermore, the above consideration implies  $\underline{W} \neq \underline{0}$ .

By Lemma 4 there exists  $k \in \mathbb{N}$ ,  $0 \leq k \leq \binom{dDU+1}{2}$ , such that

$$\Delta_l(q^k) \neq 0. \tag{34}$$

Since the bounds for  $k$  are independent of  $l$  and  $\lambda$ , we have

$$|\underline{W}|_w \leq |\underline{\gamma}_1|_w |\underline{V}|_w \tag{35}$$

for any place  $w$  of  $K$ , where the coordinates of  $\underline{\gamma}_1$  are in  $K$  and do not depend on  $l$  and  $\lambda$ . Similarly,

$$|\underline{V}|_w \leq |\underline{\gamma}_2|_w |\underline{W}|_w \tag{36}$$

with  $\underline{\gamma}_2$  as  $\underline{\gamma}_1$  above.

According to Lemma 4 we choose  $l_i = l + di$  and  $\lambda_i = \lfloor \eta l \rfloor - idDU - i$ , where  $i = 0, 1, \dots, I$ , and  $\eta > 0$  is a parameter to be chosen appropriately later. The equality (33) combined with (20) gives

$$\overline{A}_{l_i, \lambda_i}(q^k) L = L_i + \sum_{p=0}^{d-1} \sum_{t=1}^D \sum_{u=0}^{U-1} \tilde{B}^{(p,t,u)} \overline{R}_{l_i, \lambda_i}^{(p,t,u)}(q^k),$$

where

$$L_i = \tilde{A} \overline{A}_{l_i, \lambda_i}(q^k) + \sum_{p=0}^{d-1} \sum_{t=1}^D \sum_{u=0}^{U-1} \tilde{B}^{(p,t,u)} \overline{B}_{l_i, \lambda_i}^{(p,t,u)}(q^k) \in K \tag{37}$$

for all  $i = 0, 1, \dots, I$ . The condition (34) implies the existence of  $i$ ,  $0 \leq i \leq I$ , such that  $L_i \neq 0$ . We fix such an  $i$  and denote

$$R_i = \sum_{p=0}^{d-1} \sum_{t=1}^D \sum_{u=0}^{U-1} \tilde{B}^{(p,t,u)} \overline{R}_{l_i, \lambda_i}^{(p,t,u)}(q^k)$$

to obtain an equality

$$\overline{A}_{l_i, \lambda_i}(q^k)L = L_i + R_i. \quad (38)$$

Completely analogously to the proof of Theorem 1 of [7] we can now deduce, using Lemmas 2 and 3, (21) and the product formulae, that the inequality

$$|L_i|_v \leq 2^\delta |R_i|_v, \quad (39)$$

now implies

$$\log h(\underline{Y}) + c_{11}l \geq \frac{s_v}{2s} Y(\eta) l^2 \left\{ 1 - \gamma + \gamma \frac{X(\eta)}{Y(\eta)} \right\} \log |q^{-1}|_v,$$

where

$$X(\eta) = 1 - d^{-1}(n + n^2 DU - N) + 2(d - n)\eta,$$

$$Y(\eta) = 1 + dDU + d^2 D^2 U^2 + 2d(1 + dDU)\eta + d^2 \eta^2.$$

We now fix  $\eta = \eta_0 > 0$  to give a maximal value for  $\Gamma(\eta) := X(\eta)/Y(\eta)$ . These values appear to be

$$\eta = \eta_0 := \frac{1}{2d(d-n)} \left\{ n(1 + nDU) - N - d + \sqrt{\tilde{M}} \right\}, \quad (40)$$

$$\Gamma = \Gamma(\eta_0) := \frac{1}{d} \frac{2(d-n)^2}{((1 + 2dDU)(d-n) + n^2 DU - N) + \sqrt{\tilde{M}}} = \frac{1}{M},$$

where  $M$  and  $\tilde{M}$  are defined in (6) and (7). We note, that this value  $\eta_0$  satisfies the bound (22), since by (7) we now have  $-d + \sqrt{\tilde{M}} > -1$ . Furthermore, by denoting  $Y = Y(\eta_0)$  we obtain

$$\log h(\underline{Y}) + c_{11}l \geq \frac{s_v}{2s} Y l^2 (1 - \gamma(1 - \Gamma)) \log |q^{-1}|_v. \quad (41)$$

To fix our parameter  $l$  we note that

$$\Lambda := \frac{s_v}{2s} Y (1 - \gamma(1 - \Gamma)) \log |q^{-1}|_v > 0$$

by (5), and define

$$l := \left\lfloor ((1 + \varepsilon) \log H / \Lambda)^{1/2} \right\rfloor + 1,$$

where  $H = \max\{h(\underline{Y}), H_0\}$  choosing  $H_0$  large enough to give  $l \geq c_5$ . Then, if (39) holds, (41) and the above choice of  $l$  imply

$$\log H + c_{12} \sqrt{\log H} \geq \log H + c_{11}l \geq \Lambda l^2 \geq (1 + \varepsilon) \log H,$$

which is impossible if  $H_0 = c_{13}$  is sufficiently large. Therefore, with such  $H_0$ ,

$$|L_i|_v > 2^\delta |R_i|_v.$$

Now (38) gives us an inequality

$$|\overline{A}_{l_i, \lambda_i}(q^k)L|_v \geq |L_i|_v/2^\delta.$$

This inequality together with Lemma 2 imply

$$\begin{aligned} \frac{s_v}{s} \log |L|_v &\geq \frac{s_v}{s} \left( \log |L_i|_v - \delta \log 2 \right) - \frac{s_v}{s} \log |\overline{A}_{l_i, \lambda_i}(q^k)|_v \\ &= - \sum_{w \neq v} \frac{s_w}{s} \log |L_i|_w - \frac{s_v}{s} \delta \log 2 - \frac{s_v}{s} \log |\overline{A}_{l_i, \lambda_i}(q^k)|_v \\ &> - (e(l_i, \lambda_i) + f(l_i, \lambda_i)) \log h(q^{-1}) - \log h(\underline{V}) + \frac{s_v}{s} \log_+ |\underline{V}|_v - c_{14}l \\ &> - \frac{1}{2} Y(1 - \Gamma) l^2 \log h(q^{-1}) - \log H + \frac{s_v}{s} \log_+ |\underline{V}|_v - c_{15}l \\ &\geq - ((1 - \gamma(1 - \Gamma))^{-1} + c_{16}\varepsilon) \log H + \frac{s_v}{s} \log_+ |\underline{V}|_v. \end{aligned}$$

Since  $\Gamma$  satisfies (40), we immediately get the bound of Theorem 1.

## References

- [1] M. Amou and K. Väänänen, *Linear independence of the values of  $q$ -hypergeometric series and related functions*, The Ramanujan Journal **9** (**3**) (2005), 317–339.
- [2] Y. André, *Séries Gevrey de type arithmétique, II*, Annals of Mathematics **151** (2000), 741–756.
- [3] J.-P. Bézivin, *Indépendance linéaire des valeurs des solutions transcendantes de certaines équations fonctionnelles*, Manuscripta Math. **61** (1988), 103–129.
- [4] P. Bundschuh and K. Väänänen, *Arithmetical investigations of a certain infinite product*, Compositio Math. **91** (1994), 175–199.
- [5] A. O. Gelfond, *Differenzenrechnung*, VEB Deutscher Verlag der Wissenschaften, Berlin, 1958.
- [6] M. Katsurada, *Linear independence measures for the values of Heine series*, Math. Ann. **284** (1989), 449–460.
- [7] L. Koivula, O. Sankilampi and K. Väänänen *A linear independence measure for the values of Tschakaloff function and an application*, JP Journal of Algebra, Number Theory and Applications **6** (**1**) (2006), 85–101.
- [8] A. Yu. Popov, *Approximation of values of some infinite products (Russian)*, Vestnik Moskov. Univ. Ser. I Mat. Mekh. **6** (1990), 3–6.
- [9] R. Salem, *Algebraic numbers and Fourier analysis*, D.C. Heath Company, Boston, 1963.
- [10] Th. Stihl, *Arithmetische Eigenschaften spezieller Heinescher Reihen*, Math. Ann. **268** (1984), 21–41.
- [11] K. Väänänen, *On the linear independence of the values of generalized Heine series*, Math. Ann. **325** (2003), 123–136.
- [12] K. Väänänen and R. Wallisser, *A Linear independence measure for certain  $p$ -adic numbers*, J. Number Theory **39** (1991), 225–236.
- [13] K. Väänänen and W. Zudilin, *Baker-type estimates for linear forms in the values of  $q$ -series*, Canad. Math. Bull. **48** (**1**) (2005), 147–160.

Olli Sankilampi and Keijo Väänänen  
Department of Mathematical Sciences  
University of Oulu  
P.O. Box 3000  
FIN-90014 Oulu  
Finland  
e-mail: [osankila@sun3.oulu.fi](mailto:osankila@sun3.oulu.fi)  
[keijo.vaananen@oulu.fi](mailto:keijo.vaananen@oulu.fi)