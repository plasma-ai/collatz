## ON THE LINEAR INDEPENDENCE MEASURE OF LOGARITHMS OF RATIONAL NUMBERS

QIANG WU

ABSTRACT. In this paper we give a general theorem on the linear independence measure of logarithms of rational numbers and, in particular, the linear independence measure of  $1, \log 2, \log 3, \log 5$  and of  $1, \log 2, \log 3, \log 5, \log 7$ . We also give a method to search for polynomials of smallest norm on a real interval  $[a, b]$  which may be suitable for computing or improving the linear independence measure of logarithms of rational numbers.

### 1. INTRODUCTION

For an irrational real number  $\alpha$ , the real number  $\mu > 0$  is said to be an irrationality measure of  $\alpha$  if, for any  $\varepsilon > 0$ , there exists  $q_0 = q_0(\varepsilon) > 0$ , such that

$$(1.1) \quad |\alpha - p/q| \geq q^{-\mu-\varepsilon}$$

for all integers  $p$  and  $q$  with  $q > q_0$ . If  $q_0(\varepsilon)$  is effectively computable, we say that  $\mu$  is an effective irrationality measure of  $\alpha$ . The minimum of these numbers  $\mu$  is denoted by  $(\mu)\alpha$ .

In the same way if  $\alpha_0, \alpha_1, \dots, \alpha_n$  are real numbers linearly independent over  $\mathbb{Q}$ , we say that  $\nu > 0$  is a linear independence measure of  $\alpha_0, \alpha_1, \dots, \alpha_n$  if for any  $\varepsilon > 0$  there exists  $H_0 = H_0(\varepsilon) > 0$  such that

$$(1.2) \quad |p\alpha_0 + q_1\alpha_1 + \dots + q_n\alpha_n| \geq H^{-\nu-\varepsilon}$$

for all integers  $p, q_1, \dots, q_n$ , with  $H = \max\{|q_1|, \dots, |q_n|\} \geq H_0$ .

The minimum of these numbers  $\nu$  is denoted by  $\nu(\alpha_0, \alpha_1, \dots, \alpha_n)$ . We remark that, with this notation, we have  $\mu(\alpha) = \nu(1, \alpha) + 1$ . We are interested here in the linear independence (or irrationality) measure of logarithms of rational numbers. Baker [?] gave effective lower bounds of nonvanishing linear forms of logarithms

$$(1.3) \quad \Lambda = \beta_0 + \beta_1 \log \alpha_1 + \dots + \beta_n \log \alpha_n,$$

where  $\alpha_i$  and  $\beta_i$  are algebraic numbers. In the particular case where  $\alpha_i$  are rationals and  $\beta_i$  integers, we obtain linear independence measures (see M. Waldschmidt [WA] or G. Wüstholz and Baker [BW]). However, the linear independence (or irrationality) measures are very large; for example we have  $\mu(\log 2) \leq 10^{22}$ .

In the case of one logarithm, the best irrationality measures are obtained by Siegel's method. For example, the value  $\mu(\log 2) < 3.891399$  was obtained by Rukhadze [RU]. For a more detailed exposition we refer the reader to the paper by Viola [VI].

Received by the editor April 17, 2001 and, in revised form, September 5, 2001.  
2000 *Mathematics Subject Classification.* Primary 11J82, 11J86.

Results on linear independence of logarithms of rational numbers were given by Nikisin [NI] and Danilov [DA] using Padé approximants. In the case of the linear independence of  $1, \log r_1, \log r_2$ , where  $r_1$  and  $r_2$  are rationals, Rhin [RH] showed that the results of Nikisin and Danilov could be improved. In particular he obtained a linear independence measure of  $1, \log 2, \log 3$  less than 7.616 by considering the two integrals

$$(1.4) \quad \int_2^3 \frac{H_n(x)}{x^n} \frac{dx}{n} \quad \text{and} \quad \int_3^4 \frac{H_n(x)}{x^n} \frac{dx}{x},$$

where the polynomial  $H_n$  is of the type  $b_0 \prod_{i=1}^6 Q_i(x)^{[b_i n]}$  and  $b_0, b_1, \dots, b_6$  are positive constants and the polynomials  $Q_i$  are  $Q_1 = x - 2, Q_2 = x - 3, Q_3 = x - 4, Q_4 = 5x - 12, Q_5 = 17x^2 - 102x + 144, Q_6 = 19x^2 - 104x + 144$ . This is the best linear independence measure known for  $1, \log 2, \log 3$ , and it gives the best irrationality measure known of  $\log 3$  (8.616). However, Rhin did not give a theoretical justification for the use of the polynomials  $Q_4, Q_5, Q_6$ . We propose in this paper to give a general method for determining such factors by using the following generalization of the integer transfinite diameter of a real interval.

Let  $f$  be a positive function on the real interval  $[a, b]$  and  $\Delta$  a positive integer. We define

$$(1.5) \quad t_{\mathbb{Z}, (f, \Delta)}([a, b]) = \inf_{p \in I_{n, \Delta}} \max_{x \in [a, b]} (|p(x)|^{1/2n} f(x)),$$

where  $I_{n, \Delta}$  is the set of polynomials of  $\mathbb{Z}[x]$  with degree  $2n$  belonging to the ideal  $(x\mathbb{Z}[x] + \delta\mathbb{Z}[x])^n$ . When  $f(x) = 1$  and  $\Delta = 1$  we get the usual integer transfinite diameter.

We show that the polynomials  $Q_1$  to  $Q_6$  in (1.4) are obtained as factors of polynomials  $P$  of  $I_{n, \Delta}$  having a small degree and a minimal norm. We will use a generalization of the Müntz–Legendre polynomials to calculate these polynomials with a small degree (see also Amoroso [AM1], [AM2], Borwein and Erdelyi [BE], or Flammang, Rhin and Smyth [FRS]).

In Section 2, we give a general theorem on the linear independence measure of logarithms of rational numbers. In Section 3, we prove for  $H = \max_i |q_i|$  sufficiently large

$$\begin{aligned} |p + q_1 \log 2 + q_2 \log 3 + q_3 \log 5| &\geq H^{-15.27049-\varepsilon}, \\ |p + q_1 \log 2 + q_2 \log 3 + q_3 \log 5 + q_4 \log 7| &\geq H^{-256.865-\varepsilon}, \end{aligned}$$

and give other improvements of the linear independence measure of logarithms of rational numbers given by Rhin and Toffin [RT]. In Section 4, we generalize the Müntz–Legendre polynomials and deduce an inequality on the coefficients of the polynomials of small norm on a real interval  $[a, b]$  and we explain how to use algorithm LLL [LLL] and the preceding inequality to calculate for small degrees the polynomial of  $I_{n, \Delta}$  of smallest norm. In Section 5 we explain how to seek polynomials which may be used to improve the linear independence measure of logarithms of rational numbers.

## 2. A GENERAL THEOREM ON THE LINEAR INDEPENDENCE MEASURE OF LOGARITHMS OF RATIONAL NUMBERS

We first prove the following lemma.

**Lemma 1.** *Let  $m \in \mathbb{N}^*$  and  $\gamma_1, \dots, \gamma_m$  be  $m$  real numbers. Suppose that for any  $n \geq 1$  there exist integers  $r_n > 0, p_n^{(1)}, \dots, p_n^{(m)}$  such that if  $\varepsilon_n^{(i)} = r_n \gamma_i - p_n^{(i)}$  ( $1 \leq i \leq m$ ), then  $\varepsilon_n^{(i)} \neq 0$  for  $1 \leq i \leq m$  and*

$$\lim_{n \rightarrow \infty} \frac{1}{n} \log(|r_n|) \leq \sigma, \quad \lim_{n \rightarrow \infty} \frac{1}{n} \log(|\varepsilon_n^{(i)}|) = -\tau^{(i)}, \quad 1 \leq i \leq m,$$

where  $\sigma, \tau^{(i)}$  ( $1 \leq i \leq m$ ) are positive numbers. Let  $\tau = \min_{1 \leq i \leq m} (\tau^{(i)})$ .

If for any  $i \neq j$ ,  $\tau^{(i)} \neq \tau^{(j)}$ , then  $1, \gamma_1, \dots, \gamma_m$  are linearly independent over  $\mathbb{Q}$  and, for any  $\varepsilon > 0$ , there exists a positive integer  $H_0(\varepsilon)$  such that

$$|p + q_1 \gamma_1 + \dots + q_m \gamma_m| \geq H^{\frac{-\sigma}{\tau} - \varepsilon}$$

for all integers  $p, q_i$ , ( $1 \leq i \leq m$ ) with  $H = \max_{1 \leq i \leq m} \{|q_i|\} \geq H_0(\varepsilon)$ .

*Proof.* We may suppose that  $\varepsilon < \tau$ . Let  $\Lambda_m = p + q_1 \gamma_1 + q_2 \gamma_2 + \dots + q_m \gamma_m$  for a fixed integer  $m$ . We can suppose, if necessary by replacing  $m$  by a smaller integer, that  $q_1, q_2, \dots, q_m$  are all nonzero. We have

(2.1)

$$\Lambda_m = p + \sum_{i=1}^m q_i \left( \frac{p_n^{(i)} + \varepsilon_n^{(i)}}{r_n} \right) = \frac{pr_n + \sum_{i=1}^m q_i p_n^{(i)}}{r_n} + \frac{\sum_{i=1}^m q_i \varepsilon_n^{(i)}}{r_n} = \frac{A_n}{r_n} + \frac{\omega_n}{r_n},$$

where

$$A_n = pr_n + \sum_{i=1}^m q_i p_n^{(i)} \quad \text{and} \quad \omega_n = \sum_{i=1}^m q_i \varepsilon_n^{(i)}.$$

We prove that  $1, \gamma_1, \dots, \gamma_m$  are linearly independent over  $\mathbb{Q}$  by induction on  $m$ .

For  $m = 1$  the result is Lemma 3.1 of Hata [HA].

For  $m \geq 2$ , suppose that the lemma is true for  $m - 1$ . Then

$$\Lambda_{m-1} = p + q_1 \gamma_1 + \dots + q_{m-1} \gamma_{m-1} \neq 0.$$

a) If there exists an integer  $n_0$  such that for  $n \geq n_0$ ,  $A_n \in \mathbb{Z}^*$  we have  $|\frac{A_n}{r_n}| \geq \frac{1}{r_n}$ . Since for any  $\varepsilon > 0$  there exists  $n_0(\varepsilon)$  such that for  $n \geq n_0(\varepsilon)$ , we have  $|\omega_n| \leq mHe^{(-\tau+\varepsilon)n}$ , then we can choose  $n_1(\varepsilon)$  such that  $n \geq n_1(\varepsilon)$ ,  $|\omega_n| \leq \frac{1}{2}$ . We have  $|\Lambda_m| \geq |\frac{A_n}{r_n}| - |\frac{\omega_n}{r_n}| \geq \frac{1}{2r_n}$  and then  $1, \gamma_1, \dots, \gamma_m$  are linearly independent over  $\mathbb{Q}$ .

b) If  $A_n = 0$  for an infinite number of integers  $n$ , then  $\Lambda_m = \frac{\omega_n}{r_n}$ . We have  $\Lambda_m = 0$  because  $r_n$  is a positive integer and  $\omega_n \rightarrow 0$  when  $n \rightarrow \infty$ , so  $\omega_n = 0$ , i.e.,  $\sum_{i=1}^m q_i \varepsilon_n^{(i)} = 0$ .

Let  $\tau = \tau^{(l)} = \min_i (\tau^{(i)})$ , so that  $\sum_{i \neq l} q_i \frac{\varepsilon_n^{(i)}}{\varepsilon_n^{(l)}} + q_l = 0$  and, moreover, for all  $i$ ,  $\lim_{n \rightarrow \infty} \frac{1}{n} \log |\varepsilon_n^{(i)}| = -\tau^{(i)}$ . Thus, we have, for any real number  $\theta > 0$  and  $n \geq n(\theta)$ ,  $e^{(-\tau^{(i)}+\theta)n} \geq |\varepsilon_n^{(i)}| \geq e^{(-\tau^{(i)}-\theta)n}$ . Hence for all  $i \neq l$ , there exists an integer  $n_1$  such that for all  $n \geq n_1$ ,  $|\frac{\varepsilon_n^{(i)}}{\varepsilon_n^{(l)}}| \leq e^{(\tau-\tau^{(i)}+2\theta)n}$  with  $2\theta < -\min_{i \neq l} (\tau - \tau^{(i)})$ , and so  $\lim_{n \rightarrow \infty} |\frac{\varepsilon_n^{(i)}}{\varepsilon_n^{(l)}}| = 0$  for all  $i \neq l$ , i.e.,  $\lim_{n \rightarrow \infty} (\sum_{i \neq l} q_i \frac{\varepsilon_n^{(i)}}{\varepsilon_n^{(l)}} + q_l) = q_l$  and so  $q_l = 0$ . Thus we obtain  $\Lambda_{m-1} = \sum_{i \neq l} q_i \gamma_i + p = 0$ , i.e.,  $1, \gamma_1, \dots, \gamma_{m-1}$  are not

linearly independent over  $\mathbb{Q}$ . We have a contradiction. Hence, for any integer  $m$ , if  $\tau^{(i)} \neq \tau^{(j)}$  for  $i \neq j$ ,  $1, \gamma_1, \dots, \gamma_m$  are linearly independent over  $\mathbb{Q}$ .

It is clear, from (b), that the set  $\Omega = \{n \geq 1; A_n \neq 0\}$  is infinite. So for any  $\varepsilon > 0$ , we can define a sufficiently small  $\delta \equiv \delta(\varepsilon) \in ]0, \tau/6[$  satisfying  $\frac{\sigma+\delta}{\tau-3\delta} < \frac{\sigma}{\tau} + \frac{\varepsilon}{2}$ . So there is an integer  $n(\varepsilon) \geq n_0$  such that  $e^{(\sigma-\delta)n} \leq |r_n| \leq e^{(\sigma+\delta)n}$  and  $\max_{1 \leq i \leq m} |\varepsilon_n^{(i)}| \leq e^{-(\tau-\delta)n}$ .

For all  $n \geq n(\varepsilon)$ , we define

$$H_0(\varepsilon) = \min\{N \geq 1 | N^{\frac{\varepsilon}{2}} \geq 2e^{\sigma+\delta}(2m)^{\frac{\sigma+\delta}{\tau-\delta}} \text{ and } N^{\frac{\varepsilon\tau}{4}} \geq (2e^{\sigma+\delta})^{\tau+\sigma} m^{\sigma+\delta}\},$$

$$N(H) = \min\{N > n(\varepsilon) \mid 2mH < e^{(\tau-\delta)N}\},$$

for all  $H > H_0(\varepsilon)$ . Since  $|\omega_n| \leq mHe^{-(\tau-\delta)n}$  for all  $n > n(\varepsilon)$ , we have  $|\omega_n| \leq \frac{1}{2}$  for all  $n \geq N(H)$ ; hence

$$(2.2) \quad |\Lambda| = \left| \frac{A_n + \omega_n}{r_n} \right| \geq \frac{1 - |\omega_n|}{|r_n|} > \frac{1}{2|r_n|} \geq \frac{1}{2}e^{-(\sigma+\delta)n}$$

for any  $n \in \Omega$  with  $n \geq N(H)$  (we have  $|A_n| \geq 1$  if  $A_n \neq 0$ , because  $A_n \in \mathbb{Z}$ ).

Now we consider the following two cases:  $N(H) \in \Omega$  and  $N(H) \notin \Omega$ . In case (1), from the definition of  $N(H)$ , we have  $2mH \geq e^{(\tau-\delta)(N(H)-1)} \implies e^{N(H)} \leq e(2mH)^{\frac{1}{(\tau-\delta)}}$ . Now replacing  $n$  by  $N(H)$  in (2.2), we always have  $A_n \neq 0$ , and so

$$|\Lambda| \geq \frac{1}{2}e^{-(\sigma+\delta)N(H)} \geq \frac{1}{2}e^{-\sigma-\delta}(2m)^{\frac{-\sigma-\delta}{\tau-\delta}}H^{\frac{-\sigma-\delta}{\tau-\delta}} \geq (H_0(\varepsilon))^{\frac{\varepsilon}{2}}H^{-\frac{\sigma}{\tau}-\frac{\varepsilon}{2}} \geq H^{\frac{-\sigma}{\tau}-\varepsilon}.$$

In case (2), let  $M(H)$  be the smallest integer satisfying  $M(H) > N(H)$  and  $M(H) \in \Omega$ . Since  $A_{M(H)-1} = 0$ , we have

$$|\Lambda| = \left| \frac{\omega_{M(H)-1}}{r_{M(H)-1}} \right| \leq mHe^{-(\sigma+\tau-2\delta)(M(H)-1)} \implies e^{M(H)} \leq e\left(\frac{mH}{|\Lambda|}\right)^{\frac{1}{(\sigma+\tau-2\delta)}}.$$

By taking  $n = M(H)$  in (2.2), we obtain

$$|\Lambda| \geq \frac{1}{2}e^{-(\sigma+\delta)M(H)} \geq \frac{1}{2}e^{-(\sigma+\delta)}\left(\frac{|\Lambda|}{mH}\right)^{\frac{\sigma+\delta}{\sigma+\tau-2\delta}},$$

and so

$$\begin{aligned} |\Lambda| &\geq \left(\frac{1}{2}\right)^{\frac{\tau+\sigma-2\delta}{\tau-3\delta}} (e^{-\sigma-\delta})^{\frac{\tau+\sigma-2\delta}{\tau-3\delta}} m^{\frac{-\sigma-\delta}{\tau-3\delta}} H^{\frac{-\sigma-\delta}{\tau-3\delta}} \\ &\geq 2^{\frac{-\tau-\sigma}{\tau-3\tau/6}} (e^{\sigma+\delta})^{\frac{-\tau-\delta}{\tau-3\tau/6}} m^{\frac{-\sigma-\delta}{\tau-3\tau/6}} H^{-\frac{\sigma}{\tau}-\frac{\varepsilon}{2}} \\ &\geq (2^{\tau+\sigma}(e^{\sigma+\delta})^{\tau+\sigma} m^{\sigma+\delta})^{-\frac{2}{\tau}} H^{-\frac{\sigma}{\tau}-\frac{\varepsilon}{2}} \\ &\geq (H_0(\varepsilon))^{\frac{\varepsilon}{2}} H^{-\frac{\sigma}{\tau}-\frac{\varepsilon}{2}} \geq H^{\frac{-\sigma}{\tau}-\varepsilon}. \quad \square \end{aligned}$$

*Remark.* The conclusion of Lemma 1 remains true if we replace the condition “for all  $i \neq j$ ,  $\tau^{(i)} \neq \tau^{(j)}$ ” by “ $1, \gamma_1, \dots, \gamma_m$  are linearly independent over  $\mathbb{Q}$ ”.

We have the following general theorem for the linear independence measure of logarithms of rational numbers.

**Theorem 2.** Let  $1 < a_1 < \dots < a_m$  be  $m$  positive integers and  $\Delta = \gcd(a_1, a_2, \dots, a_m)$ . For any  $n \geq 0$ , let  $H_n$  be a polynomial with integer coefficients,  $H_n \in (\Delta, x)^n \mathbb{Z}[x]$ . For any  $a_i$  ( $1 \leq i < m$ ) we define

$$I_n(a_i, a_{i+1}) = \int_{a_i}^{a_{i+1}} \frac{H_n(x)}{x^n} \frac{dx}{x}.$$

Then define  $D_n = \gcd(1, 2, \dots, \max(n, \deg H_n - n))$ , and  $\lim_{n \rightarrow \infty} \frac{1}{n} \log D_n = K$ , then we have

$$D_n I_n(a_i, a_{i+1}) \in \mathbb{Z} + \mathbb{Z} \log \left( \frac{a_{i+1}}{a_i} \right).$$

Suppose that there exist distinct positive integers  $\tau^{(i)}$  ( $1 \leq i < m$ ) such that

$$-\tau^{(i)} = \lim_{n \rightarrow \infty} \frac{1}{n} \log \left( \max_{a_i \leq x \leq a_{i+1}} \frac{|H_n(x)|}{x^n} \right),$$

and that there exist real numbers  $\rho > 0$  and  $\tau^{(0)} > 0$  such that

$$\tau^{(0)} = \lim_{n \rightarrow \infty} \frac{1}{n} \log \left( \max_{|z|=\rho} \left| \frac{H_n(z)}{z^n} \right| \right).$$

If  $\tau = \min_{1 \leq i \leq m-1} (\tau^{(i)}) > K$ , then for any  $\varepsilon > 0$ , there exist a positive integer  $H_0(\varepsilon)$  such that

$$\left| p + q_1 \log \left( \frac{a_2}{a_1} \right) + \dots + q_i \log \left( \frac{a_{i+1}}{a_i} \right) + \dots + q_{m-1} \log \left( \frac{a_m}{a_{m-1}} \right) \right| \geq H^{-\mu-\varepsilon}$$

for any integers  $p$  and  $q_i$  ( $1 \leq i \leq m-1$ ) with  $H = \max_i \{ |q_i| \} \geq H_0(\varepsilon)$ , where  $H_0(\varepsilon)$  is effectively computable and  $\mu$  is a positive real number given by

$$(2.3) \quad \mu = \frac{\tau^{(0)} + K}{\tau - K}.$$

*Proof.* We put  $H_n(x) = \sum_{j=0}^{\deg H_n} B_j x^j$  and

$$\begin{aligned} I_n &= \int_{a_i}^{a_{i+1}} \frac{H_n(x)}{x^n} \frac{dx}{x} = \sum_{j=0}^{\deg H_n} B_j \int_{a_i}^{a_{i+1}} x^{j-n-1} dx \\ &= B_n \log \left( \frac{a_{i+1}}{a_i} \right) + \sum_{j=0}^{n-1} \frac{B_j}{j-n} (a_{i+1}^{j-n} - a_i^{j-n}) + \sum_{j=n+1}^{\deg H_n} \frac{B_j}{j-n} (a_{i+1}^{j-n} - a_i^{j-n}). \end{aligned}$$

Thus, we have, for  $j \neq n$ ,  $B_j (a_{i+1}^{j-n} - a_i^{j-n}) \in \mathbb{Z}$  because  $H_n(x) \in (\Delta, x)^n \mathbb{Z}[x]$  and  $\Delta = \gcd(a_1, a_2, \dots, a_m)$ . We then have

$$\begin{aligned} D_n I_n(a_i, a_{i+1}) &= D_n B_n \log \left( \frac{a_{i+1}}{a_i} \right) + D_n \left( \sum_{j \neq n} \frac{B_j}{j-n} (a_{i+1}^{j-n} - a_i^{j-n}) \right) \\ &\in \mathbb{Z} \log \left( \frac{a_{i+1}}{a_i} \right) + \mathbb{Z}. \end{aligned}$$

Hence, we have the relations

$$D_n I_n(a_i, a_{i+1}) = p_{n,i} + D_n B_n \log \left( \frac{a_{i+1}}{a_i} \right), \quad 1 \leq i \leq m-1,$$

with  $p_{n,i} \in \mathbb{Z}$ . Put  $D_n I_n(a_i, a_{i+1}) = \varepsilon_n^{(i)}$ ,  $D_n B_n = r_n$ . We have

$$B_n = \frac{1}{2\pi i} \int_{|z|=\rho} \frac{|H_n(z)|}{z^n} \frac{dz}{z},$$

so that  $\lim_{n \rightarrow \infty} \frac{1}{n} \log |r_n| = \tau^{(0)} + K$  and  $\lim_{n \rightarrow \infty} \frac{1}{n} \log |\varepsilon_n^{(i)}| = K - \tau^{(i)}$ .

If  $H_n$  satisfies the condition of the theorem, i.e., if the  $\tau^{(i)}$  are all strictly positive and pairwise distinct, and if  $\tau = \min_{1 \leq i \leq m-1} (\tau^{(i)}) > \lim_{n \rightarrow \infty} \frac{1}{n} \log D_n = K$ , then by Lemma 1 there exists, for any  $\varepsilon > 0$ , a positive integer  $H_0(\varepsilon)$  such that

$$\left| p + q_1 \log \left( \frac{a_2}{a_1} \right) + \cdots + q_i \log \left( \frac{a_{i+1}}{a_i} \right) + \cdots + q_{m-1} \log \left( \frac{a_m}{a_{m-1}} \right) \right| \geq H^{-\mu-\varepsilon}$$

for any integers  $p, q_i$  with  $H = \max_{1 \leq i \leq s} \{ |q_i| \} \geq H_0(\varepsilon)$ , where  $\mu = -\frac{\tau^{(0)} + K}{K - \tau}$ .  $\square$ 

### 3. EXPLICIT CASES

For the linear independence measure of logarithms of prime numbers we have the following results. If we take

$$H_n = (x - 15)^{[\alpha_1 n]} (x - 16)^{[\alpha_2 n]} (x - 18)^{[\alpha_3 n]} \\ \times (x - 20)^{[\alpha_4 n]} (87x^2 - 3024x + 25920)^{[\alpha_5 n]}$$

with  $\alpha_1 = 0.417252$ ,  $\alpha_2 = 0.508248$ ,  $\alpha_3 = 0.781200$ ,  $\alpha_4 = 0.577628$ ,  $\alpha_5 = 0.005094$ , we have

**Theorem 3.** For any  $\varepsilon > 0$ , there exists a positive integer  $H_0(\varepsilon)$ , such that

$$(3.1) \quad |p + q_1 \log 2 + q_2 \log 3 + q_3 \log 5| \geq H^{-15.27049-\varepsilon}$$

for all integers  $p, q_1, q_2, q_3$  with  $H = \max_{1 \leq i \leq 3} \{ |q_i| \} \geq H_0(\varepsilon)$ , where  $H_0(\varepsilon)$  is effectively computable.

If we take

$$H_n = (x - 35)^{[\alpha_1 n]} (x - 36)^{[\alpha_2 n]} (x - 40)^{[\alpha_3 n]} (x - 42)^{[\alpha_4 n]} (x - 45)^{[\alpha_5 n]}$$

with  $\alpha_1 = 0.253406$ ,  $\alpha_2 = 0.378746$ ,  $\alpha_3 = 0.498637$ ,  $\alpha_4 = 0.746594$ ,  $\alpha_5 = 0.247956$ , we obtain

**Theorem 4.** For any  $\varepsilon > 0$ , there exists a positive integer  $H_0(\varepsilon)$ , such that

$$(3.2) \quad |p + q_1 \log 2 + q_2 \log 3 + q_3 \log 5 + q_4 \log 7| \geq H^{-256.865-\varepsilon}$$

for all integers  $p, q_1, q_2, q_3, q_4$  with  $H = \max_{1 \leq i \leq 4} \{ |q_i| \} \geq H_0(\varepsilon)$ , where  $H_0(\varepsilon)$  is effectively computable.

For the linear independence measure of logarithms of rational numbers, we find the following improvements on earlier results.

**Theorem 5.** Let  $a \geq 4$  be an integer. For any  $\varepsilon > 0$ , there exists a positive integer  $H_0(\varepsilon)$  such that

$$\left| p + q_1 \log \left( 1 - \frac{1}{a} \right) + q_2 \log \left( 1 + \frac{1}{a} \right) \right| \geq H^{-\mu_1-\varepsilon}$$

for all integers  $p, q_1, q_2$  with  $H = \max\{ |q_1|, |q_2| \} \geq H_0(\varepsilon)$ , and a linear independence measure  $\mu_1$  is given by

$$\mu_1 = -\frac{K + \log |H_n^{1/n}(\xi_1)x^{-1}|}{K + \log |H_n^{1/n}(\xi_2)x^{-1}|},$$

where  $H_n(x) = (x - (a - 1))^n(x - a)^n(x - (a + 1))n$ ,  $K = \lim_{n \rightarrow \infty} \frac{1}{n} \log D_n = 2$  with  $D_n = \gcd[1, 2, \dots, 2n]$ , and  $\xi_1 \notin (a - 1, a + 1)$ ,  $\xi_2, \xi_3 \in (a - 1, a + 1)$  are the zeros of the derivative of  $H_n^{1/n}(x)$  with  $|H_n(\xi_2)| > |H_n(\xi_3)|$ .

We have also the following corollaries.

**Corollary 6.**

$$\left| p + q_1 \log \frac{3}{4} + q_2 \log \frac{5}{4} \right| \geq H^{-36.86}$$

for  $H = \max\{|q_1|, |q_2|\} \geq H_0(\varepsilon)$ .

So we replace the measure ( $\mu < 88$ ) given by Rhin and Toffin [RT] with  $\mu \leq 36.86$ . If we use the method that we present in Section 4, we can improve this last measure. We have

**Corollary 7.** For  $H \geq H_0$ 

$$\left| p + q_1 \log \frac{3}{4} + q_2 \log \frac{5}{4} \right| \geq H^{-20.515-\varepsilon}$$

with  $H_n = (x - 3)^{[\alpha_1 n]}(x - 4)^{[\alpha_2 n]}(x - 5)^{[\alpha_3 n]}(3x - 10)^{[\alpha_4 n]}(5x^2 - 40x + 78)^{[\alpha_5 n]}$  and  $\alpha_1 = 0.99958$ ,  $\alpha_2 = 0.96100$ ,  $\alpha_3 = 0.92241$ ,  $\alpha_4 = 0.07721$ ,  $\alpha_5 = 0.00146$ .

We can also find the linear independence measure of 1 and the three logarithms

$$\log\left(1 - \frac{1}{a}\right), \quad \log\left(1 + \frac{1}{a}\right), \quad \log\left(1 + \frac{2}{a}\right)$$

with  $a \geq 21$  by using the functions  $H_n = ((x - (a - 1))(x - a)(x - (a + 1))(x - (a + 2)))^n$ . Moreover, if we use the method of semi-infinite linear programming, we can find the linear independence measures of three logarithms for some  $a < 21$ . For instance, by taking  $H_n = (x - (a - 1))^{[0.7n]}(x - a)^n(x - (a + 1))^n(x - (a + 2))^{[0.6n]}$ , for  $a = 10$ , we have for  $H = \max_i |q_i| \geq H_0$ 

$$\left| p + q_1 \log\left(\frac{9}{10}\right) + q_2 \log\left(\frac{11}{10}\right) + q_3 \log\left(\frac{12}{10}\right) \right| \geq H^{-3370.308}.$$

If we take  $H_n = (x - (a - 1))^{[0.958n]}(x - a)^{[0.802n]}(x - (a + 1))^n(x - (a + 2))^{[0.791n]}Q$ , where  $Q = (2 * 5^{42})^{n/1000}$  for  $a = 16$ , we have for  $H = \max_i |q_i| \geq H_0$ ,

$$\left| p + q_1 \log\left(\frac{15}{16}\right) + q_2 \log\left(\frac{17}{16}\right) + q_3 \log\left(\frac{18}{16}\right) \right| \geq H^{-67.251}.$$

#### 4. METHOD OF COMPUTATION OF POLYNOMIALS WITH SMALL DEGREE AND MINIMAL NORM

To find the linear independence measure of logarithms of rational numbers, it is enough to find the polynomials related to these numbers which satisfy the conditions of Theorem 2 on a certain interval, i.e., to find the polynomials  $H_n(x)$  such that

$$(4.1) \quad - \lim_{n \rightarrow \infty} \frac{1}{n} \left( \log D_n + \log \left( \max_{a \leq x \leq b} |H_n(x)x^{-n}| \right) \right) > 0.$$

Using the notation (1.5) of the integer transfinite diameter of a real interval with the function  $f$  and the ideal  $\Delta$ , we have

$$- \lim_{n \rightarrow \infty} \frac{1}{n} \log D_n - \log(t_{\mathbb{Z}, (f, \Delta)}([a, b])) > 0$$

with  $f = 1/x$  and  $\Delta, a, b$  rationals depending on  $a_1, a_2, \dots, a_n$  of Theorem 2 We will give below a method to compute these polynomials. We first present the generalized Müntz–Legendre polynomials which we will use in the process.

**4.1. The generalized Müntz–Legendre polynomials.** We consider, for  $0 < a < b$ , the scalar product of the real continuous functions on the interval  $[a, b]$  defined by

$$(4.2) \quad (f, g)_\varphi = \int_a^b f(x)g(x)\varphi(x) dx,$$

where  $\varphi$  is a real positive function over the interval  $[a, b]$ . We put

$$(4.3) \quad \|f\|_{2,[a,b]}^2 = (f, f)_\varphi \quad \text{and} \quad \|f\|_{1,[a,b]} = \max_{a \leq x \leq b} \left( |f(x)| \sqrt{\varphi(x)} \right).$$

By the Gram–Schmidt orthogonalisation process we have

**Proposition 8.** *Let  $(v, (\cdot, \cdot))$  be a real vector space provided with a scalar product  $(\cdot, \cdot)$  and let  $W$  be a subspace of finite dimension  $n + 1$  of  $V$ . Let  $w_0, w_1, \dots, w_n$  be an ordered basis of  $W$ . Then there exists an ordered basis  $L_0, L_1, \dots, L_n$  of  $W$  such that*

- (1) *the subspace generated by  $L_0, L_1, \dots, L_n$  is equal to the subspace generated by  $w_0, w_1, \dots, w_n$  for  $0 \leq i \leq n$ ;*
- (2) *the vectors  $L_0, L_1, \dots, L_n$  are orthogonal each other.*

Let  $F$  be a fixed nonzero polynomial of  $\mathbb{R}[x]$  and let  $\lambda_0, \lambda_1, \dots, \lambda_n$  be distinct positive real numbers. We consider  $L_0, L_1, \dots, L_n$  to be the sequence of orthogonal polynomials related to the scalar product  $(\cdot, \cdot)_\varphi$  built by the Gram–Schmidt process from the polynomials  $p_0 = Fx^{\lambda_0}, p_1 = Fx^{\lambda_1}, \dots, p_n = Fx^{\lambda_n}$  such that  $L_i = \sum_{j < i} C_{ij} p_j + p_i$  and the  $L_i$  are an orthogonal basis.

Let  $p$  be a generalized Müntz–Legendre polynomial given by  $p = \sum_{i=0}^n a_i Fx^{\lambda_i}$ . When  $F = 1$ , we have the usual Müntz–Legendre polynomial. Suppose here that  $a_n \neq 0$ . Then  $p$  can be written also as  $p = \sum_{i=0}^n b_i L_i$  with  $b_n = a_n$  and

$$\|p\|_{2,[a,b]}^2 = \sum_{i=0}^n b_i^2 \|L_i\|_{2,[a,b]}^2$$

so that then

$$\|p\|_{2,[a,b]}^2 \geq b_n^2 \|L_n\|_{2,[a,b]}^2 = a_n^2 \|L_n\|_{2,[a,b]}^2.$$

We also have

$$\|p\|_{2,[a,b]} \leq \sqrt{b-a} \|p\|_{1,[a,b]},$$

and then we obtain the inequality

$$(4.4) \quad |a_n| \leq \frac{\sqrt{b-a}}{\|L_n\|_{2,[a,b]}} \|p\|_{1,[a,b]}.$$

#### 4.2. Computation of polynomials with small degree and minimal norm.

In this paragraph, we denote by  $p_n$  a polynomial in  $\mathbb{Z}[x]$  with degree  $n$  such that  $\|p_n\|_{1,[a,b]}$  is minimal with  $\varphi(x) = x^{-d}$ ,  $d \in \mathbb{N}^*$ . We give an algorithm which allows us to find the polynomials with minimal norm on a real interval by using generalized Müntz–Legendre polynomials, the LLL algorithm, and a method adapted from the simplex method. We use the same outline as Habsieger and Salvy [HS] but different techniques in detail, i.e.,

1. 1. find a good upper bound for  $\|p_n\|_{1,[a,b]}$ ;
2. 2. use this bound to deduce polynomials that are necessarily factors of  $p_n$ ;
3. 3. perform an exhaustive search for the missing factors.

The process in detail is as follows:

a) *Good upper bound for  $\|p_n\|_{1,[a,b]}$* . For  $n$  fixed, if we have the minimal polynomials with degree  $m$  and  $m < n$ , then we can take the first good bound

$$c_n = \min_m \|p_m p_{n-m}\|_{1,[a,b]}.$$

As remarked in [HS], the natural basis of the polynomials is not the best, so we replace it by a basis obtained by the LLL algorithm. Let  $H$  be a lattice with basis  $(e_i)_{1 \leq i \leq m}$ . Then the LLL algorithm furnishes a new LLL-reduced basis  $(f_i)_{1 \leq i \leq m}$  of  $H$ , i.e., such that the norm (euclidean norm) of vectors  $f_i$  is small, and in particular such that the vector  $f_1$  is not so far from being the smallest nonzero vector in  $H$ . More explicitly, on the interval  $[a, b]$ , suppose that the minimal polynomial  $p_n$  with degree  $n$  has the factor  $F$  with  $\deg F = k$ . Then  $p_n = FQ$ , where  $Q = \alpha_0 + \alpha_1 x + \dots + \alpha_k x^{n-k}$  and the  $\alpha_i$  are integers. We consider the lattice  $H$  generated by the  $n-k+1$  vectors  $(F(x_i))_{1 \leq i \leq N}$ ,  $(F(x_i)x_i)_{1 \leq i \leq N}$ ,  $\dots$ ,  $(F(x_i)x_i^{n-k})_{1 \leq i \leq N}$ . We apply the LLL algorithm to these  $n-k+1$  vectors and obtain a polynomial  $FQ$  which is in general a polynomial that provides a good upper bound. We observe in our calculations that this method often produces the minimal polynomial  $p_n$ .

b) *Search of the necessity factors of  $p_n$  by using this bound*. In our process, we start by using the generalized Müntz–Legendre method with this bound to give an upper bound for the exponents of the polynomials in  $\mathbb{Z}[x]$  which have a root at the endpoints of the interval  $[a, b]$ . We compute explicitly the Gram matrix with the basis  $F, (a_i x - b_i)F, \dots, (a_i x - b_i)^{n-\deg F}F$ , where  $\frac{b_i}{a_i} \in [a, b]$  and  $F$  is of the form  $(x-a)^{k_1}(x-b)^{k_2} \prod_i (a_i x - b_i)^{k_{i+2}}$ . If  $p_n = \alpha_0 F + \alpha_1 (a_i x - b_i)F + \dots + \alpha_{n-\deg F} (a_i x - b_i)^{n-\deg F}F$ , we compute the Gram matrix with the scalar product  $(\cdot, \cdot)_\varphi$  and we use the Gram–Schmidt process on this matrix. The last diagonal term obtained gives  $\|L_n\|_{2,[a,b]}^2$ . Thus, we can maximize  $|\alpha_0| \leq c_n \sqrt{b-a} / (\|L_n\|_{2,[a,b]})$ , by (4.4), and so that  $p_n$  has a zero of order  $> k_{i+2}$  at the point  $b_i/a_i$ . We repeat this until we do not find any more new factors of the first degree. We do not consider here the case of the factors of degree 2 or more for which it would be necessary to use resultants.

c) *Exhaustive search*. We solve the system of linear inequalities that we obtain by taking particular values of the variable and thus find the missing factors of polynomial of minimal norm. After having found the necessity factors,  $p_n$  is written in the form  $p_n = FQ(x)$ , where  $Q(x)$  is a polynomial of degree  $k = n - \deg F$  whose unknown coefficients are to be determined. We consider the system of linear inequalities with  $k+1$  variables:

$$(4.5) \quad |F(x_i)Q(x_i)| \leq c_n \quad \text{for } 1 \leq i \leq m,$$

where  $x_i$  are control points which are different from the roots of  $F(x)$ ,  $m \geq k+1$  is the number of such points and  $Q(x) = \alpha_0 + \alpha_1 x + \dots + \alpha_k x^k$ . The coefficients of  $Q$  are thus the unknown variables of the system (4.5). This system defines a polyhedron of which we must determine the integer points. We solve this system of inequalities with a method adapted from the simplex method and the LLL algorithm. We thus have several polynomials (there are perhaps some polynomials  $q$  such that  $\|Q\|_{1,[a,b]} \geq c_n$  because of the choice of the control points and the

numerical inaccuracies in the pivoting procedure). We choose the best polynomial for  $Q$ , i.e., one of those for which the standard norm  $\|*\|_{1,[a,b]}$  is smallest. Thus, one obtains a polynomial  $p_n$  which is appropriate. All calculations were carried out with Pari software.

## 5. STUDY OF THE LINEAR INDEPENDENCE MEASURE

After having the minimum polynomials of degree  $n$  fixed, we will seek the best combination of the exponents of factors of the polynomials to compute the measure. To apply linear programming, we limit either the numerator or the denominator of the function of the measure (2.3). We can thus find a linear function of the exponents of the factors by using the logarithm of the function.

We solve a problem of the following type. Find

$$\max_C \min_{x \in X} g(x, C),$$

where  $g(x, C)$  is a linear function of  $C = (c_1, \dots, c_k)$  and  $X$  is a compact subset of  $\mathbb{C}$ , the maximum being taken for  $c_i \geq 0$  for  $i = 1, \dots, k$ .

A traditional solution consists in choosing very many control points  $(x_j)_{1 \leq j \leq N}$  and to solve the linear programming problem

$$\max_C \min_{1 \leq j \leq N} g(x_i, C).$$

However, the result obtained depends on the particular control points selected.

The idea of semi-infinite linear programming [AN] consists in repeating the preceding process while adding new control points each time and checking that this process converges to  $m$ , the value of the linear form for a choice of  $C$  optimum, according to the following algorithm.

(1) One chooses an initial value of  $C$  be  $C^{(0)}$  and we calculate

$$m'_0 = \min_{x \in X} g(x, C^{(0)}).$$

(2) One chooses a set of control points  $X^{(0)}$  in  $X$ . It is clear that we have  $m'_0 \leq m \leq m_0$ , where  $m_0 = \min_{x \in X^{(0)}} g(x, C^{(0)})$ .

(3) We add to  $X^{(0)}$  the points where  $g(x, C^{(0)})$  admits local minima and we obtain a set  $X^{(1)}$  of control points.

(4) We solve the problem of linear programming  $\max_C \min_{x_j \in X^{(1)}} g(x_j, C)$ . We then obtain a new value of  $C$  be  $C^{(1)}$  and a result of the linear programming equal to  $m'_1 = \min_{x \in X} g(x, C^{(1)})$ . We then have  $m'_0 \leq m'_1 \leq m \leq m_1 \leq m_0$ , where  $m_1 = \min_{x \in X^{(1)}} g(x, C^{(1)})$ .

(5) We repeat operations (2) to (4) and, thus, we find two sequences  $(m_i)$  and  $(m'_i)$  such that  $m'_0 \leq m'_1 \leq \dots \leq m'_i \leq m \leq m_i \leq \dots \leq m_1 \leq m_0$ .

We stop as soon as there is a good approximation, for example,  $m_i - m'_i < 10^{-6}$ . Supposing that  $p$  iterations are enough, we then take  $m_p$  as an approximation of  $m$ .

In [AN] we can find the general theory of semi-infinite linear programming. All computations are carried out in PASCAL.

Thus, in theory, we find a method to seek the function which makes it possible to compute a linear independence measure of the logarithms of rational numbers. We search initially for the best combination of polynomials such that the polynomials are in the ideal  $(\Delta, x)$  where  $\Delta$  is generated by the rational numbers used by using the generalized Müntz-Legendre polynomials, the LLL algorithm, and a method

adapted from the simplex method. Then we search for the best exponents of the polynomials by semi-infinite linear programming, such that the absolute value of  $F(x)$  generated by these polynomials is the smallest possible in the considered interval. If we obtain a function  $F(x)$ , which satisfies the conditions (4.1), then we find a linear independence measure of the logarithms of rational numbers or prime numbers associated to this function.

By using this method, we find the functions for (3.1) and (3.2). We also prove that the polynomials  $Q_4, Q_5$  and  $Q_6$  in (1.4) are obtained as factors of polynomials  $P$  in  $I_{n,\Delta}$  having a small degree and a minimal norm. By using this method, we find the same exponents of the polynomials and same measure. If we continue to improve the numerator of the function of the measure, we find that the measure  $\mu(1, \log 2, \log 3) \leq 7.6155$  (replacing 7.616) with the exponents 0.55255, 0.70451, 0.44744, 0.10884, 0.03842 and 0.05489 replaces 0.552418, 0.704324, 0.447582, 0.109072, 0.038934, and 0.054368, respectively.

## REFERENCES

- [AM1] F. Amoroso, *Sur le diamètre transfini entier d'un intervalle réel*, Ann. Inst. Fourier (Grenoble), **40** (1990), 885–911. MR **92j:11070**
- [AM2] F. Amoroso, *f-Transfinite diameter and number-theoretic applications*, Ann. Inst. Fourier (Grenoble) **43** (1993), 1179–1198. MR **95d:11091**
- [AN] E. J. Anderson and P. Nash, *Linear programming in infinite-dimensional spaces*, Wiley-Interscience Publication (1987). MR **88f:90180**
- [BW] A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. Reine Angew. Math. **442** (1993), 19–62. MR **94i:11050**
- [BE] P. Borwein and T. Erdelyi, *The integer Chebyshev problem*, Math. Comp. **65** (1996), 661–681. MR **96g:11077**
- [DA] V. Danilov, *Rational approximations of some functions at rational points*, Mat. Zametki **24** (1978), 449–458, 459. MR **80a:10046**
- [FRS] V. Flammang, G. Rhin and C. J. Smyth, *The integer transfinite diameter of intervals and totally real algebraic integers*, J. Théor. Nombres Bordeaux **9** (1997), 137–168. MR **98g:11119**
- [HA] M. Hata, *Rational approximations to  $\pi$  and some other numbers*, Acta Arith. **63** (1993), 335–349. MR **94e:11082**
- [HS] L. Habsieger and B. Salvy, *On integer Chebyshev polynomials*, Math. Comp. **66** (1997), 763–770. MR **97f:11053**
- [LLL] A. K. Lenstra, H. W. Lenstra and L. Lovasz, *Factoring polynomials with rational coefficients*, Math. Ann. **261** (1982), 515–534. MR **84a:12002**
- [NI] E. M. Nikisin, *Irrationality of the values of functions  $F(x, s)$* , Mat. Sb. **109** (1979), 410–417. MR **82b:10044a**
- [RH] G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Séminaire de Théorie des Nombres, Paris 1985/1986, Prog. Math. **71** (1987), 155–164. MR **90k:11089**
- [RT] G. Rhin and P. Toffin, *Approximants de Padé simultanés de logarithmes*, J. Number Theory **24** (1986), 284–297. MR **88i:41033**
- [RU] E. A. Rukhadze, *A lower bound for the approximation of  $\ln 2$  by rational numbers*, Vestnik Moskov. Univ. Ser. I Mat. Mekh. **1987**, no. 6, 25–29, 97. MR **89b:11064**
- [VI] C. Viola, *On Siegel's method in Diophantine approximation to transcendental numbers*, Rend. Sem. Mat. Univ. Politec. Torino **53** (1995), 455–469. MR **98f:11076**
- [WA] M. Waldschmidt, *Minorations de combinaisons linéaires de logarithmes de nombres algébriques*, Can. J. Math. **45** No. 1, (1993), 176–224. MR **94f:11065**

DÉPARTEMENT DE MATHÉMATIQUE, UNIVERSITÉ DE METZ, ILE DU SAULCY, 57045 METZ CEDEX 1, FRANCE

E-mail address: [wu@poncelet.univ-metz.fr](mailto:wu@poncelet.univ-metz.fr)