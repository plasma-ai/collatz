Published online: Jul. 1, 2005 DOI: 10.1007/s10114-005-0534-4 Http://www.ActaMath.com

# *p***-adic Transcendence and** *p***-adic Transcendence Measures for the Values of Mahler Type Functions**

## **Tian Qin WANG**

*Academy of Mathematics and Systems Science, Chinese Academy of Sciences, Beijing* 100080*, P. R. China*

*and*

*College of Computer Sciences, Henan University, Kaifeng* 475001*, P. R. China E-mail: wangtq@amss.ac.cn wangtq@henu.edu.cn*

**Abstract** We prove the *p*-adic transcendence and *p*-adic transcendence measures for the values of some Mahler type functions.

**Keywords** *p*-adic transcendence, *p*-adic transcendence measure, Mahler type function **MR(2000) Subject Classification** 11J85, 11J82, 11J83

### **1 Introduction and Main Results**

In [1], [2] and [3] Mahler investigated the transcendence for the values of functions satisfying some functional equations. His method then became a powerful tool in the theory of transcendental numbers since the 70s of the last century, and many interesting results were obtained. Among all the important relevant results, Nishioka considered the transcendence for the values of functions satisfying some nonlinear functional equation in [4], and Nishioka and T¨opfer investigated the transcendence measures for the values of functions satisfying some functional equation in [5]. In this paper, we further consider the p-adic analogues of the results of [4] and [5]. Our main results will be the following Theorems 1 and 2.

To state the main results, we need the following notations. Throughout this paper, we let p denote a fixed prime number and Q<sup>p</sup> the completion of the rational field Q with respect to the p-adic valuation | |<sup>p</sup> on Q. We denote by C<sup>p</sup> the completion of the algebraic closure of Qp, K - C<sup>p</sup> an algebraic number field and Z<sup>K</sup> the ring of algebraic integers in K. As usual, for a polynomial P and an algebraic number α, we use deg P, H(P) and L(P) to denote the degree, the height and the length of P, respectively, and use deg(α), H(α), d(α) and |α| to denote the degree, the height, the denominator and the house of α, which stands for the maximum of the absolute values of all the conjugates of α, respectively. We define the modified length Λ(P) of a polynomial P with algebraic coefficients to be the sum of the houses of the coefficients.

Suppose Q<sup>i</sup> ∈ K[z, u] (0 ≤ i ≤ n0) are polynomials which are relatively prime and Q<sup>0</sup> ≡ 0. Then it is known that there exist polynomials g<sup>i</sup> ∈ K[z, u] and g ∈ K[z], g ≡ 0 such that

$$g(z) = \sum_{i=0}^{n_0} g_i(z, u) Q_i(z, u).$$

Let ρ ≥ 2 be an integer, and set

$$m_0 = \max\{\deg_u Q_i(z, u) | 0 \le i \le n_0\}, \ M_0 = \max\{\rho, m_0\}.$$
 (1.1)

Received July 15, 2003, Accepted November 14, 2003 Project supported by NSFC (No. 10171027)

188 Wang T. Q.

Let  $f: U(0) \to \mathbb{C}_p$  be holomorphic in a neighborhood U(0) of the origin, and be transcendental over  $\mathbb{C}_p(z)$ , with an expansion  $f(z) = \sum_{k=0}^{\infty} a_k z^k$  of coefficients  $a_k \in K$  for  $k \in \mathbb{N}_0$ , the set of all non-negative integers. Let R be the convergence radius of the p-adic analytic function f(z). Then we can state our main results on the p-adic transcendence and p-adic transcendence measures for the values of some Mahler type functions as follows.

**Theorem 1** Suppose that f(z) satisfies the following functional equation:

$$Q_0(z, f(z))(f(z^{\rho}))^{n_0} + Q_1(z, f(z))(f(z^{\rho}))^{n_0 - 1} + \dots + Q_{n_0}(z, f(z)) = 0 \quad (n_0 \ge 1)$$
 and there holds

$$M_0 n_0^2 < \rho^2. (1.3)$$

If  $\alpha$  is an algebraic number with  $0 < |\alpha|_p < \min\{1, R\}$  and  $g(\alpha^{\rho^k}) \neq 0$  for all  $k \geq 0$ , then  $f(\alpha)$  is transcendental.

**Theorem 2** Suppose that f(z) satisfies the functional equation

$$f(z^{\rho}) = \frac{Q_1(z, f(z))}{Q_2(z, f(z))},$$

where  $\deg_z Q_i(z,u) \leq s$ ,  $\deg_u Q_i(z,u) \leq \rho^{\sigma} = l$ ,  $L(Q_i) \leq L$ ,  $\Lambda(Q_i) \leq \Lambda$  (i=1,2); s,  $\sigma$ , L and  $\Lambda$  being positive numbers with  $0 \leq \sigma < 2$ . Let  $Q \in \mathbb{Z}[x]$  satisfy  $Q \neq 0$ ,  $\deg Q \leq d$ ,  $H(Q) \leq H$  with d and H being positive numbers. If  $\alpha$  is an algebraic number with  $0 < |\alpha|_p < \min\{1,R\}$  and  $Q_2(\alpha^{\rho^k}, f(\alpha^{\rho^k})) \neq 0$  for all  $k \geq 0$ , then, if  $1 \leq \sigma < 2$ , the estimate

$$|Q(f(\alpha))|_p > \exp\left(-cd^2\left((d\log(d+1))^{\frac{2}{2-\sigma-\epsilon}} + \left(\frac{\log H}{d}\right)^{\frac{1}{\epsilon}}\right)^{\sigma+\epsilon}\right)$$

holds for any  $\epsilon \in (0, 2 - \sigma)$  with a constant  $c \in \mathbb{R}_+$  which depends on f,  $\alpha$  and  $\epsilon$ , but not on d and H; if  $0 < \sigma < 1$ , the estimate

$$|Q(f(\alpha))|_p > \exp\left(-cd^2\left((d^2\log(d+1)) + \left(\frac{\log H}{d}\right)^{\frac{1}{1-\sigma}}\right)\right)$$

holds with a constant  $c \in \mathbb{R}_+$  independent of d and H.

We remark that our Theorem 2 implies the theorem in [6] as a special case of  $\sigma = 0$ .

### 2 Proof of Theorem 1

Without loss of generality we can assume that all the coefficients of  $Q_i$   $(i=0,1,\ldots,n_0)$  are algebraic integers. Let f(z) and  $\alpha$  satisfy all the conditions of Theorem 1 and suppose  $f(\alpha)$  is algebraic. We may assume that  $\alpha$ ,  $f(\alpha) \in K$  without loss of generality. By Assumption (1.3), there is a positive number T > 1 such that  $M_0 n_0^2 < \rho \rho^{\frac{1}{T}}$ . Introduce the constant  $\omega$  by  $\rho^{\frac{2\omega}{T}} = M_0^{-1} \rho \rho^{\frac{1}{T}}$ . Then  $0 < \omega \leq \frac{1}{2}$  since  $M_0 \geq \rho$ . Furthermore,

$$n_0 M_0 \rho^{\frac{\omega}{T}} = n_0 \rho \rho^{\frac{1-\omega}{T}} = \left(n_0^2 M_0 \rho \rho^{\frac{1}{T}}\right)^{\frac{1}{2}} < \rho \rho^{\frac{1}{T}}.$$

Consequently, we can choose q and  $\theta$  such that

$$1 < q < \rho^{\frac{1}{T}}, \quad \theta > 1, \quad \theta n_0 M_0 q^{\omega} < \rho q, \quad n_0 \rho q^{1-\omega} < \rho q.$$
 (2.1)

By (1.2), we have

$$Q_0(\alpha^{\rho^r}, f(\alpha^{\rho^r}))(f(\alpha^{\rho^{r+1}}))^{n_0} + \dots + Q_{n_0}(\alpha^{\rho^r}, f(\alpha^{\rho^r})) = 0 \text{ for all } r \ge 0.$$
 (2.2)

From  $g\left(\alpha^{\rho^r}\right) \neq 0$ , we know that at least one of the  $Q_j\left(\alpha^{\rho^r}, f\left(\alpha^{\rho^r}\right)\right)$   $(j=0, 1, \ldots, n_0)$  is not zero. Set for  $r \geq 0$ ,  $j_r = \min \left\{j \mid Q_j\left(\alpha^{\rho^r}, f\left(\alpha^{\rho^r}\right)\right) \neq 0\right\}$  and define  $Y_r$   $(r \geq 0)$  inductively as follows:

$$Y_0 = 1$$
,  $Y_r = Q_{j_{r-1}}(\alpha^{\rho^{r-1}}, f(\alpha^{\rho^{r-1}}))Y_{r-1}^{m_0} (r \ge 1)$ .

Then  $Y_r \neq 0$  for all  $r \geq 0$ . Note that from (2.2) and Lemma 1.5.4 in [4] we can assume  $f(\alpha^{\rho^r}) \in K$  and  $Y_r \in K$ .

From now on, we use  $c_1, c_2, \ldots$  to denote positive constants depending only on f,  $\alpha$ ,  $\rho$ ,  $\omega$ , q and  $\theta$ . We first give the following lemmas for proving Theorem 1:

**Lemma 2.1** For  $r \geq 1$ , we have  $\left[K\left(f\left(\alpha^{\rho}\right),\ldots,f\left(\alpha^{\rho^{r}}\right)\right):\mathbb{Q}\right] \leq \left[K:\mathbb{Q}\right]n_{0}^{r}$  and  $|\overline{Y_{r}}|$ ,  $|\overline{Y_{r}f\left(\alpha^{\rho^{r}}\right)}|$ ,  $d(Y_{r})$ ,  $d(Y_{r}f\left(\alpha^{\rho^{r}}\right)) \leq c_{1}^{rM_{0}^{r}}$ .

*Proof* See Proposition 1.5.5 in [4].

**Lemma 2.2** For any  $\beta \in K$  and  $\beta \neq 0$ , we have  $|\beta|_p \leq d(\beta)$  and  $\log |\beta|_p \geq -2[K:\mathbb{Q}] \max\{\log |\beta|, \log d(\beta)\}$ .

*Proof* On the one hand, we have  $|d(\beta)\beta|_p \leq 1$  and  $\overline{|d(\beta)\beta|} \geq 1$  because  $d(\beta)\beta$  is an algebraic integer. Then  $|\beta|_p \leq |d(\beta)|_p^{-1}$ . On the other hand, by the multiplicative formula we have

$$|d(\beta)| |d(\beta)|_p = d(\beta)|d(\beta)|_p \ge 1$$

and

$$|d(\beta)\beta|_p\overline{|d(\beta)\beta|}^{[K:\mathbb{Q}]} = |d(\beta)|_p|\beta|_p\overline{|d(\beta)\beta|}^{[K:\mathbb{Q}]} \geq 1.$$

So  $|d(\beta)|_n^{-1} \leq d(\beta)$  and

$$|\beta|_p \ge |d(\beta)|_p^{-1} \overline{|d(\beta)\beta|}^{-[K:\mathbb{Q}]} \ge |d(\beta)|_p^{-1} d(\beta)^{-[K:\mathbb{Q}]} \overline{|\beta|}^{-[K:\mathbb{Q}]} \ge d(\beta)^{-[K:\mathbb{Q}]} \overline{|\beta|}^{-[K:\mathbb{Q}]}$$
 which proves the assertion.

**Lemma 2.3** Let  $k \in \mathbb{N}$  and set  $p_1 = 2\left[q^{\omega k}\right]$ ,  $p_2 = 2\left[q^{(1-\omega)k}\right]$ . Then there exist  $p_1$  polynomials

$$P_j(z) = \sum_{i=0}^{p_2-1} b_{ji} z^i \in \mathbb{Z}_K[z] \quad (j=0,1,\ldots,p_1-1),$$

with  $\overline{|b_{ji}|} \le c_2^{q^{kT}}$ , such that

$$E_k(z) = \sum_{j=0}^{p_1 - 1} P_j(z) (f(z))^j = \sum_{h=0}^{\infty} \lambda_h z^h$$

is not identically zero, but all the coefficients  $\lambda_h$  with  $h < \frac{p_1p_2}{2}$  vanish. Furthermore,

$$\overline{|\lambda_h|} \le c_3^{h^T}, \ \delta_1^h \lambda_h \in \mathbb{Z}_K \ (\delta_1 \ is \ some \ positive \ integer),$$

 $provided \ that \ k \ is \ sufficiently \ large.$ 

*Proof* This is Proposition 1.5.6 in [4].

Let  $E_k(z)$  be the function defined as in Lemma 2.3 and  $h_0$  be the least integer such that  $\lambda_{h_0} \neq 0$ . Let r(k) be the integer satisfying  $q^{r(k)} \leq h_0 < q^{r(k)+1}$ . For k sufficiently large, we have  $h_0 \geq \frac{p_1 p_2}{2} \geq q^k$ , hence  $r(k) \geq k$ .

**Lemma 2.4** If k is sufficiently large, then  $\left[\mathbb{Q}\left(Y_{r(k)}^{p_1}E_k\left(\alpha^{\rho^{r(k)}}\right)\right):\mathbb{Q}\right] \leq [K:\mathbb{Q}]n_0^{r(k)}$  and  $\log \overline{|Y_{r(k)}^{p_1}E_k\left(\alpha^{\rho^{r(k)}}\right)|}$ ,  $\log d\left(Y_{r(k)}^{p_1}E_k\left(\alpha^{\rho^{r(k)}}\right)\right) \leq c_4 \left(\max\left\{\theta M_0 q^{\omega}, \rho q^{1-\omega}\right\}\right)^{r(k)}$ .

 $Proof \ \ {\rm See\ Proposition\ 1.5.7\ in\ [4]}.$ 

**Lemma 2.5** If k is sufficiently large, then  $Y_{r(k)}^{p_1} E_k(\alpha^{\rho^{r(k)}}) \neq 0$  and  $\log |Y_{r(k)}^{p_1} E_k(\alpha^{\rho^{r(k)}})|_p \leq \frac{1}{2} \rho^{r(k)} q^{r(k)} \log |\alpha|_p$ .

Proof We may write

$$E_{k}(\alpha^{\rho^{r(k)}}) = \lambda_{h_{0}}(\alpha^{\rho^{r(k)}})^{h_{0}} \left(1 + \frac{\lambda_{h_{0}+1}}{\lambda_{h_{0}}} \alpha^{\rho^{r(k)}} + \frac{\lambda_{h_{0}+2}}{\lambda_{h_{0}}} \alpha^{2\rho^{r(k)}} + \cdots \right).$$

By Lemmas 2.2 and 2.3, we have  $|\lambda_{h_0+h}|_p \leq d(\lambda_{h_0+h}) \leq c_5^{h_0+h}$  and  $|\lambda_{h_0}|_p \geq c_6^{-h_0^T}$ . Thus

$$\left| \frac{\lambda_{h_0+h}}{\lambda_{h_0}} \alpha^{h\rho^{r(k)}} \right|_p \le c_5^{h_0+h} c_6^{h_0^T} |\alpha|_p^{h\rho^{r(k)}} \le c_7^{q^{T_r(k)}} \left( c_5 |\alpha|_p^{\rho^{r(k)}} \right)^h.$$

For all sufficiently large k, we have  $\left|\frac{\lambda_{h_0+h}}{\lambda_{h_0}}\alpha^{h\rho^{r(k)}}\right|_p < 1$  because of  $q^T < \rho$  and  $|\alpha|_p < 1$ . Thus

$$\left| E_k \left( \alpha^{\rho^{r(k)}} \right) \right|_p = \left| \lambda_{h_0} \left( \alpha^{\rho^{r(k)}} \right)^{h_0} \right|_p \neq 0$$

190 Wang T. Q.

and

$$\left|Y_{r(k)}^{p_1} E_k \left(\alpha^{\rho^{r(k)}}\right)\right|_p \leq c_1^{r(k)} M_0^{r(k)} p_1 c_5^{h_0} |\alpha|_p^{\rho^{r(k)} h_0} \leq c_1^{2(\theta M_0 q^\omega)^{r(k)}} c_8^{q^{r(k)}} |\alpha|_p^{(\rho q)^{r(k)}} ,$$

provided that k is sufficiently large. From this and (2.1), we get the assertion.

Now we are ready to prove Theorem 1. We apply the second inequality in Lemma 2.2 with  $\beta = Y_{r(k)}^{p_1} E_k(\alpha^{\rho^{r(k)}})$ . Then by Lemmas 2.4 and 2.5, we obtain

$$\frac{1}{2}\rho^{r(k)}q^{r(k)}\log|\alpha|_{p} \ge -2[K:\mathbb{Q}]n_{0}^{r(k)}c_{4}\left(\max\left\{\theta M_{0}q^{\omega},\ \rho q^{1-\omega}\right\}\right)^{r(k)},$$

for sufficiently large k. This clearly yields

$$\log |\alpha|_p \ge -c_9 \left( \max \left\{ \frac{\theta n_0 M_0 q^{\omega}}{\rho q}, \frac{n_0 \rho q^{1-\omega}}{\rho q} \right\} \right)^{r(k)}. \tag{2.3}$$

Note that we have  $r(k) \ge k$  and the maximum on the right-hand side of (2.3) is a constant < 1 by (2.1). So by taking limits as  $k \to +\infty$  on both sides of (2.3) we get  $\log |\alpha|_p \ge 0$ , i.e.  $|\alpha|_p \ge 1$ . This contradicts the assumption of  $|\alpha|_p < \min\{1, R\}$ , and the proof of Theorem 1 is completed.

#### Proof of Theorem 2

Set  $f(z)^j = \sum_{h=0}^{\infty} f_{j,h} z^h$  for all  $j \in \mathbb{N}$ . Let  $g_1(j,h), g_2(j,h) : \mathbb{N}^2 \to \mathbb{R}_+$  be functions which are increasing with respect to j as well as h and satisfy

$$|\overline{f_{j,h}}| \le g_1(j,h), \quad d_{j,h} \le g_2(j,h),$$
 (3.1)

where  $d_{j,h}$  denotes the least common denominator of  $f_{1,0}, \ldots, f_{j,h}$ . Note that by Lemma 2.2,

$$|f_{j,h}|_p \le d_{j,h} \le g_2(j,h).$$
 (3.2)

In the following, we always use the integers M, N,  $k \in \mathbb{N}$  to denote parameters which will be chosen at the end of the proof. We use  $C_0, C_1, \ldots$  and  $\gamma_0, \gamma_1, \ldots$  to denote positive constants independent of M, N and k.

Lemma 3.1 If  $P \in \mathbb{C}_p[z,y] \setminus \{0\}$  is a polynomial satisfying  $\deg_z P \leq M$ ,  $\deg_y P \leq N$  with  $M \geq N \geq 1$ , then  $\operatorname{ord}_0 P(z, f(z)) \leq C_6 M N$ .

*Proof* The proof of the lemma is analogous to the proof of Proposition 2 in [5]. The only difference is that we need to replace  $\mathbb{C}(z,y)$  and  $\mathbb{C}[z,y]$  there by  $\mathbb{C}_p(z,y)$  and  $\mathbb{C}_p[z,y]$ , respectively.

Lemma 3.2 There exist a positive integer D and a constant  $C_7 \geq 1$  such that, for all  $h \in \mathbb{N}_0, \ j \in \mathbb{N}:$ 

- (i)  $\frac{\overline{f_{1,h}}}{|f_{1,h}|} \le \exp\left(C_7(h+1)\log(h+2)\right), \ D^{C_7(h+1)}f_{1,h} \in \mathbb{Z}_K;$
- (ii)  $|f_{i,h}| < \exp(2C_7(h+j)\log(h+2)), D^{C_7(h+j)}f_{i,h} \in \mathbb{Z}_K.$

*Proof* See Proposition 3 in [5].

Note that this proposition enables us to choose  $q_1$  and  $q_2$  as follows:

$$g_1(j,h) = \exp(2C_7(h+j)\log(h+2)), \quad g_2(j,h) = \exp(C_7(h+j)\log D).$$

**Proposition 3.3** Let  $\xi$  be algebraic satisfying  $\deg(\xi) \leq d_1$ ,  $H(\xi) \leq H_1$  with  $d_1$  and  $H_1$  being positive numbers. For  $M, N \in \mathbb{N}$ , define

$$\nu(M,N) = \sup \left\{ \operatorname{ord}_{0} P(z,f(z)) | P \in \mathbb{Z}_{K}[z,y] \setminus \{0\}, \deg_{z} P \leq M, \deg_{y} P \leq N \right\}.$$

Let  $C_0, \ldots, C_5 \in \mathbb{R}_+$  depend only on  $f, \alpha$  and  $\rho$ . If the conditions:

- (1)  $M, N, k > C_0$ ;
- (2)  $N = [C_1d_1], M = [C_2d_1] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_1d_1], M = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ for } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ or } 0 \le \sigma < 1, \text{ or } N = [C_2d_1\rho^{(\sigma-1+\epsilon)k}] \text{ or } 0 \le \sigma <$

 $\begin{array}{ll} (3) & \rho^k \geq C_3 \log(C_4 M N g_1(N, \nu(M,N)) g_2(N, \nu(M,N))); \\ (4) & \rho^{(1-\sigma)k} \geq C_5 \frac{\log H_1}{d_1} \ for \ 0 \leq \sigma < 1, \ or \ \rho^{\epsilon k} \geq C_5 \frac{\log H_1}{d_1} \ for \ 1 \leq \sigma < 2; \\ are \ satisfied \ for \ a \ fixed \ positive \ \epsilon \in \mathbb{R}_+, \ then \ there \ exists \ a \ constant \ C \in \mathbb{R}_+ \ depending \ only \ on \end{array}$  $f, \alpha, \epsilon \text{ and } \rho, \text{ independent of } d_1 \text{ and } H_1, \text{ such that } |f(\alpha) - \xi|_p > \exp\left(-C\nu(M, N)\rho^k\right).$ 

Mahler Type Functions 191

To prove the proposition, we need the following lemmas.

**Lemma 3.4** Let  $M, N \in \mathbb{N}$  and N > 2. Then there exists a polynomial  $P_0 \in \mathbb{Z}_K[z, y] \setminus \{0\}$  with the following properties:

(i)  $1 \leq \deg_u P_0 \leq N$ ,  $\deg_z P_0 \leq M$ ;

(ii) 
$$H(P_0) \le C_8 M N g_1(N, \frac{1}{2} M N) g_2(N, \frac{1}{2} M N);$$
 (3.3)

(iii)  $\operatorname{ord}_0 P_0(z, f(z)) = \nu \ge \frac{1}{2} MN.$ 

Proof By Lemma 3.2 and Lemma 13 of Chapter 1 in [7] we can get the assertion easily.

**Lemma 3.5** Let  $M, N \in \mathbb{N}$ . Suppose  $P_0(z, y) = \sum_{n=0}^N p_n(z) y^n \in \mathbb{Z}_K[z, y] \setminus \{0\}$  satisfies the properties (i) to (iii) in Lemma 3.4, and define  $P_k \in \mathbb{Z}_K[z, y]$  by

$$P_k(z, f(z)) = Q_2(z, f(z))^{Nl^{k-1}} P_{k-1}(z^{\rho}, f(z^{\rho})),$$

for  $k \in \mathbb{N}$ . Set  $\mu = \max\{\rho, l\}$  and  $\eta(k) = \begin{cases} l^k & \text{for } l > 1, \\ k & \text{for } l = 1. \end{cases}$  Then the following inequalities hold:

(i)  $\deg_y P_k \leq Nl^k$ ;

(ii) 
$$\deg_z P_k \leq \begin{cases} M\rho^k + C_9N\mu^k & \text{for } l \neq \rho, \\ (M + C_9Nk)\rho^k & \text{for } l = \rho; \end{cases}$$

(iii)  $L(P_k) \le L(P_0)L^{N\eta(k)}, \ \Lambda(P_k) \le \Lambda(P_0)\Lambda^{N\eta(k)}.$ 

*Proof* For  $k \in \mathbb{N}$  and i = 1, 2, define

$$Q_{1,i}(z,y) = Q_i(z,y), \qquad Q_{k+1,i}(z,y) = Q_2(z,y)^{l^k} Q_{k,i} \left( z^{\rho}, \frac{Q_1(z,y)}{Q_2(z,y)} \right).$$

By induction, we have  $f(z^{\rho^k}) = \frac{Q_{k,1}(z,f(z))}{Q_{k,2}(z,f(z))}$  and

$$P_k(z,y) = \sum_{n=0}^{Nl^k} P_{k,n}(z)y^n = \sum_{n=0}^{N} p_n(z^{\rho^k}) Q_{k,1}(z,y)^n Q_{k,2}(z,y)^{N-n},$$
(3.4)

with  $P_{k,n}(z) \in \mathbb{Z}_K[z]$  and  $p_n(z)$  as in the hypothesis. From (3.4) and the definition of  $Q_{k,i}$ , we have  $\deg_y P_k \leq Nl^k$ , which proves (i). And by the definition of  $Q_{k,i}$  we get

$$\deg_z Q_{k,i} \le \begin{cases} s\mu^{k-1} (1 + \gamma_0^1 + \dots + \gamma_0^{k-1}) \le \frac{s}{1 - \gamma_0} \mu^{k-1} & \text{for } l \ne \rho, \\ ks\rho^{k-1} & \text{for } l = \rho, \end{cases}$$
(3.5)

where  $\gamma_0 = \frac{\min\{\rho,l\}}{\mu}$ . Also from  $\deg_z P_0 \leq M$  we see that for  $0 \leq n \leq N$ ,  $\deg p_n(z) \leq M$ , which implies  $\deg_z p_n(z^{\rho^k}) \leq M\rho^k$ . This together with (3.4) and (3.5) proves (ii). Furthermore, by the definition of  $P_k(z,y)$ , we have

$$L(P_k) \le L(Q_2^{Nl^{k-1}})L(P_{k-1}) \le L^{Nl^{k-1}}L(P_{k-1})$$

$$\le L^{Nl^{k-1}}L^{Nl^{k-2}}\cdots L^{Nl^0}L(P_0)$$

$$= L(P_0)L^{N(1+\cdots+l^{k-1})} \le L(P_0)L^{N\eta(k)},$$

and similarly,  $\Lambda(P_k) \leq \Lambda(P_0)\Lambda^{N\eta(k)}$ , which proves (iii). The proof of Lemma 3.5 is completed.

**Lemma 3.6** Let  $P_0(z,y)$  and  $P_k(z,y)$  be defined as in Lemma 3.5,  $\alpha$  be algebraic with  $0 < |\alpha|_p < 1$ . Suppose the conditions (1) and (2) of Proposition 3.3 are satisfied, and suppose  $\rho^k \geq C_3 \log(C_4 M N g_1(N,\nu) g_2(N,\nu))$  with  $\nu = \operatorname{ord}_0 P_0(z,f(z))$ . Then there holds

$$\exp(-C_{10}\nu\rho^k) < |P_k(\alpha, f(\alpha))|_p < \exp(-C_{11}\nu\rho^k).$$

*Proof* We may write

$$P_0(z,y) = \sum_{n=0}^{N} p_n(z)y^n = \sum_{n=0}^{N} \sum_{m=0}^{M} p_{nm}z^m y^n.$$

Wanq T. Q.

Then by the expansion  $\sum_{h=0}^{\infty} f_{j,h} z^h$  of  $f(z)^j$  we get

$$P_0(z^{\rho^k}, f(z^{\rho^k})) = \beta_{\nu} z^{\nu \rho^k} \left( 1 + \sum_{h=1}^{\infty} \frac{\beta_{\nu+h}}{\beta_{\nu}} z^{h\rho^k} \right).$$

where

$$\beta_{h+\nu} = \sum_{n=0}^{N} \sum_{m=0}^{\min\{M, h+\nu\}} p_{nm} f_{n,h+\nu-m}.$$
 (3.6)

From (3.6) we get  $|\beta_{h+\nu}|_p \leq g_2(N, h+\nu)$  and  $d_{N,\nu}\beta_{\nu} \in \mathbb{Z}_K$  because of  $|p_{nm}|_p \leq 1$  and  $|f_{n,h+\nu-m}|_p \leq g_2(N, h+\nu)$  by (3.2). By the fact that  $|d_{N,\nu}\beta_{\nu}|_p \geq \overline{|d_{N,\nu}\beta_{\nu}|}^{-[K:\mathbb{Q}]}$ , we obtain

$$|\beta_{\nu}|_{p}^{-1} \le |d_{N,\nu}|_{p} \overline{|d_{N,\nu}\beta_{\nu}|}^{[K:\mathbb{Q}]} \le \overline{|d_{N,\nu}\beta_{\nu}|}^{[K:\mathbb{Q}]}.$$
(3.7)

Note that by (3.6) and then by (3.1) and (3.3), we have

$$\overline{|\beta_{\nu}|} \leq MN \overline{|p_{nm}|} \overline{|f_{n,\nu-m}|} \leq MN \overline{|p_{nm}|} \overline{|f_{n,\nu}|}$$

$$\leq MNC_8MNg_1\left(N, \frac{1}{2}MN\right)g_2\left(N, \frac{1}{2}MN\right)g_1(N,\nu)$$

$$= C_8M^2N^2g_1\left(N, \frac{1}{2}MN\right)g_2\left(N, \frac{1}{2}MN\right)g_1(N,\nu). \tag{3.8}$$

Also by (3.1) we have  $d_{N,\nu} \leq g_2(N,\nu)$ . This in combination with (3.7) and (3.8) implies

$$|\beta_{\nu}|_{p}^{-1} \leq \left(C_{8}M^{2}N^{2}g_{1}\left(N, \frac{1}{2}MN\right)g_{2}\left(N, \frac{1}{2}MN\right)g_{1}(N, \nu)g_{2}(N, \nu)\right)^{[K:\mathbb{Q}]}$$

So

$$\left| \frac{\beta_{\nu+h}}{\beta_{\nu}} \alpha^{h\rho^{k}} \right|_{p} \leq \left( C_{8} M^{2} N^{2} g_{1} \left( N, \frac{1}{2} M N \right) g_{2} \left( N, \frac{1}{2} M N \right) g_{1} (N, \nu) g_{2} (N, \nu) \right)^{[K:\mathbb{Q}]} g_{2} (N, h + \nu) |\alpha|_{p}^{h\rho^{k}} \\
< \left( \left( \gamma_{0} M N g_{1} (N, \nu) g_{2} (N, \nu) \right)^{4[K:\mathbb{Q}]} |\alpha|_{p}^{\rho^{k}} \right)^{h}. \tag{3.9}$$

By choosing

$$C_3 = 4[K:\mathbb{Q}]/(-\log|\alpha|_p), \quad C_4 = \gamma_0$$

in the hypothesis  $\rho^k \geq C_3 \log(C_4 M N g_1(N, \nu) g_2(N, \nu))$ , we can further estimate (3.9) as

$$\left| \frac{\beta_{\nu+h}}{\beta_{\nu}} \alpha^{h\rho^k} \right|_p < 1, \ (h = 1, 2, \ldots),$$

which implies  $|P_0(\alpha^{\rho^k}, f(\alpha^{\rho^k}))|_p = |\beta_{\nu}\alpha^{\nu\rho^k}|_p$ . So by

$$g_2(N,\nu) \ge |\beta_{\nu}|_p$$

$$\geq \left( C_8 M^2 N^2 g_1 \left( N, \frac{1}{2} M N \right) g_2 \left( N, \frac{1}{2} M N \right) g_1(N, \nu) g_2(N, \nu) \right)^{-[K:\mathbb{Q}]} > e^{-\gamma_1 \nu \rho^k},$$

we get

$$e^{-\gamma_3\nu\rho^k} < \left|P_0(\alpha^{\rho^k}, f(\alpha^{\rho^k}))\right|_p \le g_2(N, \nu)|\alpha|_p^{\nu\rho^k} < e^{-\gamma_2\nu\rho^k}$$
.

Estimating  $Q_2(\alpha^{\rho^k}, f(\alpha^{\rho^k}))$  analogously to  $P_0(\alpha^{\rho^k}, f(\alpha^{\rho^k}))$ , we can get

$$e^{-\gamma_5 \rho^k} < |Q_2(\alpha^{\rho^k}, f(\alpha^{\rho^k}))|_p < \gamma_4.$$

From the definition of  $P_k(\alpha, f(\alpha))$ , we have

$$|P_k(\alpha, f(\alpha))|_p > e^{-\gamma_3 \nu \rho^k} e^{-\gamma_5 N(\rho^0 l^{k-1} + \dots + \rho^{k-1} l^0)} > \begin{cases} e^{-\gamma_3 \nu \rho^k - \gamma_5 N k \rho^{k-1}} & \text{for } l = \rho, \\ e^{-\gamma_3 \nu \rho^k - \gamma_5 N \mu^k} & \text{for } l \neq \rho, \end{cases}$$

and

$$|P_k(\alpha,f(\alpha))|_p < e^{-\gamma_2\nu\rho^k}\gamma_4^{N(l^{k-1}+\dots+l^0)} \le \begin{cases} e^{-\gamma_2\nu\rho^k}\gamma_4^{Nk} & \text{for } l=1, \\ e^{-\gamma_2\nu\rho^k}\gamma_4^{Nkl^{k-1}} & \text{for } l>1. \end{cases}$$

Mahler Type Functions 193

Finally, in view of  $\nu \geq \frac{1}{2}MN$  and  $M \geq \gamma_7(\frac{\mu}{\rho})^k$ , by the conditions (1) and (2) of Proposition 3.3, the desired estimate follows immediately.

**Lemma 3.7** Let  $\alpha, \xi \in \mathbb{C}_p$  and  $P_k(z, y)$  be defined as in Lemma 3.5. Suppose the conditions (1) to (3) in Proposition 3.3 are satisfied. Then there holds

$$|P_k(\alpha, f(\alpha)) - P_k(\alpha, \xi)|_p < e^{C_{12}MN\rho^k} |f(\alpha) - \xi|_p.$$

*Proof* By (3.4) and the assumption of  $|\alpha|_p < 1$ , and then by  $M \ge \Gamma(\mu/\rho)^k$ , we get

$$|P_k(\alpha, f(\alpha)) - P_k(\alpha, \xi)|_p \le (\gamma_2 \max\{1, |\xi|_p, |f(\alpha)|_p\})^{Nl^k} |f(\alpha) - \xi|_p$$

$$< e^{\gamma_0 Nl^k} |f(\alpha) - \xi|_p \le e^{\gamma_1 M N \rho^k} |f(\alpha) - \xi|_p.$$

This completes the proof.

**Lemma 3.8** Suppose that  $f(z_1, z_2) \in \mathbb{Z}_K[z_1, z_2]$  and  $\deg_{z_i} f \leq d_i$  (i = 1, 2). Let  $\alpha_1, \alpha_2$  be algebraic numbers with  $\deg(\alpha_i) \leq n_i (i = 1, 2)$  and let  $\lambda = [\mathbb{Q}(\alpha_1, \alpha_2) : \mathbb{Q}]$ . If  $\xi = f(\alpha_1, \alpha_2) \neq 0$ , then  $|\xi|_p \geq L(f)^{-\lambda} \prod_{i=1}^2 (2 \deg(\alpha_i) H(\alpha_i))^{-\lambda d_i/n_i}$ .

Proof See Lemma 5 in [6].

**Lemma 3.9** Let  $\xi$  be algebraic with  $\deg(\xi) \leq d$ ,  $H(\xi) \leq H$ . Suppose that the assumptions of Lemma 3.6 are satisfied and that

$$|f(\alpha) - \xi|_p \le \frac{1}{2} \exp(-C_{12}MN\rho^k - C_{10}\nu\rho^k).$$
 (3.10)

Then

$$|P_k(\alpha,\xi)|_p \ge \begin{cases} \exp(-C_{13}d(M\rho^k + C_9N\mu^k))H^{-C_{14}Nl^k} & \text{for } l \ne \rho, \\ \exp(-C_{13}d(M + C_9Nk)\rho^k)H^{-C_{14}N\rho^k} & \text{for } l = \rho. \end{cases}$$

*Proof* By Lemmas 3.6, 3.7 and (3.10) we get

$$|P_k(\alpha,\xi)|_p = |P_k(\alpha,f(\alpha))|_p > \frac{1}{2}\exp(-C_{10}\nu\rho^k) \neq 0.$$

By Lemma 3.8 and Lemma 3.5 we have

$$|P_k(\alpha,\xi)|_p \ge \Lambda(P_k)^{-[K:\mathbb{Q}]} (2\deg(\alpha)H(\alpha))^{-\frac{[K:\mathbb{Q}]}{\deg(\alpha)}} \deg_z P_k (2\deg(\xi)H(\xi))^{-\frac{[K:\mathbb{Q}]}{\deg(\xi)}} \deg_y P_k$$

$$\ge \begin{cases} \left(\Lambda^{N\eta(k)} 2MNH(P_0)\right)^{-[K:\mathbb{Q}]} \exp(-\gamma_0(M\rho^k + C_9N\mu^k))(2dH)^{-\gamma_1Nl^k/d} & \text{for } l \ne \rho, \\ \left(\Lambda^{N\eta(k)} 2MNH(P_0)\right)^{-[K:\mathbb{Q}]} \exp(-\gamma_0(M + C_9Nk)\rho^k)(2dH)^{-\gamma_1N\rho^k/d} & \text{for } l = \rho. \end{cases}$$

This in combination with the choices of M, N and k in Proposition 3.3 implies the desired estimate for  $|P_k(\alpha,\xi)|_p$ .

*Proof of Proposition* 3.3 Assume (3.10) holds, and we show that the assumption leads to a contradiction. When  $\sigma \neq 1$ , by Lemmas 3.4 to 3.9, we see that

$$\exp(-\gamma_0 M N \rho^k) > |P_k(\alpha, f(\alpha))|_p \ge |P_k(\alpha, \xi)|_p - |P_k(\alpha, \xi) - P_k(\alpha, f(\alpha))|_p$$
$$> \exp(-C_{13} d_1 (M \rho^k + C_9 N \mu^k)) H_1^{-C_{14} N l^k} - \exp(-\gamma_1 \nu \rho^k).$$

Taking the logarithms we have  $Nl^k \log H_1 > \gamma_2 M N \rho^k - \gamma_3 d_1 (M \rho^k + N \mu^k)$ . In the case of  $\sigma > 1$ , by the choices of M and N in condition (2) of Proposition 3.3, we obtain

$$\log H_1 > \gamma_4 M \rho^{(1-\sigma)k} - \gamma_5 d_1 \left( \frac{M}{N} \rho^{(1-\sigma)k} + 1 \right) \ge \gamma_6 d_1 \rho^{\epsilon k},$$

provided that  $N = [C_1 d_1]$  with  $C_1 = 2\gamma_5/\gamma_4$  and k is large enough, but this contradicts the condition (4) in this proposition. In the case of  $\sigma < 1$ , we have

$$\log H_1 > \gamma_4 M \rho^{(1-\sigma)k} - \gamma_5 d_1 \left(\frac{M}{N} + 1\right) \rho^{(1-\sigma)k} \ge \gamma_7 d_1 \rho^{(1-\sigma)k},$$

provided that  $N = [C_1 d_1]$  and  $M = [C_2 d_1]$  with  $C_1 = C_2 = 3\gamma_5/\gamma_4$ , which also contradicts the condition (4) in this proposition. When  $\sigma = 1$ , we obtain  $Nl^k \log H_1 > \gamma_2 MN\rho^k - \gamma_3 d_1(M + 1)$ 

Wanq T. Q.

 $Nk)\rho^k$ . By the choices of M and N in condition (2) of this proposition, providing that  $C_1 = C_2 = 3\gamma_3/\gamma_2$  and k is large enough, we have

$$\log H_1 > \gamma_2 M - \gamma_3 d_1 \left(\frac{M}{N} + k\right) \ge \gamma_3 d_1 \rho^{\epsilon k},$$

contradicting the condition (4) as above. Thus we prove the converse of (3.10). This together with  $\frac{1}{2}MN \le \nu \le \nu(M,N)$  implies the desired result. The proof of Proposition 3.3 is completed.

**Lemma 3.10** Suppose that  $\xi \in K$ ,  $\deg(\xi) \leq d$ ,  $H(\xi) \leq H$  and  $\zeta \in \mathbb{C}_p$ . If  $|\zeta - \xi|_p > e^{-\phi(d,H)}$ , then for any polynomial  $Q(z) \in \mathbb{Z}[z]$ ,  $\deg Q \leq d$  and  $H(Q) \leq H$ , we have

$$|Q(\zeta)|_n > e^{-\phi(d,H) - (d\log H + (\frac{3d}{2} - 1)\log(d+1))}$$

*Proof* See Lemma 8 in [6].

Now we come to prove Theorem 2. Let  $\xi$  be a root of Q(x). Then  $\deg(\xi) \leq d$  and  $H(\xi) \leq H$ . If  $\sigma \geq 1$ , we take  $N = [C_1 d]$  and  $M = [C_2 d\rho^{(\sigma - 1 + \epsilon)k}]$  with

$$k = \left[ \frac{1}{\log \rho} \log \left( (d \log(d+1))^{\frac{2}{2-\sigma-\epsilon}} + \left( \frac{\log H}{d} \right)^{\frac{1}{\epsilon}} \right) + \gamma_1 \right]$$

and suitable constants  $C_1, C_2, \gamma_1, \epsilon \in \mathbb{R}_+$ ,  $\epsilon < 2 - \sigma$  such that the conditions (1) to (4) of Proposition 3.3 are satisfied. By Lemma 3.1 and Proposition 3.3 we have

$$|f(\alpha) - \xi|_p > \exp(-\gamma_2 M N \rho^k) \ge \exp(-\gamma_2 C_1 C_2 d^2 \rho^{(\sigma + \epsilon)k})$$

$$\geq \exp\left(-\gamma_3 d^2 \left( (d\log(d+1))^{\frac{2}{2-\sigma-\epsilon}} + \left(\frac{\log H}{d}\right)^{\frac{1}{\epsilon}}\right)^{\sigma+\epsilon}\right). \tag{3.11}$$

If  $\sigma < 1$ , take  $N = [C_1 d]$ ,  $M = [C_2 d]$  and

$$k = \left[\frac{1}{\log \rho} \log \left( d^2 \log(d+1) + \left(\frac{\log H}{d}\right)^{\frac{1}{1-\sigma}} \right) + \gamma_1 \right].$$

Then

$$|f(\alpha) - \xi|_p > \exp\left(-\gamma_3 d^2 \left(d^2 \log(d+1) + \left(\frac{\log H}{d}\right)^{\frac{1}{1-\sigma}}\right)\right). \tag{3.12}$$

Finally, by Lemma 3.10, (3.11) and (3.12) we can complete the proof of Theorem 2.

**Acknowledgements** I am grateful to my advisor, Professor Xu Guang Shan for his encouragement and numerous valuable suggestions on the improvement of the original draft of this paper.

#### References

- Mahler, K.: Arithmetische eigenschaften der lösungen einer klasse von funktionalgleichungen. Math. Ann., 101, 342–366 (1929)
- [2] Mahler, K.: Über das verschwinden von potenzreihen mehrerer veränderlichen in speziellen punktfolgen. *Math. Ann.*, **103**, 573–587 (1930)
- [3] Mahler, K.: Arithmetische eigenschaften einer klasse transzendental-transzendenter funktionen. *Math. Z.*, **32**, 545–585 (1930)
- [4] Nishioka, K.: Mahler functions and transcendence, Lect. Notes Math., 1631, Springer, Berlin, 1996
- [5] Nishioka, K., Töpfer, T.: Transcendence measures and nonlinear functional equations of Mahler type. Arch. Math. Conf., 57, 370–378 (1991)
- [6] Molchanov, S. M.: On the p-adic measure for the values of functions satisfying some functional equations. Vestn. Mosk. Univ., Ser. Mat., 38(2), 31–37 (1983)
- [7] Zhu, Y. C., Xu, G. S.: Introduction to transcendental numbers, Science Press, Beijing, 2003 (in Chinese)