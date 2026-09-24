# *p*-adic Transcendence Measures for the Values of Functions Satisfying Algebraic Functional Equation of Mahler Type

WANG Tian-qin\*, XU Guang-shan

(Academy of Mathematics and System Sciences, Chinese Academy of Sciences, Beijing, 100080, P. R. China)

**Abstract:** In this paper, we give the *p*-adic transcendence measures for the values of functions satisfying algebraic functional equation of Mahler type.

**Key words:** *p*-adic transcendence measure; algebraic functional equation; Mahler type function

**MR(1991) Subject Classification:** 11J61; 11J82; 11J91 / CLC number: O156

**Document code:** A **Article ID:** 1000-0917(2006)04-0463-13

## 1 Introduction and the Main Results

In [1], [2] and [3] K. Mahler investigated the transcendence and algebraic independence for the values of functions satisfying some functional equations. 37 years later in his survey article<sup>[4]</sup>, he stated three new problems, the third one deals with algebraic functional equation of the type

$$P(z, f(z), f(z^d)) = 0. \tag{1}$$

In 1982, K. Nishioka<sup>[5]</sup> proved the transcendence of the values of functions satisfying algebraic functional equation (1). In article [6], T. -Q. Wang gives a *p*-adic analogue of the article [5]. Recently, T. Töpfer<sup>[7]</sup> obtained the transcendence measures for the values of functions satisfying functional equation (1). In this paper, we will give a *p*-adic analogue of the article [7].

To state the main results, we need the following notations. Throughout this paper, we let *p* denote a fixed prime number and  $\mathbb{Q}_p$  the completion of the rational field  $\mathbb{Q}$  with respect to the *p*-adic valuation  $|\cdot|_p$  on  $\mathbb{Q}$ . We denote by  $\mathbb{C}_p$  the completion of the algebraic closure of  $\mathbb{Q}_p$ ,  $K \subseteq \mathbb{C}_p$  an algebraic number field which is a finite extension of  $\mathbb{Q}$ , and  $\mathbb{O}_K$  the ring of algebraic integers in  $K$ . For algebraic number  $\alpha$  let  $\overline{|\alpha|}$ , the house of  $\alpha$ , denote the maximum of the absolute values of all the conjugates of  $\alpha$ . For a polynomial  $P$  with algebraic coefficients, the height  $H(P)$  and the length  $L(P)$  is defined as the maximum of the houses of the coefficients and the sum of the houses of the coefficients respectively, and the degree  $\deg(\alpha)$ , the height  $H(\alpha)$  and the length  $L(\alpha)$  is defined as the degree, the height and the length of the minimal polynomial of algebraic number  $\alpha$  respectively. We denote  $\mathbb{N}_0 = \mathbb{N} \cup \{0\}$ .

**Theorem** Let  $f : U \rightarrow \mathbb{C}_p$  be holomorphic in a neighborhood  $U$  of  $0 \in \mathbb{C}_p$ ,  $U \subset \{z | |z|_p < 1\}$ , and be transcendental over  $\mathbb{C}_p(z)$ , with an expansion  $f(z) = \sum_{h=0}^{\infty} f_h z^h$  of coefficients  $f_h \in K$ . Suppose that  $f(z)$  satisfies the following functional equation

$$P(z, f(z), f(z^d)) = 0,$$

where  $P \in K[z, y, u]$ ,  $\deg_u P = m \geq 1$  and  $d \geq 2$  a fixed positive integer. Assume  $\alpha \in K \cap U \setminus \{0\}$  and  $P(\alpha^{d^k}, f(\alpha^{d^k}), u) \neq 0$  for all  $k \in \mathbb{N}_0$ . If the conditions

$$\begin{aligned} d^2 > m^2 & \max \{d, \deg_y P\}, \\ d > m & \deg_y P \end{aligned} \tag{2}$$

are satisfied, then for all polynomials  $Q \in \mathbb{Z}[y] \setminus \{0\}$  with  $\deg_y Q \leq D$ ,  $H(Q) \leq H$ , where  $D$  and  $H$  positive numbers, the inequality

$$|Q(f(\alpha))|_p \geq \exp \left( -cD^2 \left( D^{\mu_1} + \frac{\log H}{D} \right)^{\mu_2} \right)$$

with  $\sigma = \frac{2 \log(md)}{\log d}$  and

$$\begin{aligned} \mu_1 &= (\sigma \log d - \log(m^2 d \deg_y P)) \left( \frac{2}{(3 - \sigma) \log d} + \varepsilon \right), \\ \mu_2 &= \frac{(\sigma - 1) \log d + \log m}{\sigma \log d - \log(m^2 d \deg_y P)} \end{aligned}$$

holds for all sufficiently small  $\varepsilon \in \mathbb{R}_+$ , where the constant  $c \in \mathbb{R}_+$  depends on  $f$ ,  $\alpha, \varepsilon$  and  $K$ .

We give the following two remarks to compare our Theorem with the known results:

**Remark 1** Molchanov's result in [8] with  $s = 1$  is a special case of our Theorem. This can be seen by considering the case  $\deg_y P = \deg_u P = 1$  in our Theorem, since then

$$\sigma = 2, \mu_1 = 2 + \varepsilon \log d = 2 + \bar{\varepsilon}, \mu_2 = 1,$$

and so

$$|Q(f(\alpha))|_p \geq \exp (-cD (D^{3+\bar{\varepsilon}} + \log H)).$$

**Remark 2** Theorem 2 in [6] is a corollary of our Theorem apart from an additional minor factor  $D^{\bar{\varepsilon}}$ . This can be deduced easily by taking  $m = 1$  in our Theorem, since then

$$\sigma = 2, \delta = \frac{\log(\deg_y P)}{\log d}, \mu_1 = 2(1 - \delta) + \bar{\varepsilon}, \mu_2 = (1 - \delta)^{-1},$$

and so

$$|Q(f(\alpha))|_p \geq \exp \left( -cD^2 \left( D^{2(1-\delta)+\bar{\varepsilon}} + \frac{\log H}{D} \right)^{\frac{1}{1-\delta}} \right).$$

At the end of this section, we note that by the definition of  $\sigma$ , we have  $d^{\sigma-2} = m^2$ , then by (2) we have  $d > m^2$ , so  $2 \leq \sigma < 3$ .

## 2 Preliminaries

From now on, we use  $c_1, c_2, \dots$  to denote positive constants depending only on  $f, \alpha, \varepsilon$  and  $K$ . We first give the following Propositions for the proof of the Theorem.

**Proposition 1** Assume that  $f$  is holomorphic in a neighborhood of  $z = 0$ , transcendental over  $\mathbb{C}_p(z)$ , and satisfies

$$P(z, f(z), f(z^d)) = 0,$$

with  $P \in \mathbb{C}_p[z, y, u] \setminus \{0\}$  and  $m = \deg_u P \geq 1$ . If

$$d > m \deg_y P,$$

then for each polynomial  $R \in \mathbb{C}_p[z, y] \setminus \{0\}$  with  $\deg_y R \leq N$  and  $\deg_z R \leq M$ , where  $M, N \in \mathbb{N}$ , the inequality

$$\text{ord}_0 R(z, f(z)) \leq c_1 M(N + M)$$

holds.

**Proof** The proof of the Proposition is analogous to the proof of Proposition 1 in [7]. The only difference is that we need to replace  $\mathbb{C}(z, y)$ ,  $\mathbb{C}[z, y]$  and  $\mathbb{C}(z)$  there by  $\mathbb{C}_p(z, y)$ ,  $\mathbb{C}_p[z, y]$  and  $\mathbb{C}_p(z)$  respectively.

**Proposition 2** Let  $f(z) = \sum_{h=0}^{\infty} f_h z^h$  be a power series with algebraic coefficients which is holomorphic in  $U$  and satisfies the functional equation

$$P(z, f(z), f(z^d)) = 0$$

in  $U$  where  $P \in K[z, y, u] \setminus \{0\}$  and  $\deg_u P \geq 1$ . Let  $f^j(z) = \sum_{h=0}^{\infty} f_h^{(j)} z^h$ , and  $\varepsilon \in \mathbb{R}_+$  be an arbitrary small number. Then there exists an integer  $D_0 \in \mathbb{N}$  such that for  $j \in \mathbb{N}$  and  $h \in \mathbb{N}_0$ 

- (i)  $f_h \in K$ ;
- (ii)  $|f_h| \leq \exp(c_2(1 + h^{1+\varepsilon}))$ ,  $D_0^{1+h} f_h \in \mathbb{O}_K$ ;
- (iii)  $|f_h^{(j)}| \leq \exp(c_3(j + h^{1+\varepsilon}))$ ,  $D_0^{j+h} f_h^{(j)} \in \mathbb{O}_K$ .

**Proof** See Proposition 2 in [7].

**Proposition 3** Suppose that  $S, U_1, \dots, U_n \in \mathbb{C}_p$  satisfying

$$S^n + U_1 S^{n-1} + \dots + U_n = 0$$

with

$$-X_1 \leq \log |S|_p \leq -X_2, \log |U_i|_p \leq Y, \quad 1 \leq i \leq n$$

for  $X_1, X_2, Y \in \mathbb{R}_+$ . Then there exists  $j \in \{1, 2, \dots, n\}$  such that

$$\exp(-nX_1 - Y) \leq |U_j|_p \leq \exp(-X_2 + Y).$$

$$|U_i|_p > e^{-X_2 + Y} \tag{2.1}$$

or

$$|U_i|_p < e^{-nX_1-Y}. \tag{2.2}$$

We show that the assumption leads to a contradiction.

Let  $I$  and  $J$  be the sets of  $i$  satisfying (2.1) and (2.2) respectively. It is obvious that  $I \cap J = \emptyset$ . We can assume  $I \neq \emptyset$  (otherwise, we have  $e^{-nX_1} \leq |S^n|_p = \left| \sum_{i \in J} U_i S^{n-i} \right|_p < e^{-nX_1-Y} < e^{-nX_1}$ , a contradiction). Let  $i_0 = \max\{i \mid i \in I\}$ ,  $I_0 = I \setminus \{i_0\}$ . We have

$$U_{i_0} S^{n-i_0} = -S^n - \sum_{i \in I_0} U_i S^{n-i} - \sum_{i \in J} U_i S^{n-i},$$

i.e.,

$$U_{i_0} = -S^{i_0} - \sum_{i \in I_0} U_i S^{i_0-i} - \sum_{i \in J} U_i S^{i_0-i}.$$

Since

$$\begin{aligned} \left| \sum_{i \in I_0} U_i S^{i_0-i} \right|_p &\leq e^Y |S|_p \leq e^{Y-X_2}, \\ \left| \sum_{i \in J} U_i S^{i_0-i} \right|_p &< e^{-nX_1-Y} \max\{|S|_p^{i_0-i} \mid i \in J\} \leq e^{-nX_1-Y} e^{X_1(n-1)} = e^{-X_1-Y}, \\ |S^{i_0}|_p &\leq |S|_p \leq e^{-X_2} < e^{-X_2+Y}, \end{aligned}$$

we obtain

$$|U_{i_0}|_p \leq \max(e^{Y-X_2}, e^{-X_1-Y}) = e^{-X_2+Y},$$

which contradicts with  $i_0 \in I$ . Thus the assertion holds.

**Proposition 4** Suppose that  $K$  is an algebraic number field,  $A(x_1, x_2) \in \mathbb{O}_K[x_1, x_2]$  with  $\deg_{x_i} A \leq d_i$ , ( $i = 1, 2$ ). Let  $\alpha_1, \alpha_2$  be algebraic numbers with  $\deg(\alpha_i) \leq n_i$ ,  $i = 1, 2$ .  $\lambda = [K(\alpha_1, \alpha_2) : \mathbb{Q}]$ . If  $\xi = A(\alpha_1, \alpha_2) \neq 0$ , then

$$|\xi|_p \geq L(A)^{-\lambda} \prod_{i=1}^2 L(\alpha_i)^{-\frac{\lambda d_i}{n_i}}.$$

**Proof** See Lemma 5 in [8].

### 3 Construction of the Auxiliary Functions

Without loss of generality, we can assume that the coefficients of the polynomial  $P$  are integers in  $K$ . We first give the following lemmas for the proof of the theorem.

**Lemma 1** For  $M, N \in \mathbb{N}$ ,  $M, N > c_0$ , there exists  $R(z, y) \in \mathbb{O}_K[z, y] \setminus \{0\}$  such that

- (i)  $\deg_y R \leq M$ ,  $\deg_z R \leq N$ ;
- (ii)  $L(R) \leq \exp(c_4(MN)^{1+\varepsilon})$ ;
- (iii)  $\nu = \text{ord}_0 R(z, f(z)) \geq c_5 MN$  for arbitrary small but fixed  $\varepsilon \in \mathbb{R}_+$ .

**Lemma 2** For  $R(z, y)$  as in Lemma 1, suppose that  $k \in \mathbb{N}$  and  $d^k \geq c_6 \nu^{1+\varepsilon}$ , then there holds

$$\exp(-c_7 \nu d^k) \leq |R(\alpha^{d^k}, f(\alpha^{d^k}))|_p \leq \exp(-c_8 \nu d^k).$$

**Proof** We may write  $R(z, f(z)) = \sum_{h=0}^{\infty} \beta_h z^h$ . Then by Lemma 1 we get

$$R(\alpha^{d^k}, f(\alpha^{d^k})) = \beta_\nu \alpha^{\nu d^k} \left( 1 + \sum_{t=1}^{\infty} \frac{\beta_{t+\nu}}{\beta_\nu} \alpha^{td^k} \right),$$

where

$$\beta_h = \sum_{i=0}^{\min(N, h)} \sum_{j=0}^M R_{ij} f_{h-i}^{(j)}, \quad h \geq c_5 MN \quad (3)$$

with  $R_{ij} \in \mathbb{O}_K$ ,  $D_0^{h+M} \beta_h \in \mathbb{O}_K$ . (3) together with Lemma 2.2 in [6] yields

$$|\beta_h|_p \leq D_0^{h+M}.$$

By (3), Lemma 1 and Proposition 2, we have

$$|\overline{\beta_h}| \leq MN |\overline{R_{ij}}| |\overline{f_{h-i}^{(j)}}| \leq \exp(\gamma_1 (MN)^{1+\varepsilon} + h^{1+\varepsilon}),$$

which together with Lemma 2.2 in [6] implies

$$|\beta_\nu|_p \geq \max(|\overline{\beta_\nu}|, \text{den}(\beta_\nu))^{-[K:\mathbb{Q}]} \geq \exp(-\gamma_2 \nu^{1+\varepsilon}).$$

Hence

$$\left| \frac{\beta_{t+\nu}}{\beta_\nu} \alpha^{td^k} \right|_p \leq D_0^{t+\nu+M} \exp(\gamma_2 \nu^{1+\varepsilon}) |\alpha|_p^{td^k} \leq (\exp(\gamma_3 \nu^{1+\varepsilon} - \gamma_4 d^k))^t < 1$$

provided that  $d^k \geq c_6 \nu^{1+\varepsilon}$ . Therefore

$$|R(\alpha^{d^k}, f(\alpha^{d^k}))|_p = |\beta_\nu \alpha^{\nu d^k}|_p.$$

By  $e^{-\gamma_2 \nu^{1+\varepsilon}} \leq |\beta_\nu|_p \leq D_0^{\nu+M}$  and  $0 < |\alpha|_p < 1$  we obtain

$$\exp(-c_7 \nu d^k) \leq |R(\alpha^{d^k}, f(\alpha^{d^k}))|_p \leq \exp(-c_8 \nu d^k).$$

The proof is complete.

For abbreviation we put from now on  $\tau_k = \alpha^{d^k}$ ,  $\varphi_k = f(\alpha^{d^k})$  for  $k \in \mathbb{N}_0$ . Since  $P(\tau_{k-1}, \varphi_{k-1}, u) = \sum_{j=0}^m P_j(\tau_{k-1}, \varphi_{k-1}) u^j \neq 0$  for  $k \in \mathbb{N}$ , we define

$$m_k = \max\{0 \leq j \leq m \mid P_j(\tau_{k-1}, \varphi_{k-1}) \neq 0\}.$$

$$(P_{m_k}(\tau_{k-1}, \varphi_{k-1}) \varphi_k)^{m_k+l} = \sum_{j=0}^{m_k-1} P_{l,j}^{(k)}(\tau_{k-1}, \varphi_{k-1}) (P_{m_k}(\tau_{k-1}, \varphi_{k-1}) \varphi_k)^j$$

with

$$\begin{aligned} P_{l,j}^{(k)} &\in \mathbb{O}_K[z, y], \\ \deg_z P_{l,j}^{(k)} &\leq (m_k + l - j) \deg_z P, \\ \deg_y P_{l,j}^{(k)} &\leq (m_k + l - j) \deg_y P, \\ L(P_{l,j}^{(k)}) &\leq 2^l L(P)^{m_k+l-j}. \end{aligned}$$

**Proof** See Lemma 5 in [7].

**Lemma 4** Suppose that  $k \in \mathbb{N}$  and  $R(z_1, y_1) \in \mathbb{O}_K[z_1, y_1]$ . Then there exists

$$R^*(z_0, y_0, v) = \sum_{j=0}^{m_k-1} R_j^*(z_0, y_0) v^j \in \mathbb{O}_K[z_0, y_0, v]$$

with

$$\begin{aligned} \deg_v R^* &\leq m_k - 1, \\ \deg_{y_0} R_j^* &\leq (\deg_{y_1} R - j) \deg_y P, \\ \deg_{z_0} R_j^* &\leq (\deg_{y_1} R - j) \deg_z P + d \deg_{z_1} R, \\ L(R_j^*) &\leq (2^{\deg_{y_1} R - m_k + 1} + 1) L(R) L(P)^{\deg_{y_1} R - j} \end{aligned}$$

such that

$$R^*(\tau_{k-1}, \varphi_{k-1}, P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k) = P_{m_k}(\tau_{k-1}, \varphi_{k-1})^{\deg_{y_1} R} R(\tau_k, \varphi_k).$$

**Proof** We may write  $R(z_1, z_2) = \sum_{i=0}^{\deg_{z_1} R} \sum_{j=0}^{\deg_{y_1} R} R_{ij} z_1^i y_1^j$ . Then by Lemma 3 we get by direct computations

$$\begin{aligned} &P_{m_k}(\tau_{k-1}, \varphi_{k-1})^{\deg_{y_1} R} R(\tau_k, \varphi_k) \\ &= \sum_{i=0}^{\deg_{z_1} R} \sum_{j=0}^{\deg_{y_1} R} R_{ij} \tau_k^i \varphi_k^j P_{m_k}(\tau_{k-1}, \varphi_{k-1})^{\deg_{y_1} R} \\ &= \sum_{j=0}^{m_k-1} \sum_{i=0}^{\deg_{z_1} R} R_{ij} \tau_k^i P_{m_k}(\tau_{k-1}, \varphi_{k-1})^{\deg_{y_1} R-j} (P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^j \\ &\quad + \sum_{j=0}^{m_k-1} \sum_{i=0}^{\deg_{z_1} R} \sum_{\mu=0}^{\deg_{y_1} R - m_k} R_{i,\mu+m_k} \tau_k^i P_{m_k}(\tau_{k-1}, \varphi_{k-1})^{\deg_{y_1} R - m_k - \mu} P_{\mu,j}^{(k)}(\tau_{k-1}, \varphi_{k-1}) \\ &\quad \times (P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^j. \end{aligned}$$

So

$$\begin{aligned} R_j^*(z_0, y_0) &= \sum_{i=0}^{\deg_{z_1} R} R_{ij} z_0^{di} P_{m_k}(z_0, y_0)^{\deg_{y_1} R-j} \\ &\quad + \sum_{i=0}^{\deg_{z_1} R} \sum_{\mu=0}^{\deg_{y_1} R - m_k} R_{i,\mu+m_k} z_0^{di} P_{m_k}(z_0, y_0)^{\deg_{y_1} R - m_k - \mu} P_{\mu,j}^{(k)}(z_0, y_0). \end{aligned}$$

Now the bounds for  $\deg_v R^*$  is obvious, and the inequalities in Lemma 3 imply the estimates for  $\deg_{y_0} R_j^*$  and  $\deg_{z_0} R_j^*$ . The length can be bounded by

$$\begin{aligned} L(R_j^*) &\leq L(R)L(P)^{\deg_{y_1} R-j} + L(R)L(P)^{\deg_{y_1} R-j} 2^{\deg_{y_1} R-m_k+1} \\ &= (2^{\deg_{y_1} R-m_k+1} + 1)L(R)L(P)^{\deg_{y_1} R-j}. \end{aligned}$$

This completes the proof.

**Lemma 5** Suppose that  $R^*(z_0, y_0, v) \in \mathcal{O}_K[z_0, y_0, v]$  with  $\deg_v R^* \leq m_k - 1$  is the polynomial of Lemma 4. Then there exist polynomials  $U_1(z_0, y_0), \dots, U_{m_k}(z_0, y_0) \in \mathcal{O}_K[z_0, y_0]$  such that

$$R^{*m_k} + U_1 R^{*m_k-1} + \dots + U_{m_k} = 0$$

for  $(z_0, y_0, v) = (\tau_{k-1}, \varphi_{k-1}, P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)$  and

$$\begin{aligned} \deg_{y_0} U_l &\leq m_k \deg_y P \deg_{y_1} R, \\ \deg_{z_0} U_l &\leq m_k (\deg_z P \deg_{y_1} R + d \deg_{z_1} R), \\ L(U_l) &\leq \exp(c_9 m_k (\deg_{y_1} R + m_k)) L(R)^{m_k} \end{aligned}$$

for  $l = 1, 2, \dots, m_k$ .

**Proof** From the representation  $R^*(z_0, y_0, v) = \sum_{j=0}^{m_k-1} R_j^*(z_0, y_0) v^j$ , for  $\mu \in \{0, \dots, m_k - 1\}$ , we get by some calculations based on Lemmas 3 and 4

$$\begin{aligned} &R^*(\tau_{k-1}, \varphi_{k-1}, P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)(P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^\mu \\ &= \sum_{j=0}^{m_k-1} \left( R_{j-\mu}^*(\tau_{k-1}, \varphi_{k-1}) + \sum_{q=0}^{\mu-1} R_{q+m_k-\mu}^*(\tau_{k-1}, \varphi_{k-1}) P_{q,j}^{(k)}(\tau_{k-1}, \varphi_{k-1}) \right) (P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^j \\ &= \sum_{j=0}^{m_k-1} R_{j,\mu}(\tau_{k-1}, \varphi_{k-1}) (P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^j \end{aligned}$$

with  $R_{j-\mu}^*(\tau_{k-1}, \varphi_{k-1}) = 0$  if  $j < \mu$ , and

$$R_{j,\mu}(z_0, y_0) = R_{j-\mu}^*(z_0, y_0) + \sum_{q=0}^{\mu-1} R_{q+m_k-\mu}^*(z_0, y_0) P_{q,j}^{(k)}(z_0, y_0).$$

where

$$\begin{aligned} \deg_{z_0} R_{j,\mu} &\leq \deg_z P(\deg_{y_1} R - (j - \mu)) + d \deg_{z_1} R, \\ \deg_{y_0} R_{j,\mu} &\leq \deg_y P(\deg_{y_1} R - (j - \mu)), \\ L(R_{j,\mu}) &\leq L(R_{j-\mu}^*) + \sum_{q=0}^{\mu-1} L(R_{q+m_k-\mu}^*) L(P_{q,j}^{(k)}) \\ &\leq 2^{\deg_{y_1} R + \mu + 2} L(R)L(P)^{\deg_{y_1} R - (j - \mu)}. \end{aligned}$$

$$\sum_{j=0}^{m_k-1} (R_{j,\mu}(\tau_{k-1}, \varphi_{k-1}) - \delta_{j,\mu} R^*(\tau_{k-1}, \varphi_{k-1}, P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)) (P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^j = 0,$$

where

$$\delta_{j,\mu} = \begin{cases} 1, & \text{if } j = \mu, \\ 0, & \text{else.} \end{cases}$$

Thus the linear equation system

$$\sum_{j=0}^{m_k-1} (R_{j,\mu}(\tau_{k-1}, \varphi_{k-1}) - \delta_{j,\mu} R^*(\tau_{k-1}, \varphi_{k-1}, P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)) x_j = 0$$

(for  $\mu = 0, \dots, m_k - 1$ ) of  $m_k$  equations has nontrivial solution

$$x_j = (P_{m_k}(\tau_{k-1}, \varphi_{k-1})\varphi_k)^j, \quad j = 0, \dots, m_k - 1.$$

Hence the determinant of the matrix of coefficients of the linear equation system must vanish. By expanding the determinant with respect to the powers of  $R^*$  we obtain

$$R^{*m_k} + U_1 R^{*m_k-1} + \dots + U_{m_k} = 0$$

with  $U_l \in \mathbb{O}_K[z_0, y_0]$ . Since  $U_l$  are sums of products of the form

$$R_{j_1, \sigma(j_1)} \cdots R_{j_s, \sigma(j_s)},$$

where  $j_1, \dots, j_s$  are pairwise distinct,  $s \leq m_k$  and  $\sigma$  is a permutation of  $\{0, \dots, m_k - 1\}$ , we can deduce the bounds for  $U_l$  analogously to Lemma 7 in [7]. The proof is complete.

**Lemma 6** For all  $M, N, k \in \mathbb{N}$  with  $N \geq M$  and  $d^k \geq c_{10} \nu^{1+\epsilon}$  for  $\epsilon \in \mathbb{R}_+$ , there exist polynomials  $R_j \in \mathbb{O}_K[z, y]$ ,  $j = 0, 1, \dots, k$ , such that for  $j = 0$ 

$$\deg_y R_0 = d_{1,0} \leq M,$$

$$\deg_z R_0 = d_{2,0} \leq N,$$

$$\log L(R_0) = L_0 \leq c_4 (MN)^{1+\epsilon},$$

$$\exp(-\psi_1(0)) \leq |R_0(\tau_k, \varphi_k)|_p \leq \exp(-\psi_2(0)),$$

where  $\psi_1(0) = c_7 \nu d^k$ ,  $\psi_2(0) = c_8 \nu d^k$  with  $c_7, c_8$  as in Lemma 2. For  $j \geq 1$ 

$$\deg_y R_j = d_{1,j} \leq m \deg_y P d_{1,j-1}, \tag{4}$$

$$\deg_z R_j = d_{2,j} \leq m(\deg_z P d_{1,j-1} + d d_{2,j-1}), \tag{5}$$

$$\log L(R_j) = L_j \leq m L_{j-1} + c_{11} m(d_{1,j-1} + m), \tag{6}$$

$$\exp(-\psi_1(j)) \leq |R_j(\tau_{k-j}, \varphi_{k-j})|_p \leq \exp(-\psi_2(j)),$$

where

$$\psi_1(j) = m\psi_1(j-1) + c_{12}(d^{k-j} d_{1,j-1} + d_{2,j-1}), \tag{7}$$

$$\psi_2(j) = \psi_2(j-1) - c_{13}(d^{k-j} d_{1,j-1} + d_{2,j-1}), \tag{8}$$

$$\nu d^k \geq c_{14} (md)^k N. \tag{9}$$

**Proof** We give the proof by induction on  $j$ . For  $j = 0$ , it is a consequence of Lemmas 1 and 2 with  $R_0 = R$ . Now suppose that the assertion holds for  $j - 1$ ,  $j \in \{1, 2, \dots, k\}$ . Application of Lemmas 4 and 5 with  $R$  replaced by  $R_{j-1}$  yields the existence of  $U_1, \dots, U_{m_{k-(j-1)}} \in \mathbb{O}_K[z_0, y_0]$  with

$$\begin{aligned} \deg_{y_0} U_l &\leq m \deg_y Pd_{1,j-1}, \\ \deg_{z_0} U_l &\leq m(\deg_z Pd_{1,j-1} + dd_{2,j-1}), \\ \log L(U_l) &\leq mL_{j-1} + c_{11}m(d_{1,j-1} + m) \end{aligned}$$

for  $l = 1, 2, \dots, m_{k-(j-1)}$  such that

$$R_{j-1}^{*m_{k-(j-1)}} + U_1 R_{j-1}^{*m_{k-(j-1)}-1} + \dots + U_{m_{k-(j-1)}} = 0$$

for

$$(z_0, y_0, v) = (\tau_{k-j}, \varphi_{k-j}, P_{m_{k-(j-1)}}(\tau_{k-j}, \varphi_{k-j})\varphi_{k-(j-1)}),$$

where

$$\begin{aligned} R_{j-1}^*(\tau_{k-j}, \varphi_{k-j}, P_{m_{k-(j-1)}}(\tau_{k-j}, \varphi_{k-j})\varphi_{k-(j-1)}) \\ = P_{m_{k-(j-1)}}(\tau_{k-j}, \varphi_{k-j})^{d_{1,j-1}} R_{j-1}(\tau_{k-(j-1)}, \varphi_{k-(j-1)}). \end{aligned}$$

So we have

$$|R_{j-1}^*|_p = |P_{m_{k-(j-1)}}|_p^{d_{1,j-1}} |R_{j-1}|_p.$$

Estimating  $P_{m_{k-(j-1)}}(\tau_{k-j}, \varphi_{k-j})$  analogously to  $R(\tau_k, \varphi_k)$  in Lemma 2, we can derive

$$\exp(-\gamma_1 d^{k-j}) \leq |P_{m_{k-(j-1)}}(\tau_{k-j}, \varphi_{k-j})|_p \leq \exp(\gamma_2 d^{k-j}),$$

this together with the induction hypothesis implies

$$\exp(-\psi_1(j-1) - \gamma_1 d^{k-j} d_{1,j-1}) \leq |R_{j-1}^*|_p \leq \exp(-\psi_2(j-1) + \gamma_2 d^{k-j} d_{1,j-1}).$$

A standard estimate for  $U_l(\tau_{k-j}, \varphi_{k-j})$ ,  $l = 1, 2, \dots, m_{k-(j-1)}$  yields

$$\begin{aligned} |U_l(\tau_{k-j}, \varphi_{k-j})|_p &\leq \max\{1, |\tau_{k-j}|_p, |\varphi_{k-j}|_p\}^{\deg_{y_0} U_l + \deg_{z_0} U_l} \\ &\leq \exp(\gamma_3(d_{1,j-1} + d_{2,j-1})). \end{aligned}$$

By Proposition 3, there exists  $U_{l_0}$  such that

$$\begin{aligned} |U_{l_0}(\tau_{k-j}, \varphi_{k-j})|_p &\geq \exp(-m(\psi_1(j-1) + \gamma_1 d^{k-j} d_{1,j-1}) - \gamma_3(d_{1,j-1} + d_{2,j-1})) \\ &\geq \exp(-m\psi_1(j-1) - c_{12}(d^{k-j} d_{1,j-1} + d_{2,j-1})) \\ &= \exp(-\psi_1(j)) \end{aligned}$$

$$|U_{l_0}(\tau_{k-j}, \varphi_{k-j})|_p \leq \exp(-\psi_2(j-1) + \gamma_2 d^{k-j} d_{1,j-1} + \gamma_3(d_{1,j-1} + d_{2,j-1}))$$

$$\begin{aligned} &\leq \exp(-\psi_2(j-1) + c_{13}(d^{k-j}d_{1,j-1} + d_{2,j-1})) \\ &= \exp(-\psi_2(j)). \end{aligned}$$

Put  $R_j = U_{l_0}$  and the proof is complete.

Now we derive upper bounds for  $d_{1,j-1}$ ,  $d_{2,j-1}$ ,  $L_j$  and  $\psi_1(j)$ , and lower bounds for  $\psi_2(j)$ . Obviously (4) implies

$$d_{1,j} \leq (m \deg_y P)^j M,$$

and (5) yields by induction

$$d_{2,j} \leq (md)^j N + m \deg_z P M \sum_{i=0}^{j-1} (m \deg_y P)^i (md)^{j-i-1} \leq c_{15}(md)^j N.$$

From (6) we get

$$\begin{aligned} L_j &\leq c_4 m^j (MN)^{1+\epsilon} + c_{11} \sum_{i=1}^j m^i (d_{1,j-i} + m) \\ &\leq c_{16} (m^j (MN)^{1+\epsilon} + (m \deg_y P)^j M). \end{aligned}$$

We can deduce from (7)

$$\begin{aligned} \psi_1(j) &= m^j \psi_1(0) + c_{12} \sum_{i=0}^{j-1} m^i (d^{k-(j-i)} d_{1,j-i-1} + d_{2,j-i-1}) \\ &\leq c_7 \nu(md)^k + \gamma_0 (md)^k N \leq c_{17} \nu(md)^k. \end{aligned}$$

In the same way we get from (8) and (9)

$$\begin{aligned} \psi_2(j) &= \psi_2(0) - c_{13} \sum_{i=0}^{j-1} (d^{k-(j-i)} d_{1,j-i-1} + d_{2,j-i-1}) \\ &\geq c_8 \nu d^k - \gamma_1 (md)^k N \geq c_{18} \nu d^k. \end{aligned}$$

## 4 Proof of the Theorem

From the preceding section we know that for all  $M, N \in \mathbb{N}$  with  $N \geq M$  and all  $k \in \mathbb{N}$  satisfying

$$d^k \geq c_{10} \nu^{1+\epsilon}, \tag{10}$$

$$\nu d^k \geq c_{14} (md)^k N, \tag{11}$$

where  $c_5 MN \leq \nu \leq c_1 MN$ , there exists a polynomial  $R_k \in \mathbb{O}_K[z, y]$  satisfying

$$\deg_y R_k \leq (m \deg_y P)^k M, \tag{12}$$

$$\deg_z R_k \leq c_{15} (md)^k N, \tag{13}$$

$$\log L(R_k) \leq c_{16} (m^k (MN)^{1+\epsilon} + (m \deg_y P)^k M), \tag{14}$$

$$\exp(-c_{17}\nu(md)^k) \leq |R_k(\alpha, f(\alpha))|_p \leq \exp(-c_{18}\nu d^k). \quad (15)$$

Note that (11) implies  $M \geq \frac{c_{14}}{c_1 m^k}$  since  $c_5 M N \leq \nu \leq c_1 M N$ .

**Lemma 7** Suppose that  $\xi$  is an algebraic number with  $\deg(\xi) \leq D$ ,  $H(\xi) \leq H$ , then

$$\Delta = |R_k(\alpha, f(\alpha)) - R_k(\alpha, \xi)|_p \leq \exp(c_{19}(md)^k N) |f(\alpha) - \xi|_p.$$

**Proof** Application of the mean value theorem yields

$$\Delta \leq \max \{ |\xi^*|_p, 1 \}^{\deg_z R_k + \deg_y R_k} |f(\alpha) - \xi|_p,$$

where  $\xi^*$  is a number between  $\xi$  and  $f(\alpha)$ . Since  $f(z)$  is holomorphic in  $U$ , there exists a constant  $\gamma$  such that  $|\xi^*|_p < \gamma$ . Hence from the above estimates for  $R_k$  we have

$$\Delta \leq \exp(\gamma_1 (m \deg_y P)^k M + c_{15}(md)^k N) |f(\alpha) - \xi|_p \leq \exp(c_{19}(md)^k N) |f(\alpha) - \xi|_p.$$

**Lemma 8** Suppose that  $M, N, k, R_k, \xi$  have the above mentioned properties. If

$$|f(\alpha) - \xi|_p \leq \frac{1}{2} \exp(-c_{17}\nu(md)^k - c_{19}(md)^k N), \quad (16)$$

then

$$|R_k(\alpha, \xi)|_p \geq \exp(-c_{20}(D(m^k(MN)^{1+\varepsilon} + (m \deg_y P)^k M) + D(md)^k N + \log H(m \deg_y P)^k M)).$$

**Proof** By Lemma 7, (15) and (16) we know  $R_k(\alpha, \xi) \neq 0$ . Let  $\tau = [K(\xi) : \mathbb{Q}]$ . We have  $\tau \leq [K : \mathbb{Q}]D$ . By Proposition 4 we have

$$|R_k(\alpha, \xi)|_p \geq L(R_k)^{-\tau} L(\alpha)^{-\frac{\tau \deg_z R_k}{\deg(\alpha)}} L(\xi)^{-\frac{\tau \deg_y R_k}{\deg(\xi)}},$$

this together with (12), (13) and (14) gives the result.

**Lemma 9** Suppose that  $\xi$  is algebraic with  $\deg(\xi) \leq d$ ,  $H(\xi) \leq H$  and  $\zeta \in \mathbb{C}_p$ . If  $|\zeta - \xi|_p > e^{-\phi(d, H)}$ , then for any polynomial  $Q(z) \in \mathbb{Z}[z]$ ,  $\deg Q \leq d$  and  $H(Q) \leq H$ , we have

$$|Q(\zeta)|_p \geq e^{-\phi(d, H) - (d \log H + (\frac{3d}{2} - 1) \log(d+1))}.$$

**Proof** See Lemma 8 in [8].

Now we come to prove the Theorem. Let  $\xi$  be a root of  $Q(x)$ . Then  $\deg(\xi) \leq D$  and  $H(\xi) \leq H$ . Assume (16) holds, and we show that the assumption leads to a contradiction. By Lemmas 8, 7 and then by (15) we get

$$\begin{aligned} & \exp(-c_{20}(D(m^k(MN)^{1+\varepsilon} + (m \deg_y P)^k M) + D(md)^k N + \log H(m \deg_y P)^k M)) \\ & \leq |R_k(\alpha, \xi)|_p \leq \exp\left(-\frac{c_{18}}{2} \nu d^k\right). \end{aligned} \quad (17)$$

$$\frac{2}{(3 - \sigma) \log d} + \varepsilon \geq \frac{2 + 2\bar{\varepsilon}}{(1 + (2 - \sigma)(1 + \bar{\varepsilon})) \log d}$$

and

$$\frac{2}{(3-\sigma)\log d} + \varepsilon \geq \frac{1+2\varepsilon}{(1-\varepsilon+(2-\sigma)\varepsilon)\log d - \log m}.$$

Define

$$M = N = [c_{21}Dm^k] + 1,$$

$$k = \left[ \frac{\log \left( D^{(\sigma \log d - \log(m^2 d \deg_y P))(\frac{2}{(3-\sigma)\log d} + \varepsilon)} + \frac{\log H}{D} \right)}{\sigma \log d - \log(m^2 d \deg_y P)} \right] + c_{22}$$

with  $c_{21}, c_{22}$  sufficiently large. Then  $M = N$  and

$$k \geq \frac{2+2\varepsilon}{(1+(2-\sigma)(1+\varepsilon))\log d} \log D + c_{23},$$

hence

$$d^k \geq c_{24}D^{2(1+\varepsilon)}d^{(\sigma-2)(1+\varepsilon)k} \geq c_{10}\nu^{1+\varepsilon},$$

which implies (10) with  $\varepsilon$  replaced by  $\varepsilon$ , and we may suppose that  $\varepsilon$  is replaced by  $\varepsilon$  in the whole construction of the auxiliary function. Since

$$k \geq \frac{1+2\varepsilon}{(1-\varepsilon+(2-\sigma)\varepsilon)\log d - \log m} \log D + c_{25},$$

we have

$$d^k \geq d^{(1-\varepsilon)k} \geq c_{26}Dm^k(D^2d^{(\sigma-2)k})^{\varepsilon},$$

this in combination with  $c_5MN \leq \nu \leq c_1MN$  yields

$$\nu d^k \geq c_{27}Dm^k(MN)^{1+\varepsilon}.$$

We can choose  $c_{21}, c_{22}$  sufficiently large such that  $c_{27} \geq 2c_{14} + \frac{8c_{20}}{c_{18}}$ , thus

$$\nu d^k \geq \left( 2c_{14} + \frac{8c_{20}}{c_{18}} D \right) m^k (MN)^{1+\varepsilon}. \quad (18)$$

The definition of  $M$  guarantees that  $Md^k \geq c_{28}D(md)^k$ , hence

$$\nu d^k \geq \left( 2c_{14} + \frac{8c_{20}}{c_{18}} D \right) (md)^k N, \quad (19)$$

which implies that (11) is valid. Furthermore, the definition of  $k$  implies that

$$\left( \frac{d^\sigma}{m^2 d \deg_y P} \right)^k \geq c_{29} \frac{\log H}{D}, \text{ i.e., } \left( \frac{(md)^2}{m^2 d \deg_y P} \right)^k \geq c_{29} \frac{\log H}{D},$$

hence  $Dm^k d^k \geq c_{29}(m \deg_y P)^k \log H$ , which yields

$$\nu d^k \geq \frac{8c_{20}}{c_{18}} \log H (m \deg_y P)^k M. \quad (20)$$

$$\nu d^k \geq \frac{8c_{20}}{c_{18}} D(md)^k N \geq \frac{8c_{20}}{c_{18}} D(m \deg_y P)^k M. \quad (21)$$

Taking the logarithm in (17), we get

$$\nu d^k \leq \frac{2c_{20}}{c_{18}} (D(m^k(MN)^{1+\varepsilon} + (m \deg_y P)^k M) + D(md)^k N + \log H(m \deg_y P)^k M). \quad (22)$$

From (18), (19), (20) and (21), we have

$$\begin{aligned} \nu d^k &\geq \frac{c_{14}}{2} (m^k(MN)^{1+\varepsilon} + (md)^k N) + \frac{2c_{20}}{c_{18}} (D(m^k(MN)^{1+\varepsilon} \\ &\quad + (m \deg_y P)^k M) + D(md)^k N + \log H(m \deg_y P)^k M), \end{aligned}$$

a contradiction with (22). Therefore we obtain

$$\begin{aligned} |f(\alpha) - \xi|_p &> \frac{1}{2} \exp(-c_{17}\nu(md)^k - c_{19}(md)^k N) \\ &\geq \exp(-c_{30}\nu(md)^k) \geq \exp(-c_{31}MN(md)^k) \\ &\geq \exp(-c_{32}D^2(md^{\sigma-1})^k) \geq \exp\left(-cD^2\left(D^{\mu_1} + \frac{\log H}{D}\right)^{\mu_2}\right). \end{aligned}$$

Finally, by Lemma 9, we can complete the proof of the Theorem.

## References

- [1] Mahler, K., Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichungen, *Math. Ann.*, 1929, 101: 342-366.
- [2] Mahler, K., Über das Verschwinden von Potenzreihen mehrerer Veränderlichen in speziellen Punktfolgen, *Math. Ann.*, 1930, 103: 573-587.
- [3] Mahler, K., Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, *Math. Z.*, 1930, 32: 545-585.
- [4] Mahler, K., Remarks on a paper by W. Schwarz, *J. Number Theory*, 1969, 1: 512-521.
- [5] Nishioka, K., On a problem of Mahler for transcendency of function values, *J. Austral. Math. Soc. Ser.*, 1982, A33: 386-393.
- [6] Wang Tian-qin,  $p$ -adic transcendence and  $p$ -adic transcendence measures for the values of Mahler type functions, *Acta Math. Sinica (English Series)*, to appear.
- [7] Töpfer, Th., Simultaneous approximation measures for functions satisfying generalized functional equations of Mahler type, *Abh. Math. Sem. Univ. Hamburg*, 1996, 66: 177-201.
- [8] Molchanov, S.M., On the  $p$ -adic measure for the values of functions satisfying some functional equations, *Vestn. Mosk. Univ., Ser. Mat.*, 1983, 38(2): 31-37.

## 满足Mahler型代数函数方程的函数值的 $p$ -adic超越度量

王天芹, 徐广善

(中国科学院数学与系统科学研究院, 北京, 100080)

**摘要:** 这篇文章给出了满足Mahler型代数函数方程的函数值的 $p$ -adic超越度量.

**关键词:**  $p$ -adic超越度量; 代数函数方程; Mahler型函数