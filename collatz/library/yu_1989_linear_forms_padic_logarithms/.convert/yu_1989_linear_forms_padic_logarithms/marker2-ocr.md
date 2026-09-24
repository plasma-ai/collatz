|                                                                                                                  | Pagina  |
|------------------------------------------------------------------------------------------------------------------|---------|
| K. Yu, Linear forms in $p$ -adic logarithms . . . . .                                                            | 107-186 |
| T. N. Shorey, Integers with identical digits . . . . .                                                           | 187-205 |
| G. Harman, Metric Diophantine approximation with two restricted variables IV:<br>Miscellaneous results . . . . . | 207-216 |

La revue est consacrée à la Théorie des Nombres  
The journal publishes papers on the Theory of Numbers  
Die Zeitschrift veröffentlicht Arbeiten aus der Zahlentheorie  
Журнал посвящен теории чисел

| L'adresse de<br>la Rédaction<br>et de l'échange | Address of the<br>Editorial Board<br>and of the exchange | Die Adresse der<br>Schriftleitung und<br>des Austausches | Адрес редакции<br>и книгообмена |
|-------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|---------------------------------|
|-------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|---------------------------------|

**ACTA ARITHMETICA**  
**ul. Śniadeckich 8, 00-950 Warszawa**

Les auteurs sont priés d'envoyer leurs manuscrits en deux exemplaires à l'adresse ci-dessus  
The authors are requested to submit papers in two copies to the above address  
Die Autoren sind gebeten um Zusendung von 2 Exemplaren jeder Arbeit an die obige Adresse  
Рукописи статей редакция просит предлагать в двух экземплярах на вышеуказанный адрес

© Copyright by Państwowe Wydawnictwo Naukowe, Warszawa 1989

ISBN 83-01-09179-7 ISSN 0065-1036

PRINTED IN POLAND

**ACTA ARITHMETICA**  
**LIII (1989)**

**Linear forms in  $p$ -adic logarithms**

by

KUNRUI YU (Beijing, China)

*Dedicated to the Memory of Professor V. G. Sprindžuk*

**Contents**

- Introduction and results
- Chapter 1.  $p$ -Adic analysis
- Chapter 2. Arithmetic tools and estimates
- Chapter 3. A proposition towards the proof of Theorem 1
- Chapter 4. A proposition towards the proof of Theorem 2
- Chapter 5. Completion of the proofs of Theorems 1 and 2
- Appendix. Hermite interpolation
- References

**Introduction and results.** The  $p$ -adic theory of transcendental numbers was initiated by Mahler in the 1930s. Mahler [20], [21] obtained in 1932 and 1935 the  $p$ -adic analogues of both the Hermite-Lindemann and the Gelfond-Schneider theorems; and during the course of the work he founded the  $p$ -adic theory of analytic functions.

In 1939, Gelfond [14] proved a quantitative result on linear forms in two  $p$ -adic logarithms in analogy with his classic work on Hilbert's seventh problem relating to two complex logarithms. In 1967, Schinzel [28] improved Gelfond's result and computed all the constants explicitly.

In the 1960s Baker published his first series of papers [3], [4] on linear forms in  $n \geq 2$  logarithms of algebraic numbers. His method has subsequently been employed to the investigation on linear forms in  $n \geq 2$   $p$ -adic logarithms of algebraic numbers. To begin with, in 1967, Brumer [9] proved that if  $\alpha_1, \dots, \alpha_n$  are multiplicatively independent  $p$ -adic units then any nontrivial linear form in  $p$ -adic logarithms

$$\beta_1 \log \alpha_1 + \dots + \beta_n \log \alpha_n$$

does not vanish. Later, Coates [12] proved a quantitative  $p$ -adic analogue following Baker's result [4]; Sprindžuk [30], [31] proved  $p$ -adic analogues of Baker's results [3], [4]; Kaufman [18] proved a  $p$ -adic analogue of Feldman's

result [13]. Further, in 1975, Baker and Coates [7] established in the case  $n = 2$  a  $p$ -adic analogue of a sharpened inequality of Baker [5]. In 1977, van der Poorten [26] published a paper, containing four theorems on linear forms in  $p$ -adic logarithms, with much more generality than the previous work and essentially with the same degree of precision as Baker's result [6]. In order to state van der Poorten's results, we introduce some notation. Denote by  $\alpha_1, \dots, \alpha_n (n \geq 2)$  non-zero algebraic numbers in an algebraic number field  $K$  of degree  $D$  over  $Q$ , and of heights not exceeding  $A_1, \dots, A_n$  respectively (with  $A_j \geq e^c$ ,  $1 \leq j \leq n$ ). Write

$$\Omega' = \log A_1 \dots \log A_{n-1}, \quad \Omega = \Omega' \log A_n.$$

Denote by  $b_1, \dots, b_n (b_n \neq 0)$  rational integers with absolute values not exceeding  $B$ . Denote by  $\mathfrak{p}$  a prime ideal in the ring of algebraic integers  $O_K$  in  $K$ , lying above the rational prime  $p$ ; write  $e_{\mathfrak{p}}$  for the ramification index of  $\mathfrak{p}$  and  $f_{\mathfrak{p}}$  for its residue class degree, so  $N\mathfrak{p} = N_{K/Q}\mathfrak{p} = p^{f_{\mathfrak{p}}}$ . Let

$$g_{\mathfrak{p}} = [\frac{1}{2} + e_{\mathfrak{p}}/(p-1)], \quad G_{\mathfrak{p}} = N\mathfrak{p}^{g_{\mathfrak{p}}}(N\mathfrak{p}-1).$$

For  $\alpha \in K$ ,  $\alpha \neq 0$  denote by  $\text{ord}_{\mathfrak{p}} \alpha$  the order to which  $\mathfrak{p}$  divides the fractional ideal  $(\alpha)$  and put  $\text{ord}_{\mathfrak{p}} 0 = \infty$ . Then van der Poorten's [26] Theorem 1 (the main theorem) and Theorem 2 are as follows.

**THEOREM 1 VdP. The inequalities**

$$\infty > \text{ord}_{\mathfrak{p}}(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) > (16(n+1)D)^{12(n+1)} G_{\mathfrak{p}} \Omega \log \Omega' \log B$$

have no solutions in rational integers  $b_1, \dots, b_n$ ;  $b_n \neq 0 \pmod{p}$ , with absolute values at most  $B$ .

**THEOREM 2 VdP. The inequalities**

$$\infty > \text{ord}_{\mathfrak{p}}(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) > (16(n+1)D)^{12(n+1)} (G_{\mathfrak{p}}/\log p) \Omega (\log B)^2$$

have no solutions in rational integers  $b_1, \dots, b_n$  with absolute values at most  $B$ .

Unfortunately, the proof in van der Poorten [26] involves several errors and inaccuracies, which we should like to remark upon at the end of § 3.4 and in the Appendix, so that a complete revision is necessary.

In the present paper we prove two theorems, which imply the results we reported on in the Proceedings of the Durham Symposium on Transcendental Number Theory. July 1986. (See Yu [36].) Take now

$$K = Q(\alpha_1, \dots, \alpha_n)$$

and keep the notations  $D, \mathfrak{p}, p, e_{\mathfrak{p}}, f_{\mathfrak{p}}, N\mathfrak{p} = N_{K/Q}\mathfrak{p}$  and  $\text{ord}_{\mathfrak{p}}$  introduced above. Denote by  $K_{\mathfrak{p}}$  the completion of  $K$  with respect to the (additive) valuation  $\text{ord}_{\mathfrak{p}}$ , and the completion of  $\text{ord}_{\mathfrak{p}}$  will be denoted again by  $\text{ord}_{\mathfrak{p}}$ . Now let  $\Sigma$  be an algebraic closure of  $Q_{\mathfrak{p}}$ . Write  $C_{\mathfrak{p}}$  for the completion of  $\Sigma$  with respect to its valuation, which is the unique extension of the valuation  $||_{\mathfrak{p}}$  of  $Q_{\mathfrak{p}}$ . Denote by  $\text{ord}_{\mathfrak{p}}$  the additive form of the valuation of  $C_{\mathfrak{p}}$ . According to Hasse [17], pp.

298–302, we can embed  $K_{\mathfrak{p}}$  into  $C_{\mathfrak{p}}$ ; there exists a  $Q$ -isomorphism  $\sigma$  from  $K$  into  $\Sigma$  such that  $K_{\mathfrak{p}}$  is value-isomorphic to  $Q_{\mathfrak{p}}(\sigma(K))$ , whence we can identify  $K_{\mathfrak{p}}$  with  $Q_{\mathfrak{p}}(\sigma(K))$ . Obviously,

$$\text{ord}_{\mathfrak{p}} \beta = e_{\mathfrak{p}} \text{ord}_{\mathfrak{p}} \beta \quad \text{for all } \beta \in K_{\mathfrak{p}}.$$

Further, for an algebraic number  $\alpha$ , write  $h(\alpha)$  for its logarithmic absolute height (see Chapter 2). Let  $b_1, \dots, b_n$  be rational integers and  $q$  a rational prime such that

$$(0.1) \quad q \nmid p(p^{f_{\mathfrak{p}}} - 1).$$

Let  $V_1, \dots, V_n, V_{n-1}^+, B_0, B_n, B', B, W$  be real numbers satisfying the following conditions

$$(0.2) \quad V_j \geq \max\left(h(\alpha_j), \frac{f_{\mathfrak{p}} \log p}{D}\right) \quad (1 \leq j \leq n),$$

$$V_1 \leq \dots \leq V_{n-1}, \quad V_{n-1}^+ = \max(1, V_{n-1}),$$

$$B_0 \geq \min_{1 \leq j \leq n, b_j \neq 0} |b_j|, \quad B_n \geq |b_n|,$$

$$(0.3) \quad B' \geq \max_{1 \leq j < n} |b_j|, \quad B \geq \max\{|b_1|, \dots, |b_n|, 2\},$$

$$(0.4) \quad W \geq \begin{cases} \max\left\{\log\left(1 + \frac{3}{8n} \frac{f_{\mathfrak{p}} \log p}{D} \left(\frac{B_n}{V_1} + \frac{B'}{V_n}\right)\right), \log B_0, \frac{f_{\mathfrak{p}} \log p}{D}\right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_{\mathfrak{p}} b_j > 0, \\ \max\left\{\log\left(1 + \frac{3}{8n} \frac{f_{\mathfrak{p}} \log p}{D} \left(\frac{B_n}{V_1} + \frac{B'}{V_n}\right)\right), \frac{f_{\mathfrak{p}} \log p}{D}\right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_{\mathfrak{p}} b_j = 0. \end{cases}$$

(It is easy to see, by (0.2), that (0.4) is implied by

$$W \geq \begin{cases} \max\left\{\log\left(1 + \frac{3}{4n} B\right), \log B_0, \frac{f_{\mathfrak{p}} \log p}{D}\right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_{\mathfrak{p}} b_j > 0, \\ \max\left\{\log\left(1 + \frac{3}{4n} B\right), \frac{f_{\mathfrak{p}} \log p}{D}\right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_{\mathfrak{p}} b_j = 0.) \end{cases}$$

Then we have

**THEOREM 1. Suppose that**

$$(0.5) \quad \text{ord}_{\mathfrak{p}} \alpha_j = 0 \quad (1 \leq j \leq n),$$

$$(0.6) \quad [K(\alpha_1^{1/q}, \dots, \alpha_n^{1/q}) : K] = q^n,$$

$$(0.7) \quad \text{ord}_{\mathfrak{p}} b_n \leq \text{ord}_{\mathfrak{p}} b_j \quad (1 \leq j \leq n-1)$$

and

$$(0.8) \quad \alpha_1^{b_1} \dots \alpha_n^{b_n} \neq 1.$$

Then

$$\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1)$$

$$\begin{aligned} &< C_1(p, n) a_1^n n^{n+5/2} q^{2n} (q-1) \log^2(nq) (p^{f_p} - 1) \frac{(2+1/(p-1))^n}{(f_p \log p)^{n+2}} \\ &\quad \times D^{n+2} V_1 \dots V_n \left( \frac{W}{6n} + \log(4D) \right) \left( \log(4DV_{n-1}^+) + \frac{f_p \log p}{8n} \right), \end{aligned}$$

where

$$a_1 = \begin{cases} \frac{56}{15}e, & 2 \leq n \leq 7, \\ \frac{8}{3}e, & n \geq 8 \end{cases}$$

and  $C_1(p, n)$  is given by the following table with

$$C_1(p, n) = C_1'(p, n) \left( 2 + \frac{1}{p-1} \right)^2 \quad \text{for } p \geq 5.$$

| $n$          | 2      | 3      | 4      | 5      | 6      | 7      | $n \geq 8$ |
|--------------|--------|--------|--------|--------|--------|--------|------------|
| $C_1(2, n)$  | 768523 | 476217 | 373024 | 318871 | 284931 | 261379 | 2770008    |
| $C_1(3, n)$  | 167881 | 104028 | 81486  | 69657  | 62243  | 57098  | 116055     |
| $C_1'(p, n)$ | 87055  | 53944  | 42255  | 36121  | 32276  | 24584  | 311077     |

Remark. By a little computation it is easy to verify that

$$C_1(2, n) a_1^n \leq 2770008 (\frac{8}{3}e)^n \quad \text{for all } n \geq 2$$

and

$$\begin{aligned} C_1(p, n) a_1^n &\leq 311077 \left( 2 + \frac{1}{p-1} \right)^2 (\frac{8}{3}e)^n \leq 2770008 (\frac{8}{3}e)^n \\ &\quad \text{for all } p \geq 3, n \geq 2. \end{aligned}$$

Thus

$$C_1(p, n) a_1^n \leq 2770008 (\frac{8}{3}e)^n \quad \text{for all } p \text{ and } n \geq 2.$$

Therefore Theorem 1 implies Theorem 1 in Yu [36].

$$(0.9) \quad W \geq \begin{cases} \max \left\{ \log \left( 1 + \frac{2 f_p \log p}{5n} \left( \frac{B_n}{V_1} + \frac{B'}{V_n} \right) \right), \log B_0, \frac{f_p \log p}{D} \right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_p b_j > 0, \\ \max \left\{ \log \left( 1 + \frac{2 f_p \log p}{5n} \left( \frac{B_n}{V_1} + \frac{B'}{V_n} \right) \right), \frac{f_p \log p}{D} \right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_p b_j = 0. \end{cases}$$

THEOREM 2. Suppose that (0.5)–(0.8) hold. Then

$$\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1)$$

$$\begin{aligned} &< C_2(p, n) a_2^n n^{n+7/2} q^{2n} (q-1) \log^2(nq) e_p(p^{f_p} - 1) \frac{(2+1/(p-1))^n}{(f_p \log p)^{n+2}} \\ &\quad \times D^{n+2} V_1 \dots V_n \left( \frac{W}{6n} + \log(4D) \right)^2, \end{aligned}$$

where  $a_2 = a_2(p, n)$  and  $C_2(p, n)$  are given as follows:

$$a_2(2, n) = \begin{cases} \frac{8}{3}e, & 2 \leq n \leq 17, \\ \frac{5}{2}e, & n \geq 18, \end{cases} \quad a_2(3, n) = \begin{cases} \frac{8}{3}e, & 2 \leq n \leq 7, \\ \frac{5}{2}e, & n \geq 8, \end{cases}$$

$$a_2(p, n) = \begin{cases} \frac{8}{3}e, & 2 \leq n \leq 16, \\ \frac{5}{2}e, & n \geq 17, \end{cases} \quad (p \geq 5);$$

| $n$         | 2      | 3      | 4      | 5      | 6      | 7      | $8 \leq n \leq 17$ | $n \geq 18$ |
|-------------|--------|--------|--------|--------|--------|--------|--------------------|-------------|
| $C_2(2, n)$ | 338071 | 244589 | 202601 | 178202 | 161998 | 150321 | 141430             | 441432      |

| $n$         | 2     | 3     | 4     | 5     | 6     | 7     | $n \geq 8$ |
|-------------|-------|-------|-------|-------|-------|-------|------------|
| $C_2(3, n)$ | 61716 | 44650 | 36985 | 32531 | 29573 | 27442 | 24871      |

$$C_2(p, n) = C_2'(p, n) \left( 2 + \frac{1}{p-1} \right)^3, \quad p \geq 5$$

| $n$          | 2     | 3     | 4    | 5    | 6    | 7    | $8 \leq n \leq 16$ | $n \geq 17$ |
|--------------|-------|-------|------|------|------|------|--------------------|-------------|
| $C_2'(p, n)$ | 14491 | 10484 | 8685 | 7639 | 6944 | 6444 | 6063               | 17401       |

Remark. It is easy to verify, by a little computation, that Theorem 2 implies Theorem 2 in Yu [36].

COROLLARY OF THEOREM 2. One may remove in Theorem 2 the hypothesis (0.7), provided (0.9) is replaced by

$$(0.10) \quad W \geq \begin{cases} \max \left\{ \log \left( 1 + \frac{4B}{5n} \right), \log B_0, \frac{f_p \log p}{D} \right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_p b_j > 0, \\ \max \left\{ \log \left( 1 + \frac{4B}{5n} \right), \frac{f_p \log p}{D} \right\}, & \text{if } \min_{1 \leq j \leq n} \text{ord}_p b_j = 0. \end{cases}$$

To check this it is sufficient to reorder  $\alpha_1, \dots, \alpha_n; b_1, \dots, b_n$  as  $\alpha_{i_1}, \dots, \alpha_{i_n}; b_{i_1}, \dots, b_{i_n}$  so that  $\text{ord}_p b_{i_n} = \min_{1 \leq j \leq n} \text{ord}_p b_j$  and  $V_{i_1} \leq \dots \leq V_{i_{n-1}}$  and then to apply Theorem 2.

Studies with G. Wüstholz are in progress so as to remove the Kummer condition (0.6) and the appearance of  $V_{n-1}^+$  in the bounds of Theorem 1. This can now be achieved by the recent work of Wüstholz concerning multiplicity estimates in connexion with Baker's theory of linear forms in logarithms of algebraic numbers. (See Wüstholz [35].) Furthermore it seems certain that a combination of Kummer theory with multiplicity estimates will yield very sharp effective bounds.

The research of this paper was done when I was enjoying the hospitality of the Max-Planck-Institut für Mathematik, Bonn, with the support of an Alexander von Humboldt-Fellowship. I am very grateful to Professor F. Hirzebruch, the director of the MPI, for his constant care and encouragement. I wish to thank Professor G. Wüstholz for suggesting the topic of the title and for helpful advice and also to thank Professors A. Baker, D. W. Masser, R. Tijdeman and M. Waldschmidt for their encouragement.

I am greatly indebted to the referee of this paper for helpful proposals to improve the exposition and to shorten some proofs.

### Chapter 1. $p$ -Adic analysis

In this chapter we work in  $C_p$  introduced in the Introduction. Thus  $C_p$  is a complete non-archimedean valued field of characteristic zero with residue class field of characteristic  $p$ , and  $\text{ord}_p z$  ( $z \in C_p$ ) is the additive valuation of  $C_p$  such that

$$\text{ord}_p p = 1.$$

Throughout this chapter, the variable  $z$  takes values from  $C_p$ . If  $\text{ord}_p z \geq 0$ , we say that  $z$  is integral.

**1.1.  $p$ -Adic exponential and logarithmic functions in  $C_p$ .** We record the following facts, which can be found in Hasse [17], pp. 262–274.

$$\exp(z) = \sum_{n=0}^{\infty} \frac{z^n}{n!}$$

has the region of convergence  $\text{ord}_p z > 1/(p-1)$ , where

$$\exp(z_1 + z_2) = \exp(z_1) \exp(z_2) \quad \text{and} \quad \text{ord}_p(\exp(z) - 1) = \text{ord}_p z.$$

(b) The logarithmic series

$$\log(1+z) = \sum_{n=1}^{\infty} \frac{(-1)^{n-1} z^n}{n}$$

has the region of convergence  $\text{ord}_p z > 0$ , where

$$\log((1+z_1)(1+z_2)) = \log(1+z_1) + \log(1+z_2).$$

In the subregion  $\text{ord}_p z > 1/(p-1)$ ,

$$\text{ord}_p \log(1+z) = \text{ord}_p z.$$

(c) For  $\text{ord}_p z > 1/(p-1)$ , we have

$$\log \exp(z) = z \quad \text{and} \quad \exp(\log(1+z)) = 1+z.$$

(d) For  $\text{ord}_p x > 1/(p-1)$  and integral  $z$ , we define

$$(1+x)^z = \exp(z \log(1+x)).$$

(Note that, for  $z \in \mathbb{Z}$ , this definition coincides with the usual powers.) Thus, by (c), we have

$$\log(1+x)^z = z \log(1+x).$$

Furthermore for integral  $z, z'$  and  $x, x'$  with  $\text{ord}_p x > 1/(p-1)$ ,  $\text{ord}_p x' > 1/(p-1)$ , we have

$$\begin{aligned} (1+x)^{z+z'} &= (1+x)^z (1+x')^{z'}, & (1+x)^{zz'} &= ((1+x)^z)^{z'}, \\ (1+x)^z (1+x')^{z'} &= ((1+x)(1+x'))^{z'}. \end{aligned}$$

Note that for  $\beta_1, \dots, \beta_m \in C_p$  with

$$(1.1) \quad \text{ord}_p(\beta_j - 1) > 1/(p-1) \quad (1 \leq j \leq m)$$

and integral  $z_1, \dots, z_m \in C_p$ , we have

$$\text{ord}_p(\log \beta_j) = \text{ord}_p(\beta_j - 1) > 1/(p-1) \quad (1 \leq j \leq m),$$

hence

$$\text{ord}_p(z_1 \log \beta_1 + \dots + z_m \log \beta_m) > 1/(p-1).$$

Thus, by (d) and (a),

$$\begin{aligned} (1.2) \quad \text{ord}_p(\beta_1^{z_1} \dots \beta_m^{z_m} - 1) &= \text{ord}_p(\exp(z_1 \log \beta_1 + \dots + z_m \log \beta_m) - 1) \\ &= \text{ord}_p(z_1 \log \beta_1 + \dots + z_m \log \beta_m). \end{aligned}$$

**1.2. Normal series and functions.** For the  $p$ -adic analytic parts of the proofs of our theorems, instead of using Schnirelman integral [29] (see also Adams [1]), which yields a  $p$ -adic analogue of the Cauchy integral formula, we

introduce a kind of Hermite interpolation formula (see the Appendix, Theorem A); then we give, based on Mahler's [21] concept on normal functions, and similarly to the work of Schinzel [28] and van der Poorten [26], a lemma for the extrapolation procedure (see Section 4 of this chapter).

The following concepts of normal series and functions are due to Mahler [21]. A  $p$ -adic power series

$$f(z) = \sum_{h=0}^{\infty} f_h(z-z_0)^h, \quad f_h \in C_p \quad (h = 0, 1, \dots),$$

where  $z_0$  is an integral element of  $C_p$ , is called a *normal series*, if

$$\text{ord}_p f_h \geq 0 \quad (h = 0, 1, \dots)$$

and

$$\text{ord}_p f_h \rightarrow \infty \quad (h \rightarrow \infty).$$

Clearly  $f(z)$  converges for every integral  $z$ .

Let  $z_1$  be an arbitrary integral element in  $C_p$ . By the  $p$ -adic analogue of Taylor's theorem, we have

$$f(z) = \sum_{k=0}^{\infty} \frac{f^{(k)}(z_1)}{k!} (z-z_1)^k$$

where

$$f^{(k)}(z_1) = k! \sum_{h=k}^{\infty} \binom{h}{k} f_h(z_1-z_0)^{h-k} \quad (k = 0, 1, \dots)$$

denotes the derivative at  $z_1$  of order  $k$ . Obviously

$$\text{ord}_p \frac{f^{(k)}(z_1)}{k!} \geq 0 \quad (k = 0, 1, \dots)$$

and

$$\text{ord}_p \frac{f^{(k)}(z_1)}{k!} \rightarrow \infty \quad (k \rightarrow \infty).$$

Thus, if a  $p$ -adic function is representable by a normal series in a neighborhood of an integral point in  $C_p$ , then so is it in a neighborhood of every integral point in  $C_p$ . Therefore we may call a  $p$ -adic function, which is definable by a normal series in a neighborhood of an integral point in  $C_p$ , a *normal function*.

The following lemma is fundamental.

LEMMA 1.1 (Mahler [21]). *If a normal function  $f(z)$  has zeros at the distinct integral points  $\beta_1, \dots, \beta_h$  in  $C_p$  of multiplicities at least  $m_1, \dots, m_h$ , respectively, then*

$$f(z) = g(z) \prod_{j=1}^h (z-\beta_j)^{m_j},$$

Remark. If  $\delta \in C_p$  satisfies  $\text{ord}_p \delta > 1/(p-1)$ , then the  $p$ -adic series

$$\exp(\delta z) = \sum_{k=0}^{\infty} \frac{\delta^k}{k!} z^k$$

is a normal series, because of the well-known fact that  $\text{ord}_p k! \leq k/(p-1)$ .

**1.3. Supernormality.** For  $\theta = c/d$ , where  $c, d$  are positive rational integers with  $(c, d) = 1$ , we define

$$p^\theta = q^c,$$

where  $q$  is a fixed root of  $x^d - p = 0$  in  $C_p$ . Thus

$$\text{ord}_p p^\theta = \theta.$$

If  $\delta \in C_p$  satisfies

$$\text{ord}_p \delta > 0 + \frac{1}{p-1},$$

then  $\exp(\delta z)$  has supernormality in the sense that

$$\exp(\delta p^{-\theta} z) = \sum_{k=0}^{\infty} \frac{(\delta p^{-\theta})^k}{k!} z^k$$

is a normal function.

The following lemma shows that there exists a nonnegative integer  $\kappa$  bounded in terms of  $p$  and  $e_p$  such that for every  $\beta \in C_p$  satisfying  $\text{ord}_p(\beta-1) \geq 1/e_p$  the  $p$ -adic function

$$(\beta^{p^\kappa})^z = \exp(z \log \beta^{p^\kappa})$$

has supernormality required for our  $p$ -adic analytic part of the proofs of our theorems.

LEMMA 1.2. *Let  $\kappa$  be the rational integer satisfying*

$$(1.3) \quad p^{\kappa-1}(p-1) \leq \left(1 + \frac{p-1}{p}\right) e_p < p^\kappa(p-1)$$

and put

$$(1.4) \quad \theta = \begin{cases} 1, & \text{if } \kappa \geq 1 \text{ and } p^{\kappa-1}(p-1) > e_p; \\ \frac{p^\kappa}{(2+1/(p-1))e_p}, & \text{otherwise.} \end{cases}$$

If  $\beta \in C_p$  satisfies

$$\text{ord}_p(\beta-1) \geq 1/e_p,$$

$$\text{ord}_p(\beta^{p^\kappa}-1) > 0 + \frac{1}{p-1}.$$

Remark. By the remark at the end of the last section,  $(\beta^{p^*})^{p^{-\theta}z} = \exp(p^{-\theta}z \log \beta^{p^*})$  is a normal function.

Proof. (For details see Lemma 2 in Yu [36].) By considering  $(\gamma-1)^p$  it is easy to verify that for integral  $\gamma \in C_p$  we have

$$(1.5) \quad \text{ord}_p(\gamma^p - 1) \geq \min(p \text{ord}_p(\gamma-1), 1 + \text{ord}_p(\gamma-1)).$$

The lemma is evidently true if  $\kappa = 0$ . If  $\kappa \geq 1$ , then we obtain by inductive use of (1.5) that

$$(1.6) \quad \text{ord}_p(\beta^{p^j} - 1) \geq p^j / e_p \quad \text{for } j = 0, 1, \dots, \kappa-1.$$

On combining (1.6) for  $j = \kappa-1$  with (1.5) we obtain the required conclusion

$$\text{ord}_p(\beta^{p^*} - 1) \geq \min\left(\frac{p^*}{e_p}, \frac{p^{\kappa-1}}{e_p} + 1\right) > \theta + \frac{1}{p-1}.$$

For later references, note that by (1.3) and (1.4) we have

$$(1.7) \quad \theta \leq 1 \quad \text{and} \quad \frac{p^*}{e_p} \leq \frac{p^*}{e_p \theta} \leq 2 + \frac{1}{p-1}.$$

Let

$$G = N_{K/Q} \mathfrak{p} - 1 = p^{f_p} - 1.$$

It is well known (see Hasse [17], p. 220) that if  $m$  is a positive rational integer with  $(p, m) = 1$ , then  $K_p$  contains the  $m$ th roots of unity if and only if  $m|G$ . In particular,  $K_p$  contains the  $G$ th roots of unity. In the remaining part of this paper, let  $\zeta$  be a fixed  $G$ th primitive root of unity in  $K_p$ .

For any integral elements  $\alpha, \beta$  in  $K_p$  we write

$$\alpha \equiv \beta \pmod{p},$$

if  $\text{ord}_p(\alpha - \beta) \geq 1$ . Obviously, this defines an equivalence relation on

$$O_p = \{\alpha \in K_p \mid \text{ord}_p \alpha \geq 0\}.$$

LEMMA 1.3. For any  $\alpha \in K_p$  with  $\text{ord}_p \alpha = 0$ , there exists  $r \in \mathbb{Z}$  with  $0 \leq r < G$  such that

$$e_p \text{ord}_p(\alpha \zeta^r - 1) = \text{ord}_p(\alpha \zeta^r - 1) \geq 1.$$

Proof. By Hasse [17], p. 153, 155, 220, we see that the set

$$\{0, 1, \zeta, \zeta^2, \dots, \zeta^{G-1}\}$$

is a complete residue system of  $O_p \pmod{p}$ . Since  $\text{ord}_p \alpha = 0$ , there exists  $r' \in \mathbb{Z}$  with  $0 \leq r' < G$  such that

$$\alpha \equiv \zeta^{r'} \pmod{p}.$$

Let  $r \in \mathbb{Z}$  satisfy  $r \equiv -r' \pmod{G}$  and  $0 \leq r < G$ . We get then

$$\alpha \zeta^r \equiv 1 \pmod{p},$$

and the lemma follows at once.

#### 1.4. A lemma for extrapolation.

LEMMA 1.4. Suppose that  $\theta > 0$  is a rational number,  $q > 0$  is a rational prime with  $q \neq p$ , and  $M > 0$ ,  $R > 0$  are rational integers with  $q|R$ . Suppose further that  $F(z)$  is a  $p$ -adic normal function and

$$(1.8) \quad \min_{\substack{1 \leq s \leq R, (s,q)=1 \\ t=0, \dots, M-1}} \left( \text{ord}_p \frac{F^{(t)}(sp^\theta)}{t!} + t\theta \right) \geq \left( 1 - \frac{1}{q} \right) RM\theta + M \text{ord}_p R! + (M-1) \frac{\log R}{\log p}.$$

Then for all  $l \in \mathbb{Z}$ , we have

$$\text{ord}_p F\left(\frac{l}{q} p^\theta\right) \geq \left(1 - \frac{1}{q}\right) RM\theta.$$

Remark. Here  $\log R$  and  $\log p$  denote the usual logarithms for positive real numbers.

Proof. By Theorem A of the Appendix, the unique polynomial  $Q(z)$  of degree at most  $\left(1 - \frac{1}{q}\right) RM - 1$  satisfying

$$Q^{(t-1)}(sp^\theta) = F^{(t-1)}(sp^\theta), \quad 1 \leq s \leq R, (s, q) = 1, \quad 1 \leq t \leq M$$

is given by the formula

$$(1.9) \quad Q(z) = \sum_{s=1}^R \sum_{t=1}^M \frac{F^{(t-1)}(sp^\theta)}{(t-1)!} (-1)^{M-t} (z - sp^\theta)^{t-1} \left\{ \prod_{\substack{j=1 \\ j \neq s}}^R \left( \frac{z - jp^\theta}{(s-j)p^\theta} \right)^M \right\} \\ \times \sum_{h=1}^{M-t} (-1)^{h-1} \sum_{\substack{\lambda_1 + \dots + \lambda_M - t = M-t \\ \lambda_i = 0 \ (i < h) \\ \lambda_i \geq 1 \ (i \geq h)}} \prod_{i=1}^{M-t} \frac{1}{\lambda_i!} \left( \frac{\partial}{\partial \eta} \right)^{\lambda_i} \left\{ (z - \eta) \prod_{\substack{k=1 \\ k \neq s}}^R \left( \frac{\eta - kp^\theta}{(s-k)p^\theta} \right)^M \right\}_{\eta=sp^\theta}$$

where the second line of (1.9) reads as 1 when  $t = M$ . Let

$$E_s(z) = \prod_{\substack{k=1 \\ (k,q)=1, k \neq s}}^R \frac{z - kp^\theta}{(s-k)p^\theta},$$

$$A_{s,t}(z) = (z - sp^\theta)^{t-1} (E_s(z))^M,$$

$$B_{s,\lambda}(z) = \frac{1}{\lambda!} \left( \frac{\partial}{\partial \eta} \right)^\lambda \{ (z - \eta) (E_s(\eta))^M \}_{\eta=sp^\theta}.$$

Then (1.9) can be written as

$$(1.10) \quad Q(z) = \sum_{s=1}^R \sum_{t=1}^M (-1)^{M-t} \frac{F^{(t-1)}(sp^\theta)}{(t-1)!} A_{s,t}(z) \\ \times \sum_{h=1}^{M-t} (-1)^{h-1} \sum_{\substack{\lambda_1 + \dots + \lambda_{M-t} = M-t \\ \lambda_t = 0(t < h) \\ \lambda_t \geq 1(t \geq h)}} \prod_{i=1}^{M-t} B_{s,\lambda_i}(z).$$

We first show that for every  $l \in \mathbf{Z}$ ,

$$(1.11) \quad \text{ord}_p Q\left(\frac{l}{q} p^\theta\right) \\ \geq \min_{\substack{1 \leq s \leq R, (s,q)=1 \\ t=0, \dots, M-1}} \left( \text{ord}_p \frac{F^{(t)}(sp^\theta)}{t!} + t\theta \right) - M \text{ord}_p R! - (M-1) \frac{\log R}{\log p}.$$

Note that for every  $s$  with  $1 \leq s \leq R$ ,  $(s, q) = 1$ , we have, by  $(q, p) = 1$ ,

$$\text{ord}_p E_s\left(\frac{l}{q} p^\theta\right) = \text{ord}_p \prod_{\substack{k=1 \\ (k,q)=1, k \neq s}}^R \frac{l/q-k}{s-k} \geq -\text{ord}_p \prod_{\substack{k=1 \\ k \neq s}}^R (s-k) \\ \geq -\text{ord}_p (R-1)! \geq -\text{ord}_p R!.$$

Thus we get, by  $(q, p) = 1$ ,

$$(1.12) \quad \text{ord}_p A_{s,t}\left(\frac{l}{q} p^\theta\right) \geq (t-1)\theta - M \text{ord}_p R! \\ \text{for } l \in \mathbf{Z}, 1 \leq s \leq R, (s, q) = 1, 1 \leq t \leq M.$$

On noting that

$$(1.13) \quad E_s(sp^\theta) = 1$$

and for every  $\mu \in \mathbf{Z}$  with  $1 \leq \mu \leq \left(1 - \frac{1}{q}\right)R - 1$ 

$$(1.14) \quad \frac{1}{\mu!} \left(\frac{d}{d\eta}\right)^\mu E_s(\eta) = E_s(\eta) \sum_{\substack{1 \leq k_1 < \dots < k_\mu \leq R \\ (k_j,q)=1, k_j \neq s \\ (1 \leq j \leq \mu)}} \frac{1}{(\eta - k_1 p^\theta) \dots (\eta - k_\mu p^\theta)},$$

we obtain

$$\frac{1}{\mu!} \left\{ \left(\frac{d}{d\eta}\right)^\mu E_s(\eta) \right\}_{\eta=sp^\theta} = \sum_{\substack{1 \leq k_1 < \dots < k_\mu \leq R \\ (k_j,q)=1, k_j \neq s \\ (1 \leq j \leq \mu)}} \frac{1}{(s-k_1) \dots (s-k_\mu) p^{\mu\theta}}.$$

Observing that

$$\text{ord}_p(s-k_j) \leq \left[ \frac{\log(R-1)}{\log p} \right] < \frac{\log R}{\log p},$$

we get

$$(1.15) \quad \text{ord}_p \frac{1}{\mu!} \left\{ \left(\frac{d}{d\eta}\right)^\mu E_s(\eta) \right\}_{\eta=sp^\theta} \geq -\mu \left( \theta + \frac{\log R}{\log p} \right) \\ \text{for } 1 \leq \mu \leq \left(1 - \frac{1}{q}\right)R - 1, 1 \leq s \leq R, (s, q) = 1.$$

Note that (1.15) is also true for  $\mu = 0$  and  $\mu > \left(1 - \frac{1}{q}\right)R - 1$ , because of (1.13) and the fact that  $E_s(z)$  is a polynomial in  $z$  of degree  $\left(1 - \frac{1}{q}\right)R - 1$ . Now for positive  $\lambda \in \mathbf{Z}$ 

$$(1.16) \quad \frac{1}{\lambda!} \left(\frac{d}{d\eta}\right)^\lambda (E_s(\eta))^M = \sum_{\substack{\mu_1 + \dots + \mu_M = \lambda \\ \mu_j \geq 0 (1 \leq j \leq M)}} \prod_{j=1}^M \frac{1}{\mu_j!} \left(\frac{d}{d\eta}\right)^{\mu_j} E_s(\eta).$$

On combining (1.15) and (1.16), we get

$$(1.17) \quad \text{ord}_p \frac{1}{\lambda!} \left\{ \left(\frac{d}{d\eta}\right)^\lambda (E_s(\eta))^M \right\}_{\eta=sp^\theta} \geq -\lambda \left( \theta + \frac{\log R}{\log p} \right) \\ \text{for } \lambda \geq 1, 1 \leq s \leq R, (s, q) = 1.$$

Note that (1.17) is also true for  $\lambda = 0$ , by (1.13). Now we estimate  $\text{ord}_p B_{s,\lambda_t}\left(\frac{l}{q} p^\theta\right)$ . By the definition of  $B_{s,\lambda_t}(z)$  we obtain for  $\lambda \geq 1$ 

$$(1.18) \quad B_{s,\lambda}(z) \\ = (z-sp^\theta) \frac{1}{\lambda!} \left\{ \left(\frac{d}{d\eta}\right)^\lambda (E_s(\eta))^M \right\}_{\eta=sp^\theta} - \frac{1}{(\lambda-1)!} \left\{ \left(\frac{d}{d\eta}\right)^{\lambda-1} (E_s(\eta))^M \right\}_{\eta=sp^\theta}.$$

So by (1.18) and (1.17) we get

$$(1.19) \quad \text{ord}_p B_{s,\lambda}\left(\frac{l}{q} p^\theta\right) \geq \min \left\{ \theta - \lambda \left( \theta + \frac{\log R}{\log p} \right), -(\lambda-1) \left( \theta + \frac{\log R}{\log p} \right) \right\} \\ = -(\lambda-1)\theta - \lambda \frac{\log R}{\log p} \\ \text{for } \lambda \geq 1, 1 \leq s \leq R, (s, q) = 1.$$

Note that (1.19) is also true for  $\lambda = 0$ . By (1.19) we see that

$$(1.20) \quad \text{ord}_p \sum_{h=1}^{M-t} (-1)^{h-1} \sum_{\substack{\lambda_1 + \dots + \lambda_{M-t} = M-t \\ \lambda_i = 0 \text{ (} i < h \\ \lambda_i \geq 1 \text{ (} i \geq h \text{)}}} \prod_{i=1}^{M-t} B_{s,\lambda_i} \left( \frac{l}{q} p^\theta \right) \geq -(M-t) \frac{\log R}{\log p}$$
for  $l \in \mathbb{Z}$ ,  $1 \leq s \leq R$ ,  $(s, q) = 1$ ,  $1 \leq t \leq M-1$ .

Note that (1.20) is also valid for  $t = M$ . On combining (1.10), (1.12) and (1.20), we conclude

$$\begin{aligned} & \text{ord}_p Q \left( \frac{l}{q} p^\theta \right) \\ & \geq \min_{\substack{1 \leq s \leq R, (s,q)=1 \\ t=1, \dots, M}} \left\{ \text{ord}_p \frac{F^{(t-1)}(sp^\theta)}{(t-1)!} + (t-1)\theta - M \text{ord}_p R! - (M-t) \frac{\log R}{\log p} \right\}, \end{aligned}$$

which implies (1.11).

Now we proceed to prove that  $Q(z)$  is a  $p$ -adic normal function, that is, to show that

$$(1.21) \quad \text{ord}_p \frac{Q^{(m)}(0)}{m!} \geq 0 \quad \text{for} \quad 0 \leq m \leq \left(1 - \frac{1}{q}\right) RM - 1.$$

By (1.11) with  $l = 0$  and (1.8), we see that (1.21) is true for  $m = 0$ . So we may assume  $m \geq 1$  in the sequel. We assert that

$$(1.22) \quad \text{ord}_p \frac{E_s^{(\mu)}(0)}{\mu!} \geq -\mu\theta - \text{ord}_p R!$$
for  $\mu \geq 0$  and  $1 \leq s \leq R$ ,  $(s, q) = 1$ ,

for by the definition of  $E_s(z)$ , (1.22) is true for  $\mu = 0$ ; it is obvious for  $\mu > \left(1 - \frac{1}{q}\right) R - 1$ ; and for  $1 \leq \mu \leq \left(1 - \frac{1}{q}\right) R - 1$ , it follows from (1.14) at once.

Further (1.22) and (1.16) imply that

$$(1.23) \quad \text{ord}_p \frac{1}{\lambda!} \left\{ \left( \frac{d}{dz} \right)^\lambda (E_s(z))^M \right\}_{z=0} \geq -\lambda\theta - M \text{ord}_p R!$$
for  $\lambda \geq 0$ ,  $1 \leq s \leq R$ ,  $(s, q) = 1$ .

Now we show that

$$(1.24) \quad \text{ord}_p \frac{1}{\mu!} \left\{ \left( \frac{d}{dz} \right)^\mu A_{s,t}(z) \right\}_{z=0} \geq (t-1-\mu)\theta - M \text{ord}_p R!$$
for  $\mu \geq 0$ ,  $1 \leq s \leq R$ ,  $(s, q) = 1$ ,  $1 \leq t \leq M$ .

By the definition of  $A_{s,t}(z)$  and (1.23) with  $\lambda = 0$ , we see that (1.24) is true for  $\mu = 0$ . Assume  $\mu \geq 1$ . Then

$$\frac{1}{\mu!} \left( \frac{d}{dz} \right)^\mu A_{s,t}(z) = \sum_{\lambda=0}^\mu \left\{ \frac{1}{\lambda!} \left( \frac{d}{dz} \right)^\lambda (E_s(z))^M \right\}_{\substack{\lambda=0 \\ \lambda \geq \mu-t+1}} \binom{t-1}{\mu-\lambda} (z-sp^\theta)^{t-1-(\mu-\lambda)}.$$

This and (1.23) imply (1.24) at once. Now we prove that if  $1 \leq t \leq M-1$  and  $\lambda_1, \dots, \lambda_{M-t}$  are non-negative integers satisfying  $\lambda_1 + \dots + \lambda_{M-t} = M-t$ , then

$$(1.25) \quad \text{ord}_p \frac{1}{(m-\mu)!} \left\{ \left( \frac{d}{dz} \right)^{m-\mu} \left( \prod_{i=1}^{M-t} B_{s,\lambda_i}(z) \right) \right\}_{z=0} \geq -(m-\mu)\theta - (M-t) \frac{\log R}{\log p}$$
for  $1 \leq s \leq R$ ,  $(s, q) = 1$ ,  $0 \leq \mu \leq m$ .

By (1.17) and (1.18), we have

$$(1.26) \quad B_{s,\lambda}(z) = a_{s,\lambda}(z-sp^\theta) + b_{s,\lambda} \quad \text{for } \lambda \geq 0, 1 \leq s \leq R, (s, q) = 1,$$

where  $a_{s,\lambda}, b_{s,\lambda} \in C_p$  ( $b_{s,0} = 0$ ) satisfy

$$(1.27) \quad \begin{aligned} \text{ord}_p a_{s,\lambda} & \geq -\lambda \left( \theta + \frac{\log R}{\log p} \right), \\ \text{ord}_p b_{s,\lambda} & \geq -(\lambda-1) \left( \theta + \frac{\log R}{\log p} \right). \end{aligned}$$

(1.25) is obvious for  $\mu$  with  $m-\mu > M-t$ , by (1.26). It is also true for  $\mu = m$  by (1.19) with  $l = 0$  and the fact that  $\lambda_1 + \dots + \lambda_{M-t} = M-t$ . So we may assume  $1 \leq m-\mu \leq M-t$ .

Now

$$\begin{aligned} & \frac{1}{(m-\mu)!} \left( \frac{d}{dz} \right)^{m-\mu} \left( \prod_{i=1}^{M-t} B_{s,\lambda_i}(z) \right) \\ & = \sum_{1 \leq i_1 < \dots < i_m - \mu \leq M-t} \left( \prod_{j=1}^{m-\mu} a_{s,\lambda_{i_j}} \right) \prod_{\substack{1 \leq i \leq M-t \\ i \neq i_j (1 \leq j \leq m-\mu)}} B_{s,\lambda_i}(z). \end{aligned}$$

This together with (1.27), (1.19) with  $l = 0$  and the fact that  $\lambda_1 + \dots + \lambda_{M-t} = M-t$  yields (1.25). Observing (1.10), (1.24) and (1.25), we obtain for  $m = 0, 1, \dots, \left(1 - \frac{1}{q}\right) RM - 1$ 

$$\begin{aligned} \text{ord}_p \frac{Q^{(m)}(0)}{m!} & \geq \min_{\substack{1 \leq s \leq R, (s,q)=1 \\ t=1, \dots, M \\ \mu=0, \dots, m}} \left\{ \text{ord}_p \frac{F^{(t-1)}(sp^\theta)}{(t-1)!} \right. \\ & \quad \left. + (t-1-\mu)\theta - (m-\mu)\theta - (M-t) \frac{\log R}{\log p} \right\} - M \text{ord}_p R! \end{aligned}$$

$$\begin{aligned} &\geq \min_{\substack{1 \leq s \leq R, (s,q)=1 \\ t=0, \dots, M-1}} \left\{ \text{ord}_p \frac{F^{(t)}(sp^\theta)}{t!} + t\theta \right\} \\ &\quad - \left( \left( 1 - \frac{1}{q} \right) RM - 1 \right) \theta - M \text{ord}_p R! - (M-1) \frac{\log R}{\log p} \\ &\geq \theta, \end{aligned}$$

where the last inequality follows from (1.8). This proves (1.21), i.e.,  $Q(z)$  is a normal function.

The normal function

$$F(z) - Q(z)$$

has zeros at

$$sp^\theta, \quad 1 \leq s \leq R, \quad (s, q) = 1$$

of multiplicities at least  $M$ . By Lemma 1.1, there exists a normal function  $g(z)$  such that

$$F(z) = Q(z) + g(z) \prod_{\substack{s=1 \\ (s,q)=1}}^R (z - sp^\theta)^M.$$

Note that  $\text{ord}_p g\left(\frac{l}{q} p^\theta\right) \geq 0$ , because  $g(z)$  is normal and  $(q, p) = 1$ , whence

 $\text{ord}_p \left(\frac{l}{q} p^\theta\right) \geq \theta > 0$ . Thus for every  $l \in \mathbf{Z}$ , we have

$$\text{ord}_p F\left(\frac{l}{q} p^\theta\right) \geq \min \left( \text{ord}_p Q\left(\frac{l}{q} p^\theta\right), \left(1 - \frac{1}{q}\right) RM\theta \right).$$

This together with (1.11) and (1.8) implies

$$\text{ord}_p F\left(\frac{l}{q} p^\theta\right) \geq \left(1 - \frac{1}{q}\right) RM\theta.$$

The proof of the lemma is thus complete.

### Chapter 2. Arithmetic tools and estimates

We first introduce briefly the concept of logarithmic absolute height of an algebraic number  $\alpha$ . Let  $\alpha$  be of degree  $d$ ,  $a_0 > 0$  be the leading coefficient of its minimal polynomial  $f$  over  $\mathbf{Z}$ ,  $H_0(\alpha)$  be its usual height, i.e., the maximum of the absolute values of the coefficients of  $f$ ,  $\alpha_1, \dots, \alpha_d$  be its conjugates over  $\mathbf{Q}$ . Write

$$M(\alpha) = a_0 \prod_{i=1}^d \max(1, |\alpha_i|).$$

Let  $E$  be a number field containing  $\alpha$ . Write

$$(2.1) \quad H_E(\alpha) = \prod_v \max(1, |\alpha|_v),$$

where  $v$  runs over all valuations of  $E$  normalized in the usual way to satisfy the product formula  $\prod_v |\alpha|_v = 1$  for  $\alpha \neq 0$ . More precisely, for each embedding  $\sigma$  of  $E$  into  $\mathbf{C}$  there is an archimedean valuation  $v$  defined by  $|\alpha|_v = |\sigma(\alpha)|$ ; and for each prime ideal  $\mathfrak{P}$  of  $O_E$  (the ring of algebraic integers in  $E$ ) with absolute norm  $N\mathfrak{P} = N_{E/\mathbf{Q}}\mathfrak{P}$  there is a non-archimedean valuation defined by

$$|\alpha|_v = (N\mathfrak{P})^{-\text{ord}_{\mathfrak{P}}\alpha},$$

where  $\mathfrak{P}^{\text{ord}_{\mathfrak{P}}\alpha}$  is the exact power of  $\mathfrak{P}$  in the fractional principal ideal of  $E$  generated by  $\alpha$ . The numbers

$$H(\alpha) = (H_E(\alpha))^{[E:\mathbf{Q}]}$$

and

$$h(\alpha) = \log H(\alpha)$$

are independent of  $E$ . We call  $H(\alpha)$  and  $h(\alpha)$  the *absolute height* and the *logarithmic absolute height* of  $\alpha$ , respectively. The relation

$$H_{\mathbf{Q}(\alpha)}(\alpha) = M(\alpha)$$

(see, for example, Bertrand [8], Lemma 11) shows that

$$h(\alpha) = \frac{1}{d} \log M(\alpha).$$

For any algebraic numbers  $\alpha, \beta, \alpha_1, \dots, \alpha_n$  and any  $0 \neq m \in \mathbf{Z}$ , we have

$$(2.2) \quad h(\alpha\beta) \leq h(\alpha) + h(\beta),$$

$$(2.3) \quad h(\alpha^m) = |m| h(\alpha),$$

$$(2.4) \quad h(\alpha_1 + \dots + \alpha_n) \leq h(\alpha_1) + \dots + h(\alpha_n) + \log n.$$

From the inequality

$$M(\alpha) \leq (d+1)^{1/2} H_0(\alpha)$$

(see Mahler [22]) it follows that

$$h(\alpha) \leq \frac{1}{d} (\log H_0(\alpha) + \log d),$$

since  $h(\alpha) = \log H_0(\alpha)$  for  $\alpha \in \mathbf{Q}$  and  $x+1 \leq x^2$  for  $x \geq 2$ . By (2.1) and the product formula, we have

$$(2.5) \quad H_E(\beta) = H_E(1/\beta) \quad \text{for } \beta \in E, \beta \neq 0.$$

Now we give a  $p$ -adic analogue of the Liouville inequality. For every prime ideal  $\mathfrak{P}$  of  $O_E$ , let  $e_{\mathfrak{P}}$  be its ramification index,  $f_{\mathfrak{P}}$  its residue class degree,  $p$  the unique rational prime contained in  $\mathfrak{P}$ . Write

$$\text{ord}_p = \frac{1}{e_{\mathfrak{P}}} \text{ord}_{\mathfrak{P}}.$$

Denote by  $||_v$  the non-archimedean valuation determined by  $\mathfrak{P}$ . Then for every  $\beta \in E$ , we have

$$p^{-f_{\mathfrak{P}} \text{ord}_{\mathfrak{P}} \beta} = (N\mathfrak{P})^{-\text{ord}_{\mathfrak{P}} \beta} = |\beta|_v \leq H_E(\beta).$$

If  $\beta \neq 0$ , we can apply the above inequality to  $1/\beta$  and obtain, by (2.5),

$$p^{f_{\mathfrak{P}} \text{ord}_{\mathfrak{P}} \beta} \leq H_E(\beta),$$

whence

$$(2.6) \quad \text{ord}_p \beta \leq \frac{\log H_E(\beta)}{e_{\mathfrak{P}} f_{\mathfrak{P}} \log p} = \frac{[E:\mathcal{Q}]}{e_{\mathfrak{P}} f_{\mathfrak{P}} \log p} h(\beta).$$

For a polynomial  $P$  denote by  $L(P)$  its length, i.e., the sum of the absolute values of its coefficients.

LEMMA 2.1. Suppose  $P(x_1, \dots, x_m) \in \mathbf{Z}[x_1, \dots, x_m]$  satisfies

$$\deg_{x_k} P \leq N_k \quad (\geq 1), \quad 1 \leq k \leq m.$$

If  $\beta_1, \dots, \beta_m \in E$  and  $P(\beta_1, \dots, \beta_m) \neq 0$ , then

$$\text{ord}_p P(\beta_1, \dots, \beta_m) \leq \frac{[E:\mathcal{Q}]}{e_{\mathfrak{P}} f_{\mathfrak{P}} \log p} \left\{ \log L(P) + \sum_{k=1}^m N_k h(\beta_k) \right\}.$$

Proof. For each valuation  $v$  of  $E$  we have

$$(2.7) \quad \max(1, |P(\beta_1, \dots, \beta_m)|_v) \leq C_v \prod_{k=1}^m (\max(1, |\beta_k|_v))^{N_k},$$

where  $C_v = L(P)$  if  $v$  is archimedean and  $C_v = 1$  otherwise. On multiplying (2.7) for all  $v$  and taking  $[E:\mathcal{Q}]$ -th root we obtain

$$H(P(\beta_1, \dots, \beta_m)) \leq L(P) \prod_{k=1}^m (H(\beta_k))^{N_k},$$

whence

$$h(P(\beta_1, \dots, \beta_m)) \leq \log L(P) + \sum_{k=1}^m N_k h(\beta_k).$$

This together with (2.6) proves the lemma.

We will deduce a version of Siegel's lemma (Lemma 2.2 below) from the following

LEMMA (Anderson and Masser [2]). Let  $E$  be an algebraic number field of degree  $D$ . For each valuation  $v$  of  $E$  let  $\mu_v$  be an element of  $E$  and let  $M_v$  be

a non-negative real number such that  $M_v = 1$  except for finitely many  $v$ . Put  $M = \prod_v M_v$ . Then there are at most  $(2M^{1/D} + 1)^D$  elements  $\xi$  of  $E$  such that

$$|\xi - \mu_v|_v \leq M_v$$

for all  $v$ .

LEMMA 2.2. Let  $\beta_1, \dots, \beta_r$  be algebraic numbers in an algebraic number field  $E$  of degree  $D$ . Suppose that

$$P_{i,j} \in \mathbf{Z}[x_1, \dots, x_r] \quad (1 \leq i \leq n, 1 \leq j \leq m) \text{ (not all zero)}$$

satisfy

$$\deg_{x_k} P_{i,j} \leq N_{j,k} \quad (1 \leq i \leq n, 1 \leq j \leq m, 1 \leq k \leq r).$$

Write

$$X = \max_{1 \leq j \leq m} \left\{ \left( \sum_{i=1}^n L(P_{i,j}) \right) \exp \left( \sum_{k=1}^r N_{j,k} h(\beta_k) \right) \right\}$$

and

$$\gamma_{i,j} = P_{i,j}(\beta_1, \dots, \beta_r) \quad (1 \leq i \leq n, 1 \leq j \leq m).$$

If  $n > mD$ , then there exist rational integers  $y_1, \dots, y_n$  with

$$0 < \max_{1 \leq i \leq n} |y_i| \leq X^{mD/(n-mD)}$$

such that

$$\sum_{i=1}^n \gamma_{i,j} y_i = 0 \quad (1 \leq j \leq m).$$

Remark. This is a slight refinement of Lemma 4 in Mignotte and Waldschmidt [24].

Proof. Let

$$(2.8) \quad A = [X^{mD/(n-mD)}].$$

For each  $y = (y_1, \dots, y_n) \in \mathbf{Z}^n$  with

$$0 \leq y_i \leq A \quad (1 \leq i \leq n)$$

we set  $\lambda = (\lambda_1, \dots, \lambda_m)$  by

$$(2.9) \quad \lambda_j = \sum_{i=1}^n \gamma_{i,j} y_i \in E \quad (1 \leq j \leq m).$$

Further for each  $j$  with  $1 \leq j \leq m$  and each valuation  $v$  of  $E$ , let

$$\mu_{v,j} = \begin{cases} \sum_{i=1}^n \gamma_{i,j} \cdot \frac{1}{2}A, & \text{if } v \text{ is archimedean,} \\ 0, & \text{otherwise,} \end{cases}$$

and

$$M_{v,j} = A_{v,j} \prod_{k=1}^r (\max(1, |\beta_k|_v))^{N_{j,k}}$$

where

$$A_{v,j} = \begin{cases} \frac{1}{2} A \sum_{i=1}^n L(P_{i,j}), & \text{if } v \text{ is archimedean,} \\ 1, & \text{otherwise.} \end{cases}$$

Note that

$$(2.10) \quad M_j = \prod_v M_{v,j} = \left\{ \frac{1}{2} A \left( \sum_{i=1}^n L(P_{i,j}) \prod_{k=1}^r (H(\beta_k))^{N_{j,k}} \right)^D \right\}^D \leq (\frac{1}{2} A X)^D.$$

Evidently  $\mu_{v,j} \in E$  and for each  $j$ ,  $M_{v,j} = 1$  except for finitely many  $v$ . By (2.9), we have for archimedean  $v$ 

$$\begin{aligned} |\lambda_j - \mu_{v,j}|_v &= \left| \sum_{i=1}^n \gamma_{i,j} (y_i - \frac{1}{2} A) \right|_v \leq \frac{1}{2} A \sum_{i=1}^n |\gamma_{i,j}|_v \\ &\leq \frac{1}{2} A \left( \sum_{i=1}^n L(P_{i,j}) \right) \prod_{k=1}^r (\max(1, |\beta_k|_v))^{N_{j,k}} = M_{v,j} \quad (1 \leq j \leq m), \end{aligned}$$

and for non-archimedean  $v$ 

$$\begin{aligned} |\lambda_j - \mu_{v,j}|_v &= \left| \sum_{i=1}^n \gamma_{i,j} y_i \right|_v \leq \max_{1 \leq i \leq n} |\gamma_{i,j}|_v \\ &\leq \prod_{k=1}^r (\max(1, |\beta_k|_v))^{N_{j,k}} = M_{v,j} \quad (1 \leq j \leq m). \end{aligned}$$

Thus all the  $(A+1)^n$   $\lambda = (\lambda_1, \dots, \lambda_m)$ , which correspond by (2.9) to the  $(A+1)^n$   $y = (y_1, \dots, y_n) \in \mathbf{Z}^n$  with  $0 \leq y_i \leq A$  ( $1 \leq i \leq n$ ), satisfy

$$|\lambda_j - \mu_{v,j}|_v \leq M_{v,j} \quad \text{for all } v \quad (1 \leq j \leq m).$$

On the other hand, by the Lemma of Anderson and Masser, and by (2.10), there exist at most

$$\prod_{j=1}^m (2M_j^{1/D} + 1)^D \leq (AX + 1)^{mD}$$

 $\xi = (\xi_1, \dots, \xi_m) \in E^m$  satisfying

$$|\xi_j - \mu_{v,j}|_v \leq M_{v,j} \quad \text{for all } v \quad (1 \leq j \leq m).$$

Now (2.8) and the fact that  $X \geq 1$  imply

$$(AX + 1)^{mD} \leq (X(A+1))^{mD} < (A+1)^n.$$

Thus by the box-principle, there exist two distinct integral points  $y' = (y'_1, \dots, y'_n)$  and  $y'' = (y''_1, \dots, y''_n)$  with

$$0 \leq y'_i \leq A, \quad 0 \leq y''_i \leq A \quad (1 \leq i \leq n)$$

such that

$$\sum_{i=1}^n \gamma_{i,j} y'_i = \sum_{i=1}^n \gamma_{i,j} y''_i \quad (1 \leq j \leq m).$$

Hence  $y = (y_1, \dots, y_n) = (y'_1 - y''_1, \dots, y'_n - y''_n) \in \mathbf{Z}^n$  satisfies

$$\sum_{i=1}^n \gamma_{i,j} y_i = 0 \quad (1 \leq j \leq m)$$

and

$$0 < \max_{1 \leq i \leq n} |y_i| \leq A \leq X^{mD/(n-mD)}.$$

This completes the proof of the lemma.

For every positive integer  $k$ , let  $v(k)$  be the least common multiple of 1, 2, ...,  $k$ . Define for  $z \in \mathbf{C}$ 

$$(2.11) \quad \Delta(z; k) = (z+1) \dots (z+k)/k! \quad (k \in \mathbf{Z}, k \geq 1) \quad \text{and} \quad \Delta(z; 0) = 1,$$

and for  $l, m$  non-negative integers

$$(2.12) \quad \Delta(z; k, l, m) = \frac{1}{m!} \left\{ \frac{d^m}{dy^m} (\Delta(y; k))^l \right\}_{y=z}.$$

LEMMA 2.3. For any  $z \in \mathbf{C}$  and any integers  $k \geq 1, l \geq 1, m \geq 0$ , we have

$$(2.13) \quad |\Delta(z; k, l, m)| \leq (2e)^{kl} \left( \frac{|z| + k}{k} \right)^{kl}.$$

Let  $q$  be a positive integer, and let  $x$  be a rational number such that  $qx$  is a positive integer. Then

$$(2.14) \quad q^{2kl} (v(k))^m \Delta(x; k, l, m) \in \mathbf{Z},$$

and we have

$$v(k) \leq 3^k.$$

Finally, for any positive integers  $k, R$  and  $L$  with  $k \geq R$ , the polynomials  $(\Delta(z+r; k))^l$  ( $r = 0, 1, \dots, R-1; l = 1, \dots, L$ ) are linearly independent.

Proof. Inequality (2.13) is a slight improvement of Lemma 2.4 of Waldschmidt [33] and is proved below. Formula (2.14) is just Lemma T1 of Tijdeman [32]. His upper bound  $4^k$  of  $v(k)$  can be replaced by  $3^k$  by using inequality (3.35) of Rosser and Schoenfeld [27] (see also Hanson [16] for a simple and alternative proof). The last assertion of Lemma 2.3 is just Lemma 4 of Cijsouw and Waldschmidt [11].

To prove (2.13), we may assume  $m \leq kl$ . Then

$$(2.15) \quad \Delta(y; k, l, m) = (\Delta(y; k))^l \sum ((y+j_1) \dots (y+j_m))^{-1},$$

where the summation is over all selections  $j_1, \dots, j_m$  of  $m$  integers from the set  $1, \dots, k$  repeated  $l$  times. Hence

$$|\Delta(z; k, l, m)| \leq \binom{kl}{m} (\Delta(|z|; k))^l \leq 2^{kl} (\Delta(|z|; k))^l.$$

This together with the fact that

$$(2.16) \quad |\Delta(z; k)| \leq \Delta(|z|; k) \leq \frac{(|z|+k)^k}{k!} \leq \left(\frac{|z|+k}{k}\right)^k e^k$$

implies (2.13) at once.

Let  $B', B_n$  be positive real numbers,  $L_1, \dots, L_n$  ( $n \geq 2$ ),  $T$  be positive integers. Put  $L = \max_{1 \leq j \leq n-1} L_j$ .

LEMMA 2.4. Suppose that  $b_1, \dots, b_n, \lambda_1, \dots, \lambda_n, \tau_1, \dots, \tau_{n-1}$  are rational integers satisfying

$$\begin{aligned} |b_j| &\leq B' \quad (1 \leq j \leq n-1), \quad |b_n| \leq B_n, \\ 0 &\leq \lambda_j \leq L_j \quad (1 \leq j \leq n), \\ \tau_j &\geq 0 \quad (1 \leq j \leq n-1), \quad \tau_1 + \dots + \tau_{n-1} \leq T. \end{aligned}$$

Then

$$(2.17) \quad \prod_{j=1}^{n-1} |\Delta(b_n \lambda_j - b_j \lambda_n; \tau_j)| \leq e^T \left(1 + \frac{(n-1)(B_n L + B' L_n)}{T}\right)^T.$$

Remark. This is essentially an estimate in Loxton, Mignotte, van der Poorten and Waldschmidt [19], but we have modified their estimate

$$\prod_{j=1}^{n-1} |\Delta(b_n \lambda_j - b_j \lambda_n; \tau_j)| \leq \left\{ 2e \left(1 + (n-1) \frac{B_n L + B' L_n + 1}{T}\right) \right\}^T$$

by (2.17).

Proof. Without loss of generality, we may assume  $\tau_1 > 0, \dots, \tau_{n-1} > 0$ . By (2.16), we have

$$(2.18) \quad |\Delta(b_n \lambda_j - b_j \lambda_n; \tau_j)| \leq e^{\tau_j} \left( \frac{B_n L + B' L_n + \tau_j}{\tau_j} \right)^{\tau_j}.$$

From the convexity of the function  $f(x) = x \log x$ , we see that for any  $a_i > 0$  and  $x_i > 0$  ( $i = 1, \dots, m$ )

$$\sum_{i=1}^m \frac{a_i}{a_1 + \dots + a_m} \cdot \frac{x_i}{a_i} \log \frac{x_i}{a_i} \geq \frac{x_1 + \dots + x_m}{a_1 + \dots + a_m} \log \frac{x_1 + \dots + x_m}{a_1 + \dots + a_m},$$

whence

$$\sum_{i=1}^m x_i \log \frac{a_i}{x_i} \leq (x_1 + \dots + x_m) \log \frac{a_1 + \dots + a_m}{x_1 + \dots + x_m}.$$

Hence

$$\begin{aligned} (2.19) \quad \sum_{j=1}^{n-1} \tau_j \log \frac{B_n L + B' L_n + \tau_j}{\tau_j} &\leq (\tau_1 + \dots + \tau_{n-1}) \log \left(1 + \frac{(n-1)(B_n L + B' L_n)}{\tau_1 + \dots + \tau_{n-1}}\right) \\ &\leq T \log \left(1 + \frac{(n-1)(B_n L + B' L_n)}{T}\right), \end{aligned}$$

where the last inequality follows from the fact that

$$g(x) = x \log \left(1 + \frac{a}{x}\right) \quad (a > 0)$$

increases for  $x > 0$ . On multiplying (2.18) for  $j = 1, \dots, n-1$  and using (2.19), the lemma follows at once.

By an integral valued polynomial we mean a polynomial  $f(x) \in C[x]$  such that

$$f(m) \in \mathbf{Z} \quad \text{for every } m \in \mathbf{Z}.$$

Write  $\delta f(x)$  for  $f(x) - f(x-1)$ . Then

$$\begin{aligned} (2.20) \quad \delta \Delta(x; 0) &= 0, \\ \delta \Delta(x; k) &= \Delta(x; k-1) \quad (k \geq 1), \end{aligned}$$

for if  $k \geq 2$  then

$$\begin{aligned} \delta \Delta(x; k) &= \frac{(x+1) \dots (x+k)}{k!} - \frac{x \dots (x+k-1)}{k!} \\ &= \frac{(x+1) \dots (x+k-1)(x+k-x)}{k!} = \Delta(x; k-1), \end{aligned}$$

and  $\delta \Delta(x; 0) = 0$ ,  $\delta \Delta(x; 1) = \Delta(x; 0)$  are obvious. Let  $N = \{m \in \mathbf{Z} \mid m \geq 0\}$ .

LEMMA 2.5. Suppose  $m \in N$ ,  $a \in C$ ,  $a \neq 0$ . Then

$$\det(\Delta(aj; k))_{0 \leq j, k \leq m} \neq 0.$$

Proof. The case  $m = 0$  is trivial. So we may assume  $m \geq 1$ . Suppose that the determinant equals to zero, we proceed to deduce a contradiction. Thus there exist complex numbers  $\lambda_0, \lambda_1, \dots, \lambda_m$ , not all zero, such that

$$\sum_{k=0}^m \lambda_k \Delta(aj; k) = 0, \quad j = 0, 1, \dots, m.$$

Hence the polynomial

$$\sum_{k=0}^m \lambda_k \Delta(x; k),$$

being of degree at most  $m$ , has  $m+1$  zeros at  $a_j$  with  $j = 0, 1, \dots, m$ . So  $\sum_{k=0}^m \lambda_k \Delta(x; k)$  is identically zero, a contradiction to the fact that  $\Delta(x; 0)$ ,  $\Delta(x; 1), \dots$ ,  $\Delta(x; m)$  are linearly independent over  $C$ . This proves the lemma.

**LEMMA 2.6.** *Every integral valued polynomial  $f(x)$  of degree  $k > 0$  can be expressed as*

$$(2.21) \quad f(x) = a_k \Delta(x; k) + a_{k-1} \Delta(x; k-1) + \dots + a_1 \Delta(x; 1) + a_0 \Delta(x; 0),$$

where  $a_0, \dots, a_k$  are rational integers.

**Proof.** By Lemma 2.5 with  $a = 1$ , there exists a unique  $(k+1)$ -tuple  $(a_0, \dots, a_k) \in C^{k+1}$  such that (2.21) holds. It remains only to show that  $a_0, \dots, a_k$  are rational integers. By (2.20), (2.21) we get

$$\delta f(x) = a_k \Delta(x; k-1) + a_{k-1} \Delta(x; k-2) + \dots + a_1.$$

Write

$$\delta^2 f(x) = \delta(\delta f(x)), \quad \dots, \quad \delta^k f(x) = \delta(\delta^{k-1} f(x)).$$

Then

$$f(-1) = a_0, \quad (\delta f(x))_{x=-1} = a_1, \quad \dots, \quad (\delta^k f(x))_{x=-1} = a_k.$$

Since  $f(x)$  is integral valued, so are  $\delta f(x)$ ,  $\delta^2 f(x)$ ,  $\dots$ ,  $\delta^k f(x)$ . Hence  $a_0, a_1, \dots, a_k$  are rational integers. This completes the proof of the lemma.

**LEMMA 2.7.** *For every positive integer  $n$ , we have*

$$n! > \sqrt{2\pi} n^{n+1/2} e^{-n}.$$

**Proof.** By a formula for  $\Gamma(x)$  at p. 253 of Whittaker and Watson [34], we have

$$n! = \Gamma(n+1) = (n+1)^{n+1/2} e^{-(n+1)} (2\pi)^{1/2} e^{\theta/(12(n+1))}, \quad \theta > 0.$$

Since  $(1+(1/n))^{n+1/2} > e$  for  $n = 1, 2, \dots$ , we obtain

$$n! > \sqrt{2\pi} n^{n+1/2} e^{-n}.$$

### Chapter 3. A proposition towards the proof of Theorem 1

In this chapter we prove a proposition towards the proof of Theorem 1. The proof follows the main lines of Baker [6] and Waldschmidt [33]. We use the notation introduced for Theorem 1 and let  $x$  and  $\theta$  be defined

as in Lemma 1.2. Put

$$G = Np - 1 = p^{f_p} - 1$$

and let  $\zeta \in K_p$  be the  $G$ th primitive root of unity fixed in Section 1.3. By the fact that  $\text{ord}_p \alpha_j = 0$  ( $1 \leq j \leq n$ ) (see (0.5)) and Lemma 1.3, there exists  $(r'_1, \dots, r'_n) \in Z^n$  with  $0 \leq r'_j < G$  ( $1 \leq j \leq n$ ) such that

$$e_p \text{ord}_p(\alpha_j \zeta^{r'_j} - 1) \geq 1 \quad (1 \leq j \leq n).$$

Let  $r_1, \dots, r_n$  be the rational integers such that

$$r_j \equiv p^x r'_j \pmod{G}, \quad 0 \leq r_j < G \quad (1 \leq j \leq n).$$

Then we see, by Lemma 1.2, that

$$(3.1) \quad \text{ord}_p(\alpha_j^{p^x} \zeta^{r_j} - 1) > \theta + \frac{1}{p-1} \quad (1 \leq j \leq n).$$

For later references, we give an expression (the following formula (3.3)) for

$$(\alpha_j^{p^x} \zeta^{r_j})^{1/q} = \exp\left(\frac{1}{q} \log(\alpha_j^{p^x} \zeta^{r_j})\right),$$

where the logarithmic and exponential functions are  $p$ -adic functions, which are well defined by (3.1) and the fact that  $\text{ord}_p q = 0$  (see (0.1)). By Section 1.1, (d), we have

$$(3.2) \quad ((\alpha_j^{p^x} \zeta^{r_j})^{1/q})^q = \alpha_j^{p^x} \zeta^{r_j}.$$

On comparing (3.2) with  $(\alpha_j^{p^x} \zeta^{br_j})^q = \alpha_j^{p^x} \zeta^{r_j}$ , where  $\alpha_j' \in C_p$  is a  $q$ th root of  $\alpha_j$  and  $b$  is defined by  $bq \equiv 1 \pmod{G}$  and  $0 \leq b < G$ , and on noting that  $(p^x, q) = 1$  (see (0.1)), it is possible to choose a  $q$ th root  $\alpha_j^{1/q} \in C_p$  of  $\alpha_j$  such that

$$(3.3) \quad (\alpha_j^{p^x} \zeta^{r_j})^{1/q} = (\alpha_j^{1/q})^{p^x} \zeta^{br_j} \quad (1 \leq j \leq n).$$

**3.1. Statement of the proposition.** We define  $h_j = h_j(n, q; c_0, c_2)$  ( $0 \leq j \leq 7$ ),  $h_8 = h_8(n, q; c_0, c_2, c_3)$ ,  $\varepsilon_j = \varepsilon_j(n, q; c_0, c_2)$  ( $j = 1, 2$ ) by the following 11 formulas, which will be referred as (3.4):

$$h_0 = n \log(2^{11} n q),$$

$$h_1 = 2^5 c_0 (2c_2 q)^n (q-1) \frac{n^{2n+1}}{n!} h_0,$$

$$h_2 = 2^5 c_0 (2c_2 q)^{n-1} (q-1) \frac{n^{2n-1}}{n!},$$

$$1 + \varepsilon_1 = \left(1 - \frac{1}{h_2}\right)^{-n},$$

$$\begin{aligned}
 (3.4) \quad h_3 &= \frac{h_1 - 1}{n^2}, \\
 1 + \varepsilon_2 &= e^{1/h_3}, \\
 h_4 &= \frac{h_1}{h_0 + 1}, \\
 h_5 &= \frac{2^8 c_0 (1 + \varepsilon_1) (1 + \varepsilon_2)}{\sqrt{2 \pi n} \left(1 - \frac{1}{32 n}\right)}, \\
 h_6 &= \frac{2^6 h_1}{n}, \\
 \frac{1}{h_7} &= \frac{9 \cdot 10^{-15}}{h_0 h_1} + \frac{(n+1) \log (2^6 h_0 h_1)}{2^6 h_0 h_1}, \\
 h_8 &= c_2 n (q-1) \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right),
 \end{aligned}$$

where  $\log (2^{11} nq)$  and  $\log (2^6 h_0 h_1)$  denote the usual logarithms. (In the sequel, it is easy to distinguish from the context what the symbol  $\log$  (or  $\exp$ ) means: the usual or  $p$ -adic logarithmic (or exponential) function.)

In this chapter we suppose  $c_0, c_1, c_2, c_3, c_4$  to be real numbers satisfying the following conditions (3.5), (3.6) and (3.7):

$$\begin{aligned}
 (3.5) \quad 2 \leq c_0 \leq 2^4, \quad 2 \leq c_1 \leq 7/2, \quad 8/3 \leq c_2 \leq 14, \\
 2^5 \leq c_3 \leq 2^8, \quad 2^5 \leq c_4 \leq 2^8;
 \end{aligned}$$

$$\begin{aligned}
 (3.6) \quad & \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \left(1 - \frac{1}{q}\right)^2 \\
 & \geq \left(\frac{1}{h_6} + \frac{1}{h_7}\right) \left(1 + \frac{1}{c_0 - 1}\right) c_1 + \left(1 + \frac{1}{c_0 - 1}\right) \frac{1}{c_2} \\
 & + \left\{1 + \left(1 + \frac{1}{h_0}\right) \log 3\right\} \left(\frac{1}{q} + \frac{1}{c_0 - 1}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_3} \\
 & + \left(1 + \frac{1}{h_4}\right) \left\{4 + \frac{1}{2^{10} nq} + \frac{2 \log h_5}{h_0} + \frac{1}{n} \left(1 + \frac{1}{c_0 - 1}\right)\right\} \\
 & + \left(1 + \frac{1}{p-1}\right) \frac{1}{q^n} \left\{\frac{1}{c_4}\right\};
 \end{aligned}$$

$$\begin{aligned}
 (3.7) \quad c_1 &\geq \left(1 + \frac{1}{h_8}\right) \left(2 + \frac{1}{p-1}\right) \\
 & + \left\{2 + \frac{1}{h_8} + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q} + \frac{n \log (h_0 + 1)}{h_0}\right\} \frac{2 + 1/(p-1)}{n q^n} \cdot \frac{1}{c_3}.
 \end{aligned}$$

The existence of such real numbers  $c_0, \dots, c_4$  will be proved in Chapter 5. Put

$$(3.8) \quad V_{n-1}^* = \max (p^{f_p}, (2^{11} n q^{n-1} D^{n-1} V_{n-1}^+)^n),$$

$$(3.9) \quad W^* = \max (W, n \log (2^{11} nq D)).$$

Let  $U$  be a real number satisfying

$$\begin{aligned}
 (3.10) \quad U &= (1 + \varepsilon_1) (1 + \varepsilon_2) c_0 c_1 c_2^n c_3 c_4 \frac{n^{2n+1}}{n!} q^{2n} (q-1) \\
 & \times \frac{G(2+1/(p-1))^n}{e_p(f_p \log p)^{n+2}} D^{n+2} V_1 \dots V_n W^* \log V_{n-1}^*.
 \end{aligned}$$

PROPOSITION 1. Suppose that (0.5)–(0.8) hold. Then  $\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) < U$ .

3.2. Notations. The following 8 formulas will be referred as (3.11):

$$\begin{aligned}
 Y &= \frac{e_p f_p \log p}{q^n D} \cdot U, \\
 S &= q \left[ \frac{c_3 n D W^*}{f_p \log p} \right], \\
 T &= \left[ \frac{U f_p \log p}{q^n D} \cdot \frac{1}{c_1 c_3 W^* \theta} \right] = \left[ \frac{Y}{c_1 c_3 W^* e_p \theta} \right],
 \end{aligned}$$

$$\begin{aligned}
 L_{-1} &= [W^*], \\
 L_0 &= \left[ \frac{U e_p f_p \log p}{q^n D} \cdot \frac{1}{c_1 c_4 (L_{-1} + 1) \log V_{n-1}^*} \right] = \left[ \frac{Y}{c_1 c_4 (L_{-1} + 1) \log V_{n-1}^*} \right], \\
 L_j &= \left[ \frac{U e_p f_p \log p}{q^n D} \cdot \frac{1}{c_1 c_2 n p^* S V_j} \right] = \left[ \frac{Y}{c_1 c_2 n p^* S V_j} \right] \quad (1 \leq j \leq n), \\
 L &= \max_{1 \leq j < n} L_j = L_1 \quad (\text{see (0.2)}), \\
 X_0 &= \left\{ D \prod_{j=-1}^n (L_j + 1) \right\} 3^{T(L_{-1} + 1)} \left( 2e \left( 2 + \frac{S}{L_{-1} + 1} \right) \right)^{(L_{-1} + 1)(L_0 + 1)} \\
 & \times \left( 1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T} \right)^T \exp \left\{ p^* S \sum_{j=1}^n L_j V_j + n D \max_{1 \leq j \leq n} V_j \right\}.
 \end{aligned}$$

For later convenience we proceed to prove the following inequalities (3.12)–(3.27):

$$(3.12) \quad (L_{-1} + 1)(L_0 + 1) \prod_{j=1}^n (L_j + 1 - G) \geq c_0 G \left( 1 - \frac{1}{q} \right) S \binom{T+n}{n},$$

$$(3.13) \quad \frac{1}{n} q^{n-1} S T \theta > \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \frac{1}{c_1} U,$$

$$(3.14) \quad p^* S \sum_{j=1}^n L_j V_j \leq \frac{1}{c_1 c_2} Y,$$

$$(3.15) \quad T(L_{-1} + 1) \leq \left(1 + \frac{1}{h_0}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_1 c_3} Y,$$

$$(3.16) \quad T \log \left(1 + \frac{(n-1)q(B_n L_1 + B' L_0)}{T}\right) \leq \left(2 + \frac{1}{p-1}\right) \frac{1}{c_1 c_3} Y,$$

$$(3.17) \quad (L_{-1} + 1)(L_0 + 1) \left(\theta + \frac{1}{p-1}\right) \leq \left(1 + \frac{1}{h_4}\right) \left(1 + \frac{1}{p-1}\right) \frac{1}{q^n} \frac{1}{c_1 c_4} U,$$

$$(3.18) \quad (L_{-1} + 1)(L_0 + 1) \log \left(2e \left(2 + \frac{S}{L_{-1} + 1}\right)\right) \leq \left(1 + \frac{1}{h_4}\right) \frac{1}{n} \frac{1}{c_1 c_4} Y,$$

$$(3.19) \quad (L_{-1} + 1)(L_0 + 1) \log(qL_n) \leq \left(1 + \frac{1}{h_4}\right) \left(2 + \frac{1}{2^{1/n} nq} + \frac{\log h_5}{h_0}\right) \frac{1}{c_1 c_4} Y,$$

$$(3.20) \quad nD \max_{1 \leq j \leq n} V_j \leq \frac{1}{h_6} Y,$$

$$(3.21) \quad \log(D(L_{-1} + 1) \dots (L_n + 1)) \leq \frac{1}{h_7} Y,$$

$$(3.22) \quad \frac{T \log(L_{-1} + 1)}{\log p} \leq \frac{\log(h_0 + 1)}{h_0} \cdot \frac{2 + 1/(p-1)}{q^n} \cdot \frac{1}{c_1 c_3} U.$$

In (3.23)–(3.25),  $J, k$  are integers with  $0 \leq J \leq \left\lceil \frac{\log L_n}{\log q} \right\rceil$ ,  $0 \leq k \leq n-1$ .

$$(3.23) \quad \left(\left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T + 1\right) \text{ord}_p b_n \leq \left(1 + \frac{1}{h_8}\right) \frac{2 + 1/(p-1)}{nq^n} \cdot \frac{1}{c_1 c_3} U,$$

$$(3.24) \quad \left(\left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T + 1\right) q^{J+k} S \left(\frac{1}{p-1} + \left(1 - \frac{1}{q}\right) \theta\right) \leq \left(1 + \frac{1}{h_8}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_1} U,$$

$$(3.25) \quad \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T \frac{\log(q^{J+k} S)}{\log p} \leq \left(1 + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q}\right) \frac{2 + 1/(p-1)}{nq^n} \cdot \frac{1}{c_1 c_3} U,$$

$$(3.26) \quad L_1 + \dots + L_{n-1} < \frac{1}{2} T,$$

$$(3.27) \quad (L_{-1} + 1)(L_0 + 1) < \frac{1}{4} S T.$$

$$(3.28) \quad \log V_{n-1}^* \geq \max(f_p \log p, h_0)$$

(see (3.8)). By (1.7), (3.28),  $DV_j \geq f_p \log p$  ( $1 \leq j \leq n$ ) (see (0.2)),  $D \geq e_p$  and (3.10), we see that

$$(3.29) \quad \frac{U e_p f_p \log p}{q^n D c_1 c_2 n p^* S V_j G} \geq h_2 \quad (1 \leq j \leq n),$$

whence

$$(3.30) \quad L_j + 1 - G > \frac{U e_p f_p \log p}{q^n D c_1 c_2 n p^* S V_j} - G \geq \frac{U e_p f_p \log p}{q^n D c_1 c_2 n p^* S V_j} \left(1 - \frac{1}{h_2}\right) \quad (1 \leq j \leq n).$$

By (3.30), (3.11) and  $1 + \varepsilon_1 = \left(1 - \frac{1}{h_2}\right)^{-n}$  (see (3.4)) we get

$$(3.31) \quad \begin{aligned} & (L_{-1} + 1)(L_0 + 1) \prod_{j=1}^n (L_j + 1 - G) \\ & > \left(\frac{U e_p f_p \log p}{q^n D}\right)^{n+1} \frac{1}{c_1 c_4 \log V_{n-1}^*} \cdot \frac{1}{(c_1 c_2 n p^* S)^n V_1 \dots V_n} (1 + \varepsilon_1)^{-1}. \end{aligned}$$

Further, by (0.2), (3.28) and the fact that

$$G = p^{f_p} - 1 \geq f_p \log p, \quad D \geq e_p, \quad \theta \leq 1$$

(see (1.7)), we obtain

$$(3.32) \quad \frac{U f_p \log p}{q^n D c_1 c_3 W^* \theta} \geq h_1.$$

This and (3.11) yield

$$\frac{n^2}{T} \leq \frac{n^2}{h_1 - 1} = \frac{1}{h_3},$$

whence by  $1 + \varepsilon_2 = e^{1/h_3}$  (see (3.4))

$$\left(\frac{T+n}{n}\right) \leq \left(1 + \frac{n}{T}\right)^n \frac{T^n}{n!} \leq \exp\left(\frac{n^2}{T}\right) \frac{T^n}{n!} \leq e^{1/h_3} \frac{T^n}{n!} = (1 + \varepsilon_2) \frac{T^n}{n!}.$$

Thus

$$(3.33) \quad c_0 G \left(1 - \frac{1}{q}\right) S \binom{T+n}{n} \leq (1 + \varepsilon_2) c_0 G \left(1 - \frac{1}{q}\right) S \frac{T^n}{n!}.$$

$$(3.34) \quad S T \leq \frac{n}{q^{n-1} \theta} \frac{1}{c_1} U, \quad S \leq \frac{c_3 n q D W^*}{f_p \log p}.$$

In virtue of (3.31), (3.33), (3.34), to prove (3.12) it suffices to show

$$(3.35) \quad U \geq (1 + \varepsilon_1)(1 + \varepsilon_2) c_0 c_1 c_2^n c_3 c_4 \frac{n^{2n+1}}{n!} q^{2n} (q-1) \frac{G}{e_p(f_p \log p)^{n+2}} \left( \frac{p^*}{e_p \theta} \right)^n \times D^{n+2} V_1 \dots V_n W^* \log V_{n-1}^*.$$

By (1.7), (3.35) follows from (3.10) at once. This proves (3.12).

Proof of (3.13). By (3.11), (0.4) and (3.9), we have

$$(3.36) \quad S > q \left( \frac{c_3 n D W^*}{f_p \log p} - 1 \right) \geq \frac{c_3 n q D W^*}{f_p \log p} \left( 1 - \frac{1}{c_3 n} \right).$$

By (3.32) we get

$$(3.37) \quad T > \frac{U f_p \log p}{q^n D c_1 c_3 W^* \theta} - 1 \geq \frac{U f_p \log p}{q^n D c_1 c_3 W^* \theta} \left( 1 - \frac{1}{h_1} \right).$$

Now (3.36) and (3.37) imply (3.13) immediately.

(3.14) is a direct consequence of the definition of  $L_j$  ( $1 \leq j \leq n$ ) (see (3.11)).

Proof of (3.15). By (3.9),  $W^* \geq h_0$ . Hence we see, by (3.11) and (1.7), that

$$T(L_{-1} + 1) \leq \frac{Y(W^* + 1)}{c_1 c_3 W^* e_p \theta} \leq \left( 1 + \frac{1}{h_0} \right) \left( 2 + \frac{1}{p-1} \right) \frac{1}{c_1 c_3} Y.$$

Proof of (3.16). By (3.4), (3.5), we have  $h_1 > 32n$ ,  $c_3 \geq 32$ . Hence

$$\left( 1 - \frac{1}{c_3 n} \right) \left( 1 - \frac{1}{h_1} \right) > 1 - \frac{1}{c_3 n} - \frac{1}{h_1} > 1 - \frac{1}{n}.$$

By (1.4),

$$\frac{e_p \theta}{p^*} < \frac{p-1}{p} < 1.$$

So by (3.11) and (3.13) we see that

$$(3.38) \quad \begin{aligned} \frac{(n-1)qL_j}{T} &\leq (n-1)q \frac{U e_p f_p \log p}{q^n D} \cdot \frac{1}{c_1 c_2 n p^* S T V_j} \\ &\leq \frac{e_p \theta}{p^*} \cdot \frac{f_p \log p}{D V_j} \cdot \frac{n-1}{c_2 n^2 \left( 1 - \frac{1}{c_3 n} \right) \left( 1 - \frac{1}{h_1} \right)} \\ &\leq \frac{1}{c_2 n} \cdot \frac{f_p \log p}{D V_j}. \end{aligned}$$

Hence, on noting that  $c_2 \geq 8/3$  (see (3.5)), we get

$$\begin{aligned} \log \left( 1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T} \right) &\leq \log \left( 1 + \frac{1}{c_2 n} \frac{f_p \log p}{D} \left( \frac{B_n}{V_1} + \frac{B'}{V_n} \right) \right) \\ &\leq \log \left( 1 + \frac{3}{8n} \frac{f_p \log p}{D} \left( \frac{B_n}{V_1} + \frac{B'}{V_n} \right) \right) \leq W \leq W^*. \end{aligned}$$

This together with (1.7) implies (3.16):

$$T \log \left( 1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T} \right) \leq T W^* \leq \frac{Y}{c_1 c_3 e_p \theta} \leq \left( 2 + \frac{1}{p-1} \right) \frac{Y}{c_1 c_3}.$$

In order to prove (3.17)–(3.19), we first establish

$$(3.39) \quad (L_{-1} + 1)(L_0 + 1) \leq \left( 1 + \frac{1}{h_4} \right) \frac{1}{\log V_{n-1}^*} \cdot \frac{Y}{c_1 c_4}.$$

By  $D V_j \geq f_p \log p$  (see (0.2)),  $W^* \geq h_0$  (see (3.9)) and  $G = p^{f_p} - 1 \geq f_p \log p$ , we have

$$\frac{Y}{c_1 c_4 (L_{-1} + 1) \log V_{n-1}^*} \geq h_4,$$

whence

$$L_0 + 1 \leq \frac{Y}{c_1 c_4 (L_{-1} + 1) \log V_{n-1}^*} \left( 1 + \frac{1}{h_4} \right)$$

and (3.39) follows at once.

Proof of (3.17). By (3.28) and  $e_p \leq D$ , we have

$$\frac{Y}{\log V_{n-1}^*} = \frac{U e_p f_p \log p}{q^n D \log V_{n-1}^*} \leq \frac{U}{q^n}.$$

On noting the above inequality and the fact that  $\theta \leq 1$  (see (1.7)), (3.39) implies (3.17) immediately.

Proof of (3.18). Note that by (3.11) and (3.5)

$$\begin{aligned} 2e \left( 2 + \frac{S}{L_{-1} + 1} \right) &\leq 2e \left( 2 + \frac{S}{W^*} \right) \leq 2e \left( 2 + \frac{c_3 n q D}{f_p \log p} \right) \\ &\leq 2e \left( 2 + \frac{2^8 n q D}{\log 2} \right) \leq 2e \left( 1 + \frac{2^8}{\log 2} \right) n q D \\ &\leq 2^{11} n q D \leq (V_{n-1}^*)^{1/n}, \end{aligned}$$

Proof of (3.19). By (3.10), (3.11) and (3.36), we see that

$$qL_n \leq \frac{(1+\varepsilon_1)(1+\varepsilon_2)c_0c_4}{(1-1/(c_3n))} c_2^{n-1} \frac{n^{2n-1}}{n!} q^n (q-1) \frac{G(2+1/(p-1))^n}{p^\alpha (f_p \log p)^n} D^n V_1 \dots \dots V_{n-1} \log V_{n-1}^*.$$

On noting the facts that  $c_4 \leq 2^8$ ,  $c_2 \leq 14$  (see (3.5)),  $n! \geq \sqrt{2\pi n} n^n e^{-n}$  (Lemma 2.7) and  $V_1 \leq \dots \leq V_{n-1} \leq V_{n-1}^+$  (see (0.2)), the above inequality gives

$$qL_n \leq \frac{(1+\varepsilon_1)(1+\varepsilon_2)c_0^{2^8}}{\sqrt{2\pi n}(1-1/(c_3n))} \left( 14 \left( \frac{3e}{\log 2} \right)^{\frac{n-1}{n-1}} n q^{\frac{n+1}{n-1}} D^{\frac{n}{n-1}} V_{n-1}^+ \right)^{n-1} G \log V_{n-1}^*.$$

It is easy to check that

$$14 \left( \frac{3e}{\log 2} \right)^{n/(n-1)} \leq 14 \left( \frac{3e}{\log 2} \right)^2 < 2^{11}.$$

So by the definitions of  $V_{n-1}^*$  (see (3.8)) and  $h_5$  (see (3.4)), we get

$$(3.40) \quad qL_n \leq h_5 (V_{n-1}^*)^{2^{-1/n}} \log V_{n-1}^*.$$

Now we show that

$$(3.41) \quad \log V_{n-1}^* \leq (V_{n-1}^*)^{(1+c)/n} \quad \text{with } c = 1/(2^{11} q).$$

Put

$$g(x) = 2^{11} q^{\frac{x+1}{x-1}} D^{\frac{x}{x-1}} V_{n-1}^+ \geq 2^{11} q \quad \text{for } x \geq 2.$$

By (3.8)

$$(3.42) \quad V_{n-1}^* \geq (ng(n))^n > n^n.$$

Note that

$$(3.43) \quad (x^{(1+c)/n} - \log x)' > 0 \quad \text{for } x > n^n.$$

By (3.42) and (3.43) we see that, in order to prove (3.41), it suffices to show

$$((ng(n))^n)^{(1+c)/n} \geq \log(ng(n))^n \quad (n \geq 2)$$

or equivalently

$$(3.44) \quad n^c (g(n))^{1+c} \geq \log n + \log g(n) \quad (n \geq 2).$$

Now by  $g(x) \geq 2^{11} q$  ( $x \geq 2$ ) and recalling  $c = 1/(2^{11} q)$  (see (3.41)), we obtain

$$\begin{aligned} n^c (g(n))^{1+c} - \log g(n) &\geq (n^c - 1) (g(n))^{1+c} \\ &\geq (n^c - 1) 2^{11} q \geq 2^{11} q c \log n = \log n. \end{aligned}$$

This proves (3.44), whence (3.41) follows. On combining (3.39), (3.40), (3.41) and (3.28), we obtain (3.19).

Proof of (3.20). By (3.8)–(3.11), (3.5), (3.4) and  $G = p^{f_p} - 1 \geq f_p \log p$ , it is readily verified that

$$(3.45) \quad Y \geq 2^6 h_1 D \max_{1 \leq j \leq n} (h_0, \max_{1 \leq j \leq n} V_j).$$

This implies (3.20).

Proof of (3.21). Since  $n \geq 2$ ,  $q \geq 3$  (see (0.1)), we have, by (3.4), (3.5),

$$(3.46) \quad h_0 \geq 18.83, \quad h_2 \geq 2^{13}, \quad h_4 \geq 2^{19} \times \frac{18.83}{19.83}.$$

By (3.39), (3.46), (3.5) and (3.28), we get

$$(3.47) \quad (L_{-1} + 1)(L_0 + 1) \leq \frac{1}{2^6 \cdot 18.83} \cdot \left( 1 + \frac{19.83}{2^{19} \times 18.83} \right) Y.$$

By (3.36), (0.2), (3.5), (3.9) we see that

$$\begin{aligned} (3.48) \quad (c_1 c_2 n p^\alpha S)^n V_1 \dots V_n &\geq (c_1 c_2 n)^n \left( 1 - \frac{1}{c_3 n} \right)^n (c_3 n q W^*)^n \frac{D^n V_1 \dots V_n}{(f_p \log p)^n} \\ &\geq (c_1 c_2 (c_3 n^2 - n) q W^*)^n \geq \left( 2 \cdot \frac{8}{3} \cdot (2^7 - 2) \cdot 3 \cdot 18.83 \right)^n \\ &= (37961.28)^n. \end{aligned}$$

Now (3.29) yields

$$L_j + 1 \leq \frac{Y}{c_1 c_2 n p^\alpha S V_j} \left( 1 + \frac{1}{h_2} \right) \quad (1 \leq j \leq n),$$

whence on applying (3.46) and (3.48), we get

$$(3.49) \quad (L_1 + 1) \dots (L_n + 1) \leq \left( \frac{1 + 2^{-13}}{37961.28} \right)^n Y^n \leq \left( \frac{1 + 2^{-13}}{37961.28} \right)^2 Y^n.$$

(3.47) and (3.49) imply

$$D(L_{-1} + 1) \dots (L_n + 1) \leq 5.76 \cdot 10^{-13} Y^{n+1} D.$$

This together with (3.45) implies

$$\begin{aligned} \frac{\log(D(L_{-1} + 1) \dots (L_n + 1))}{Y} &\leq \frac{\log(5.76 \cdot 10^{-13} D)}{Y} + (n+1) \frac{\log Y}{Y} \\ &\leq \frac{5.76 \cdot 10^{-13} D}{2^6 h_0 h_1 D} + (n+1) \frac{\log(2^6 h_0 h_1)}{2^6 h_0 h_1} = \frac{1}{h_7}. \end{aligned}$$

Proof of (3.22). By the facts that

$$\left(\frac{\log(x+1)}{x}\right)' < 0 \quad \text{for } x \geq 2$$

and  $W^* \geq h_0$  (see (3.9)), and by (3.11), (1.7), we see that

$$\begin{aligned} \frac{T \log(L_{-1} + 1)}{\log p} &\leq \frac{U}{q^n} \cdot \frac{f_p}{D} \theta \cdot \frac{\log(W^* + 1)}{W^*} \cdot \frac{1}{c_1 c_3} \\ &\leq \frac{U}{q^n} \cdot \frac{1}{e_p \theta} \cdot \frac{\log(h_0 + 1)}{h_0} \cdot \frac{1}{c_1 c_3} \\ &\leq \frac{\log(h_0 + 1)}{h_0} \cdot \frac{2 + 1/(p-1)}{q^n} \cdot \frac{1}{c_1 c_3} U. \end{aligned}$$

Proof of (3.23). We may assume  $\text{ord}_p b_n \neq 0$ , since if  $\text{ord}_p b_n = 0$  (3.23) is trivial. By (0.7), we have

$$\text{ord}_p b_n \leq \frac{\log B_0}{\log p} \leq \frac{W}{\log p} \leq \frac{W^*}{\log p}.$$

By (0.2), (3.38) (using its second line) and the fact that  $p^*/(e_p \theta) > 1$ , we see that

$$(3.50) \quad \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T \geq \left(1 - \frac{1}{q}\right) \frac{1}{n} \frac{T}{L_n} \geq h_8.$$

So by  $e_p f_p \leq D$ , (1.7) and (3.50), we obtain

$$\begin{aligned} \left(\left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T + 1\right) \text{ord}_p b_n &\leq \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T \left(1 + \frac{1}{h_8}\right) \frac{W^*}{\log p} \\ &\leq \left(1 + \frac{1}{h_8}\right) \frac{2 + 1/(p-1)}{n q^n} \cdot \frac{1}{c_1 c_3} U. \end{aligned}$$

Proof of (3.24). By (1.3), (1.4) we have  $\theta > 1/p$ , whence

$$\frac{1}{p-1} < \frac{p}{p-1} \theta$$

and

$$\frac{1}{p-1} + \left(1 - \frac{1}{q}\right) \theta < \left(2 + \frac{1}{p-1} - \frac{1}{q}\right) \theta < \left(2 + \frac{1}{p-1}\right) \theta.$$

By (3.50), (3.11) and the fact that  $k \leq n-1$ , we see that

$$\begin{aligned} &\left(\left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T + 1\right) q^{J+k} S \left(\frac{1}{p-1} + \left(1 - \frac{1}{q}\right) \theta\right) \\ &< \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T \left(1 + \frac{1}{h_8}\right) q^{J+n-1} S \left(2 + \frac{1}{p-1}\right) \theta \\ &< \left(1 + \frac{1}{h_8}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{n} q^{n-1} S T \theta \leq \left(1 + \frac{1}{h_8}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_1} U. \end{aligned}$$

Proof of (3.25). By (3.9),  $W^* \geq n \log(2^{11} nqD) \geq h_0$ . So by (3.5) we get

$$\log \left(\frac{c_3 nqD}{f_p \log p}\right) \leq \log \left(\frac{2^8}{\log 2} nqD\right) < \log(2^{11} nqD) \leq \frac{1}{n} W^*$$

and

$$\frac{\log S}{W^*} \leq \frac{1}{W^*} \left(\log \left(\frac{c_3 nqD}{f_p \log p}\right) + \log W^*\right) \leq \frac{1}{n} + \frac{\log h_0}{h_0}.$$

Hence, by  $e_p f_p \leq D$  and (1.7), we obtain

$$(3.51) \quad T \frac{\log S}{\log p} \leq \frac{f_p}{D} \theta \cdot \frac{1}{q^n} \cdot \frac{U}{c_1 c_3} \cdot \frac{\log S}{W^*} \leq \left(\frac{1}{n} + \frac{\log h_0}{h_0}\right) \frac{2 + 1/(p-1)}{q^n} \cdot \frac{1}{c_1 c_3} U.$$

Similarly, by the fact that  $k \leq n-1$ ,

$$\begin{aligned} (3.52) \quad T \frac{\log q^k}{\log p} &\leq \frac{(n-1) T \log q}{\log p} \leq \frac{(n-1) T}{\log p} \cdot \frac{1}{n} W^* \leq \left(1 - \frac{1}{n}\right) \frac{U}{q^n c_1 c_3} \cdot \frac{f_p}{D} \theta \\ &\leq \left(1 - \frac{1}{n}\right) \frac{2 + 1/(p-1)}{q^n} \cdot \frac{1}{c_1 c_3} U. \end{aligned}$$

On noting that

$$\frac{\log q^J}{q^J} \leq \frac{\log q}{q} \quad \text{for } J \geq 0,$$

we get (again by  $e_p f_p \leq D$ , (1.7) and (3.9))

$$(3.53) \quad \frac{T}{\log p} \cdot \frac{\log q^J}{q^J} \leq \frac{U f_p}{q^n D c_1 c_3 W^* \theta} \cdot \frac{\log q}{q} \leq \frac{1}{h_0} \cdot \frac{\log q}{q} \cdot \frac{2 + 1/(p-1)}{q^n} \cdot \frac{1}{c_1 c_3} U.$$

It follows from (3.51)–(3.53) that

$$\begin{aligned} \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-j} T \frac{\log(q^{j+k} S)}{\log p} &\leq \frac{1}{n} \left( T \frac{\log S}{\log p} + T \frac{\log q^k}{\log p} + \frac{T}{\log p} \cdot \frac{\log q^j}{q^j} \right) \\ &\leq \left(1 + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q}\right) \frac{2+1/(p-1)}{n q^n} \cdot \frac{1}{c_1 c_3} U. \end{aligned}$$

Proof of (3.26). By (3.38), (0.2) and  $c_2 \geq 8/3$  (see (3.5)),  $q \geq 3$  (see (0.1)), we have

$$\frac{L_j}{T} \leq \frac{1}{c_2 n(n-1)q} \leq \frac{1}{8n(n-1)} \quad (1 \leq j \leq n).$$

Hence

$$\frac{L_1 + \dots + L_{n-1}}{T} \leq \frac{1}{8n} < \frac{1}{2}.$$

This proves (3.26).

Proof of (3.27). By (3.13) and the facts that  $\theta \leq 1$  (see (1.7)),  $c_3 \geq 2^5$ ,  $h_1 > 2$  (see (3.4), (3.5)), we have

$$\begin{aligned} \frac{1}{4} S T &> \frac{1}{q^{n-1}} \cdot \frac{1}{4} \cdot \left(n - \frac{1}{c_3}\right) \left(1 - \frac{1}{h_1}\right) \frac{1}{c_1} U \\ &> \frac{1}{4} \cdot (2-1) \cdot \left(1 - \frac{1}{2}\right) \cdot \frac{U}{q^{n-1} c_1} = \frac{U}{8 q^{n-1} c_1}. \end{aligned}$$

On the other hand, by (3.39), (3.28) and the facts that  $h_4 \geq 1$  (see (3.46)),  $c_4 \geq 2^5$  (see (3.5)),  $q \geq 3$  (see (0.1)), we obtain

$$\begin{aligned} (L_{-1} + 1)(L_0 + 1) &\leq \frac{2}{c_1 c_4} \cdot \frac{1}{\log V_{n-1}^*} \cdot \frac{U e_p f_p \log p}{q^n D} \\ &\leq \frac{1}{16 q} \cdot \frac{U}{q^{n-1} c_1} \leq \frac{U}{48 q^{n-1} c_1}. \end{aligned}$$

Now (3.27) follows from the above two inequalities.

So far we have established the inequalities (3.12)–(3.27). Now we introduce more notation. For  $(J, \lambda_{-1}, \dots, \lambda_n, \tau_0, \dots, \tau_{n-1}) \in N^{2n+3}$  set

$$(3.54) \quad A_J(z, \tau) = \Delta(q^{-J} z + \lambda_{-1}; L_{-1} + 1, \lambda_0 + 1, \tau_0) \prod_{j=1}^{n-1} \Delta(b_n \lambda_j - b_j \lambda_n; \tau_j),$$

where  $\Delta(z; k)$  and  $\Delta(z; k, l, m)$  are defined by (2.11) and (2.12). In the sequel of this chapter, we abbreviate  $(\lambda_{-1}, \dots, \lambda_n)$  as  $\lambda$ ,  $(\tau_0, \dots, \tau_{n-1})$  as  $\tau$  and write  $|\tau| = \tau_0 + \dots + \tau_{n-1}$ . Using a remark from Mignotte and Waldschmidt [24],

§ 4.2, we can fix a basis  $\xi_1, \dots, \xi_D$  of  $K = Q(\alpha_1, \dots, \alpha_n)$  over  $Q$  of the shape

$$(3.55) \quad \xi_d = \alpha_1^{k_{1d}} \dots \alpha_n^{k_{nd}}$$

with

$$(k_{1d}, \dots, k_{nd}) \in N^n \quad \text{and} \quad \sum_{j=1}^n k_{jd} \leq D-1 \quad (1 \leq d \leq D).$$

**3.3. Construction of the rational integers  $p_d(\lambda)$ .** We recall that  $r_1, \dots, r_n$  are the rational integers introduced in the beginning of this chapter,  $G = p^{f_p} - 1$ ,  $X_0$  is defined in (3.11).

LEMMA 3.1. For  $d = 1, \dots, D$  and  $\lambda = (\lambda_{-1}, \dots, \lambda_n)$  in the range (3.56)  $0 \leq \lambda_j \leq L_j$  ( $-1 \leq j \leq n$ ),  $r_1 \lambda_1 + \dots + r_n \lambda_n \equiv 0 \pmod{G}$  there exist rational integers  $p_d(\lambda)$  with

$$0 < \max_{d, \lambda} |p_d(\lambda)| \leq X_0^{1/(c_0 - 1)}$$

such that

$$(3.57) \quad \sum_{\lambda} \sum_{d=1}^D p_d(\lambda) \xi_d A_0(s, \tau) \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j s} = 0$$

for all  $(s, \tau_0, \dots, \tau_{n-1}) \in N^{n+1}$  satisfying

$$1 \leq s \leq S, \quad (s, q) = 1, \quad |\tau| \leq T,$$

where  $\sum_{\lambda}$  ranges over (3.56).

Remark. In the rest of this chapter  $s$  always denotes a rational integer and  $\tau$  a point  $(\tau_0, \dots, \tau_{n-1}) \in N^n$ . The expression “for  $(s, \tau_0, \dots, \tau_{n-1}) \in N^{n+1}$ ” will be omitted.

Proof. Write

$$\begin{aligned} P_{d, \lambda; s, \tau}(x_1, \dots, x_n) &= (v(L_{-1} + 1))^{\tau_0} A_0(s, \tau) x_1^{p^* \lambda_1 s + k_{1d}} \dots x_n^{p^* \lambda_n s + k_{nd}} \\ &= (v(L_{-1} + 1))^{\tau_0} \Delta(s + \lambda_{-1}; L_{-1} + 1, \lambda_0 + 1, \tau_0) \\ &\quad \times \prod_{j=1}^{n-1} \Delta(b_n \lambda_j - b_j \lambda_n; \tau_j) \prod_{j=1}^n x_j^{p^* \lambda_j s + k_{jd}} \end{aligned}$$

for  $d, \lambda, s, \tau$  with  $1 \leq d \leq D, \lambda$  in the range (3.56),  $1 \leq s \leq S, (s, q) = 1$  and  $|\tau| \leq T$ . By Lemmas 2.3 and 2.4 we see that each  $P_{d, \lambda; s, \tau}$  is a monomial in  $x_1, \dots, x_n$  with rational integer coefficient, whose absolute value is at most

$$\begin{aligned} &3^{(L_{-1} + 1) \tau_0} e^{T - \tau_0} \left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T - \tau_0}\right)^{T - \tau_0} \left(2e\left(2 + \frac{S}{L_{-1} + 1}\right)\right)^{(L_{-1} + 1)(L_0 + 1)} \\ &\leq 3^{(L_{-1} + 1) T} \left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right)^T \left(2e\left(2 + \frac{S}{L_{-1} + 1}\right)\right)^{(L_{-1} + 1)(L_0 + 1)} \end{aligned}$$

Further

$$\deg_{x_j} P_{d,\lambda;s,\tau} \leq p^* SL_j + D \quad (1 \leq j \leq n).$$

On noting that

$$\zeta^{r_1\lambda_1s + \dots + r_n\lambda_ns} = \zeta^{(r_1\lambda_1 + \dots + r_n\lambda_n)s} = 1$$

for  $\lambda_1, \dots, \lambda_n$  satisfying the congruence in (3.56), we see that (3.57) is equivalent to

$$(3.57) \quad \sum_{\lambda} \sum_d P_{d,\lambda;s,\tau}(\alpha_1, \dots, \alpha_n) p_d(\lambda) = 0, \quad 1 \leq s \leq S, \quad (s, q) = 1, \quad |\tau| \leq T.$$

In (3.57) there are  $\left(1 - \frac{1}{q}\right) S \binom{T+n}{n}$  equations and at least

$$\begin{aligned} D(L_{-1} + 1)(L_0 + 1) \prod_{j=1}^n \left[ \frac{L_j + 1}{G} \right] \cdot G^{n-1} \text{ g.c.d.}(r_1, \dots, r_n, G) \\ \geq \frac{1}{G} D(L_{-1} + 1)(L_0 + 1) \prod_{j=1}^n (L_j + 1 - G) \end{aligned}$$

unknowns  $p_d(\lambda)$ . By (3.12), we can apply Lemma 2.2 to  $\alpha_1, \dots, \alpha_n$ , the field  $K = Q(\alpha_1, \dots, \alpha_n)$  and the polynomials  $P_{d,\lambda;s,\tau}$ . Then the lemma follows at once.

**3.4. The main inductive argument.** For rational integers  $r^{(J)}, L_j^{(J)}$  ( $-1 \leq j \leq n$ ) and  $p_d^{(J)}(\lambda) = p_d^{(J)}(\lambda_{-1}, \dots, \lambda_n)$ , which will be constructed in the following “main inductive argument”, set

$$(3.58) \quad \varphi_J(z, \tau) = \sum_{\lambda}^D \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d A_J(z, \tau) \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j z},$$

where  $\sum_{\lambda}^{(J)}$  is taken over the range of  $\lambda = (\lambda_{-1}, \dots, \lambda_n)$ :

$$(3.59) \quad 0 \leq \lambda_j \leq L_j^{(J)} \quad (-1 \leq j \leq n), \quad r_1 \lambda_1 + \dots + r_n \lambda_n \equiv r^{(J)} \pmod{G}.$$

Note that, by (3.1), the  $p$ -adic functions

$$(\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j z} = \exp(\lambda_j z \log(\alpha_j^{p^*} \zeta^{r_j})) \quad (1 \leq j \leq n)$$

are normal.

THE MAIN INDUCTIVE ARGUMENT. Suppose that there are algebraic numbers  $\alpha_1, \dots, \alpha_n$  and rational integers  $b_1, \dots, b_n$  satisfying (0.5)–(0.8), such that

$$(3.60) \quad \text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) \geq U.$$

$$0 \leq J \leq \left[ \frac{\log L_n}{\log q} \right] + 1,$$

there exist rational integers  $r^{(J)}, L_j^{(J)}$  ( $-1 \leq j \leq n$ ) with

$$0 \leq r^{(J)} < G, \quad \text{g.c.d.}(r_1, \dots, r_n, G) | r^{(J)},$$

$$L_j^{(J)} = L_{-1}, \quad L_0^{(J)} = L_0, \quad 0 \leq L_j^{(J)} \leq q^{-J} L_j \quad (1 \leq j \leq n),$$

and rational integers  $p_d^{(J)}(\lambda)$  for  $d = 1, \dots, D$  and  $\lambda$  in the range (3.59), not all zero, with absolute values not exceeding  $X_0^{1/(c_0-1)}$ , such that

$$\varphi_J(s, \tau) = 0 \quad \text{for } 1 \leq s \leq q^J S, \quad (s, q) = 1, \quad |\tau| \leq q^{-J} T.$$

The main inductive argument will be proved by an induction on  $J$ . On taking  $r^{(0)} = 0, L_j^{(0)} = L_j$  ( $-1 \leq j \leq n$ ),  $p_d^{(0)}(\lambda) = p_d(\lambda)$ , which are constructed in Lemma 3.1, we see, by Lemma 3.1, that the case  $J = 0$  is true. In the rest of this section, we suppose the main inductive argument is valid for some  $J$  with  $0 \leq J \leq \left[ \frac{\log L_n}{\log q} \right]$ , we are going to prove it for  $J+1$ . So we always keep the hypothesis (3.60). We first prove the following Lemmas 3.2, 3.3, 3.4, then deduce from Lemma 3.4 the main inductive argument for  $J+1$ .

Let

$$\gamma_j = \lambda_j - \frac{b_j}{b_n} \lambda_n \quad (1 \leq j \leq n-1)$$

and

$$p^{(J)}(\lambda) = \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d.$$

Set

$$\begin{aligned} f_J(z, \tau) &= \sum_{\lambda}^{(J)} \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d A_J(z, \tau) \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j z} \\ &= \sum_{\lambda}^{(J)} p^{(J)}(\lambda) A_J(z, \tau) \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j z}. \end{aligned}$$

Note that, by (3.1) and (0.7), the  $p$ -adic functions

$$(\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j p^{-\theta} z} = \exp(\gamma_j p^{-\theta} z \log(\alpha_j^{p^*} \zeta^{r_j})) \quad (1 \leq j \leq n-1)$$

are normal.

LEMMA 3.2. For any  $\tau$  with  $|\tau| \leq T$  and any rational number  $y > 0$  with  $\text{ord}_p y \geq 0$ , we have

$$\text{ord}_p(\varphi_J(y, \tau) - f_J(y, \tau)) \geq U - \frac{T \log(L_{-1} + 1)}{\log p} - \text{ord}_p b_n.$$

Proof. We first show that

$$(3.61) \quad b_1 r_1 + \dots + b_n r_n \equiv 0 \pmod{G}.$$

We use the concept of congruence mod  $p$  (introduced in § 1.3) on  $O_p = \{\alpha \in K_p \mid \text{ord}_p \alpha \geq 0\}$ . Note that if  $\alpha, \beta, \gamma, \delta$  in  $O_p$  satisfy  $\alpha \equiv \beta \pmod{p}$ ,  $\gamma \equiv \delta \pmod{p}$ ,

then  $\alpha_j \equiv \beta\delta \pmod{p}$ ; and if  $\text{ord}_p \alpha = \text{ord}_p \beta = 0$ ,  $\alpha \equiv \beta \pmod{p}$ , then  $\alpha^{-1} \equiv \beta^{-1} \pmod{p}$ . Hence from the congruences

$$\alpha_j \zeta^{r'_j} \equiv 1 \pmod{p} \quad (1 \leq j \leq n)$$

(see the beginning of this chapter) and  $\text{ord}_p \alpha_j = 0$  ( $1 \leq j \leq n$ ) (see (0.5)) we get

$$\alpha_j^{b_j} \zeta^{b_j r'_j} \equiv 1 \pmod{p} \quad (1 \leq j \leq n),$$

whence

$$\zeta^{-b_j r'_j} \equiv \alpha_j^{b_j} \pmod{p} \quad (1 \leq j \leq n).$$

This together with (3.60) and the fact that  $U \geq 2$  implies

$$\zeta^{-(b_1 r'_1 + \dots + b_n r'_n)} \equiv \alpha_1^{b_1} \dots \alpha_n^{b_n} \equiv 1 \pmod{p}.$$

Since  $\zeta \in K_p$  is a primitive  $G$ th root of unity, we obtain, by Hasse [17], p. 153, 155, 220,

$$b_1 r'_1 + \dots + b_n r'_n \equiv 0 \pmod{G}.$$

On recalling  $r_j \equiv p^* r'_j \pmod{G}$ , (3.61) follows at once.

Next we show that

$$(3.62) \quad \text{ord}_p \left( \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{-\frac{b_j}{b_n} \lambda_n y} - 1 \right) \geq U - \text{ord}_p b_n.$$

By (0.7), (3.1), § 1.1 (b), we see that

$$\begin{aligned} \text{ord}_p \left( -\frac{b_j}{b_n} \lambda_n y \log(\alpha_j^{p^*} \zeta^{r_j}) \right) &\geq \text{ord}_p \log(\alpha_j^{p^*} \zeta^{r_j}) \\ &= \text{ord}_p(\alpha_j^{p^*} \zeta^{r_j} - 1) > \theta + \frac{1}{p-1}. \end{aligned}$$

From this inequality and by § 1.1 (a), (b), (d), (3.61), (3.60) and the fact that  $U \geq 16 W^* \geq 16$ , we obtain

$$\begin{aligned} \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{-\frac{b_j}{b_n} \lambda_n y} &= \prod_{j=1}^n \exp \left( -\frac{b_j}{b_n} \lambda_n y \log(\alpha_j^{p^*} \zeta^{r_j}) \right) \\ &= \exp \left( -\frac{\lambda_n}{b_n} y \sum_{j=1}^n b_j \log(\alpha_j^{p^*} \zeta^{r_j}) \right) \\ &= \exp \left( -\frac{\lambda_n}{b_n} y \sum_{j=1}^n \log(\alpha_j^{p^*} \zeta^{r_j})^{b_j} \right) \\ &= \exp \left( -\frac{\lambda_n}{b_n} y \log \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{b_j} \right) \\ &= \exp \left( -\frac{\lambda_n}{b_n} y \log(\alpha_1^{b_1} \dots \alpha_n^{b_n})^{p^*} \right) \\ &= \exp \left( -\frac{\lambda_n}{b_n} y p^* \log(\alpha_1^{b_1} \dots \alpha_n^{b_n}) \right). \end{aligned}$$

On noting that if  $\text{ord}_p b_n > 0$  then

$$U - \text{ord}_p b_n \geq U - \frac{\log B_0}{\log p} \geq U - 2W^* \geq \frac{7}{8} U > \frac{1}{p-1}$$

and using (3.60), §1.1 (b), we get

$$\begin{aligned} \text{ord}_p \left( -\frac{\lambda_n}{b_n} y p^* \log(\alpha_1^{b_1} \dots \alpha_n^{b_n}) \right) &\geq \text{ord}_p \log(\alpha_1^{b_1} \dots \alpha_n^{b_n}) - \text{ord}_p b_n \\ &= \text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) - \text{ord}_p b_n \geq U - \text{ord}_p b_n \\ &> \frac{1}{p-1}. \end{aligned}$$

Therefore by §1.1 (a)

$$\begin{aligned} \text{ord}_p \left( \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{-\frac{b_j}{b_n} \lambda_n y} - 1 \right) &= \text{ord}_p \left( \exp \left( -\frac{\lambda_n}{b_n} y p^* \log(\alpha_1^{b_1} \dots \alpha_n^{b_n}) \right) - 1 \right) \\ &= \text{ord}_p \left( -\frac{\lambda_n}{b_n} y p^* \log(\alpha_1^{b_1} \dots \alpha_n^{b_n}) \right) \\ &\geq U - \text{ord}_p b_n. \end{aligned}$$

This proves (3.62).

We assert that

$$\text{ord}_p(\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} = 0 \quad (1 \leq j \leq n),$$

for the inequality

$$\begin{aligned} \text{ord}_p(\lambda_j y \log(\alpha_j^{p^*} \zeta^{r_j})) &\geq \text{ord}_p \log(\alpha_j^{p^*} \zeta^{r_j}) = \text{ord}_p(\alpha_j^{p^*} \zeta^{r_j} - 1) \\ &> \theta + \frac{1}{p-1} \end{aligned}$$

implies

$$\begin{aligned} \text{ord}_p((\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} - 1) &= \text{ord}_p(\exp(\lambda_j y \log(\alpha_j^{p^*} \zeta^{r_j})) - 1) \\ &= \text{ord}_p(\lambda_j y \log(\alpha_j^{p^*} \zeta^{r_j})) > \theta + \frac{1}{p-1}, \end{aligned}$$

whence

$$\text{ord}_p(\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} = \min \{ \text{ord}_p 1, \text{ord}_p((\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} - 1) \} = 0.$$

$$\prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j y} - \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} = \left\{ \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} \right\} \left( \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{-\frac{b_j}{b_n} \lambda_n y} - 1 \right),$$

we obtain

$$(3.63) \quad \text{ord}_p \left\{ \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_{jp}} - \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_{jp}} \right\} \geq U - \text{ord}_p b_n.$$

Write  $y = k/h$ , where  $h > 0$ ,  $k > 0$  are coprime rational integers. Then  $\text{ord}_p h = 0$ , since  $\text{ord}_p y \geq 0$ . Note also that  $\text{ord}_p q = 0$  (see (0.1)). Now by Lemma 2.3 we have

$$(q^J h)^{2(L_{-1}+1)(L_0+1)} (v(L_{-1}+1))^T A_J(y, \tau) \in \mathbf{Z},$$

whence

$$(3.64) \quad \text{ord}_p A_J(y, \tau) \geq -T \text{ord}_p v(L_{-1}+1) \geq -T \frac{\log(L_{-1}+1)}{\log p}.$$

Obviously for any  $d$  with  $1 \leq d \leq D$  and  $\lambda$  in the range (3.59), we have, by (0.5),

$$(3.65) \quad \text{ord}_p(p_d^{(J)}(\lambda) \xi_d) \geq 0.$$

Now on noting

$$f_J(y, \tau) - \varphi_J(y, \tau) = \sum_{\lambda}^D \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d A_J(y, \tau) \left( \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_{jp}} - \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_{jp}} \right),$$

the lemma follows from (3.63)–(3.65) immediately.

LEMMA 3.3. For  $k = 0, 1, \dots, n-1$ , we have

$$(3.66) \quad \varphi_J(s, \tau) = 0$$

for  $1 \leq s \leq q^{J+k} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k}{n}\right) q^{-J} T$ .

Proof. We argue by a further induction on  $k$ . By the main inductive hypothesis for  $J$ , (3.66) with  $k = 0$  is true. We assume (3.66) is valid for some  $k$  with  $0 \leq k \leq n-1$ . We shall prove it for  $k+1$  if  $k < n-1$  and include the case  $k = n-1$  for later use. Thus, we see, by Lemma 3.2, that

$$(3.67) \quad \text{ord}_p f_J(s, \tau) \geq U - T \frac{\log(L_{-1}+1)}{\log p} - \text{ord}_p b_n$$

for  $1 \leq s \leq q^{J+k} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k}{n}\right) q^{-J} T$ .

Note that, by (3.1) and (0.7), the  $p$ -adic function

$$\prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_{jp} - \theta_z}$$

is normal. Further by (2.15) and  $\text{ord}_p q = 0$  we see that

$$p^{(L_{-1}+1)(L_0+1)\theta} ((L_{-1}+1)!)^{L_0+1} A_J(p^{-\theta} z, \tau)$$

is a normal function, whence so is

$$p^{(L_{-1}+1)(L_0+1)(\theta + \frac{1}{p-1})} A_J(p^{-\theta} z, \tau).$$

Thus by the definition of  $f_J(z, \tau)$ ,

$$(3.68) \quad F_J(z, \tau) := p^{(L_{-1}+1)(L_0+1)(\theta + \frac{1}{p-1})} f_J(p^{-\theta} z, \tau)$$

for

$$|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$$

are normal functions. We now apply Lemma 1.4 to each function  $F_J(z, \tau)$  in (3.68), taking

$$(3.69) \quad R = q^{J+k} S, \quad M = \left[ \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T \right] + 1.$$

Note that by (3.68)

$$(3.70) \quad \frac{1}{m! dz^m} F_J(sp^\theta, \tau) = p^{(L_{-1}+1)(L_0+1)(\theta + \frac{1}{p-1}) - m\theta} \frac{1}{m! dz^m} f_J(s, \tau).$$

It is also easy to verify that

$$(3.71) \quad \begin{aligned} \frac{1}{\mu_0! dz^{\mu_0}} \Delta(q^{-J} z + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) \\ = q^{-J\mu_0} \left( \frac{\tau_0 + \mu_0}{\mu_0} \right) \Delta(q^{-J} z + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0 + \mu_0). \end{aligned}$$

Further we note that for any  $t, m \in N$ ,  $\Delta(x; t)x^m$  is an integral valued Polynomial of degree  $t+m$ , whence, by Lemma 2.6, there are  $a_l^{(l,m)} \in \mathbf{Z}$  ( $l = 0, 1, \dots, t+m$ ), such that

$$(3.72) \quad \Delta(x; t)x^m = \sum_{l=0}^{l+m} a_l^{(l,m)} \Delta(x; l).$$

We abbreviate  $(\mu_0, \dots, \mu_{n-1}) \in N^n$  to  $\mu$  and write  $|\mu|$  for  $\mu_0 + \dots + \mu_{n-1}$ , and recall

$$p^{(J)}(\lambda) = \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d, \quad \gamma_j = \lambda_j - \frac{b_j}{b_n} \lambda_n.$$

Now by (3.71), (3.72) we obtain

$$\begin{aligned}
 (3.73) \quad & \frac{1}{m!} \frac{d^m}{dz^m} f_J(z, \tau) \\
 &= \sum_{|\mu|=m} \sum_{\lambda}^{(J)} p^{(J)}(\lambda) \left\{ \frac{1}{\mu_0!} \frac{d^{\mu_0}}{dz^{\mu_0}} \Delta(q^{-J}z + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) \right\} \\
 &\quad \times \prod_{j=1}^{n-1} \Delta(b_n \gamma_j; \tau_j) \prod_{j=1}^{n-1} \frac{1}{\mu_j!} \frac{d^{\mu_j}}{dz^{\mu_j}} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j z} \\
 &= \sum_{|\mu|=m} q^{-J\mu_0} \left( \frac{\tau_0 + \mu_0}{\mu_0} \right) b_n^{-(\mu_1 + \dots + \mu_{n-1})} \prod_{j=1}^{n-1} \frac{(\log(\alpha_j^{p^*} \zeta^{r_j}))^{\mu_j}}{\mu_j!} \\
 &\quad \times \sum_{\lambda}^{(J)} p^{(J)}(\lambda) \Delta(q^{-J}z + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0 + \mu_0) \\
 &\quad \times \left\{ \prod_{j=1}^{n-1} (\Delta(b_n \gamma_j; \tau_j) (b_n \gamma_j)^{\mu_j}) \right\} \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j z} \\
 &= \sum_{|\mu|=m} q^{-J\mu_0} \left( \frac{\tau_0 + \mu_0}{\mu_0} \right) b_n^{-(m-\mu_0)} \left\{ \prod_{j=1}^{n-1} \frac{(\log(\alpha_j^{p^*} \zeta^{r_j}))^{\mu_j}}{\mu_j!} \right\} \\
 &\quad \times \sum_{\sigma_1=0}^{\tau_1+\mu_1} \dots \sum_{\sigma_{n-1}=0}^{\tau_{n-1}+\mu_{n-1}} \left\{ \prod_{j=1}^{n-1} a_{\sigma_j}^{(\tau_j, \mu_j)} \right\} f_J(z, \tau_0 + \mu_0, \sigma_1, \dots, \sigma_{n-1}).
 \end{aligned}$$

By (3.1) and §1.1 (b),

$$\text{ord}_p \prod_{j=1}^{n-1} \frac{(\log(\alpha_j^{p^*} \zeta^{r_j}))^{\mu_j}}{\mu_j!} \geq \sum_{j=1}^{n-1} \left\{ \mu_j \left( \theta + \frac{1}{p-1} \right) - \frac{\mu_j}{p-1} \right\} \geq \theta(\mu_1 + \dots + \mu_{n-1}) \geq 0.$$

For

$$|\tau| \leq \left( 1 - \left( 1 - \frac{1}{q} \right) \frac{k+1}{n} \right) q^{-J} T, \quad |\mu| \leq m \leq M-1 = \left[ \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-J} T \right]$$

and

$$(\sigma_1, \dots, \sigma_{n-1}) \in N^{n-1} \quad \text{with } \sigma_j \leq \tau_j + \mu_j \quad (1 \leq j \leq n-1),$$

we have

$$\tau_0 + \mu_0 + \sigma_1 + \dots + \sigma_{n-1} \leq \sum_{j=0}^{n-1} (\tau_j + \mu_j) = |\tau| + |\mu| \leq \left( 1 - \left( 1 - \frac{1}{q} \right) \frac{k}{n} \right) q^{-J} T,$$

$$\text{ord}_p f_J(s, \tau_0 + \mu_0, \sigma_1, \dots, \sigma_{n-1}) \geq U - \frac{T \log(L_{-1}+1)}{\log p} - \text{ord}_p b_n$$

for all  $f_J(z, \tau_0 + \mu_0, \sigma_1, \dots, \sigma_{n-1})$  appearing in (3.73) and  $1 \leq s \leq q^{J+k}S$ ,  $(s, q) = 1$ . On combining the above observations, (3.73) yields

$$\text{ord}_p \left( \frac{1}{m!} \frac{d^m}{dz^m} f_J(s, \tau) \right) \geq U - \frac{T \log(L_{-1}+1)}{\log p} - \left( \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-J} T + 1 \right) \text{ord}_p b_n$$

for

$$\begin{aligned}
 0 \leq m \leq M-1, \quad 1 \leq s \leq q^{J+k}S = R, \quad (s, q) = 1, \\
 |\tau| \leq \left( 1 - \left( 1 - \frac{1}{q} \right) \frac{k+1}{n} \right) q^{-J} T.
 \end{aligned}$$

This together with (3.70), (3.22), (3.23) implies

$$\begin{aligned}
 (3.74) \quad & \min_{\substack{1 \leq s \leq R, (s,q)=1 \\ 0 \leq i \leq M-1}} \left\{ \text{ord}_p \left( \frac{1}{t!} \frac{d^i}{dz^i} F_J(sp^\theta, \tau) \right) + t\theta \right\} \\
 &\geq U + (L_{-1}+1)(L_0+1) \left( \theta + \frac{1}{p-1} \right) - \frac{T \log(L_{-1}+1)}{\log p} \\
 &\quad - \left( \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-J} T + 1 \right) \text{ord}_p b_n \\
 &\geq U - \left\{ 1 + \frac{1}{h_8} + \frac{n \log(h_0+1)}{h_0} \right\} \frac{2 + \frac{1}{p-1}}{nq^n} \cdot \frac{1}{c_1 c_3} U
 \end{aligned}$$

for

$$|\tau| \leq \left( 1 - \left( 1 - \frac{1}{q} \right) \frac{k+1}{n} \right) q^{-J} T,$$

where

$$R = q^{J+k}S, \quad M = \left[ \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-J} T \right] + 1$$

(see (3.69)).

On the other hand, by (3.24), (3.25), we see that

$$\begin{aligned}
 (3.75) \quad & \left( 1 - \frac{1}{q} \right) R M \theta + M \text{ord}_p R! + (M-1) \frac{\log R}{\log p} \\
 &\leq \left( \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-J} T + 1 \right) q^{J+k}S \left( \left( 1 - \frac{1}{q} \right) \theta + \frac{1}{p-1} \right) + \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-J} T \frac{\log(q^{J+k}S)}{\log p} \\
 &\leq \left( 1 + \frac{1}{h_8} \right) \left( 2 + \frac{1}{p-1} \right) \frac{1}{c_1} U + \left( 1 + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q} \right) \frac{2 + \frac{1}{p-1}}{nq^n} \cdot \frac{1}{c_1 c_3} U.
 \end{aligned}$$

Now we see from (3.74), (3.75), (3.7) that each  $F_J(z, \tau)$  in (3.68) satisfies the condition (1.8) with  $R, M$  given by (3.69). Thus by Lemma 1.4 and (3.68) we obtain

$$\begin{aligned} \text{ord}_p f_J\left(\frac{s}{q}, \tau\right) &\geq \text{ord}_p F_J\left(\frac{s}{q} p^\theta, \tau\right) - (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right) \\ &\geq \left(1 - \frac{1}{q}\right) R M \theta - (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right) \\ &> \left(1 - \frac{1}{q}\right)^2 \frac{1}{n} q^k S T \theta - (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right) \end{aligned}$$

for  $s \in \mathbf{Z}$ ,  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$ .

By the second inequality in (3.74), we have

$$\begin{aligned} U - \frac{T \log(L_{-1}+1)}{\log p} - \text{ord}_p b_n + (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right) \\ \geq U - \left\{1 + \frac{1}{h_8} + \frac{n \log(h_0+1)}{h_0}\right\} \frac{2 + \frac{1}{p-1}}{n q^n} \cdot \frac{1}{c_1 c_3} U. \end{aligned}$$

The right-hand side of the above inequality is, by (3.7), at least the right-hand side of (3.75). Thus by Lemma 3.2 and the fact that  $\text{ord}_p q = 0$ , by the above observation and by (3.75), we get for  $s \geq 1$ 

$$\begin{aligned} \text{ord}_p \left( \varphi_J\left(\frac{s}{q}, \tau\right) - f_J\left(\frac{s}{q}, \tau\right) \right) &\geq U - \frac{T \log(L_{-1}+1)}{\log p} - \text{ord}_p b_n \\ &> \left(1 - \frac{1}{q}\right) R M \theta - (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right) \\ &> \left(1 - \frac{1}{q}\right)^2 \frac{1}{n} q^k S T \theta - (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right). \end{aligned}$$

Hence

$$\begin{aligned} (3.76) \quad \text{ord}_p \varphi_J\left(\frac{s}{q}, \tau\right) &\geq \min\left(\text{ord}_p f_J\left(\frac{s}{q}, \tau\right), \text{ord}_p \left(\varphi_J\left(\frac{s}{q}, \tau\right) - f_J\left(\frac{s}{q}, \tau\right)\right)\right) \\ &> \left(1 - \frac{1}{q}\right)^2 \frac{1}{n} q^k S T \theta - (L_{-1}+1)(L_0+1)\left(\theta + \frac{1}{p-1}\right) \\ &> \frac{U}{c_1} q^{k+1-n} \left\{ \left(1 - \frac{1}{q}\right)^2 \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \right. \\ &\quad \left. - \frac{1}{q^{k+1}} \left(1 + \frac{1}{h_4}\right) \left(1 + \frac{1}{p-1}\right) \frac{1}{c_4} \right\} \end{aligned}$$

for  $s \geq 1$ ,  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$ , where the third inequality follows from (3.13) and (3.17). From now on we assume that  $0 \leq k \leq n-2$ .

$$\begin{aligned} \text{On the other hand, by (3.59), we see that for } 1 \leq s \leq q^{J+k+1} S, (s, q) = 1, \\ |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T, \\ \zeta^{-r(J)s} q^{J \cdot 2(L_{-1}+1)(L_0+1)} (v(L_{-1}+1))^{r_0} \varphi_J(s, \tau) \\ = \sum_{\lambda}^{(J)} \sum_{d=1}^D p_d^{(J)}(\lambda) q^{2J(L_{-1}+1)(L_0+1)} (v(L_{-1}+1))^{r_0} \Delta(q^{-J} s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) \\ \times \left\{ \prod_{j=1}^{n-1} \Delta(b_n \lambda_j - b_j \lambda_n; \tau_j) \right\} \prod_{j=1}^n \alpha_j^{p^{\lambda_j} \lambda_j s + k_j d}, \end{aligned}$$

which is the value at the point  $(\alpha_1, \dots, \alpha_n)$  of a polynomial, say,  $Q_{J;s,r}(x_1, \dots, x_n)$  in  $\mathbf{Z}[x_1, \dots, x_n]$  of degree at most

$$p^{\lambda_j} L_j^{(J)} q^{J+k+1} S + D \leq p^{\lambda_j} q^{k+1} S L_j + D$$

in  $x_j$  ( $1 \leq j \leq n$ ). Note that by the main inductive hypothesis for  $J$  and Lemmas 2.3, 2.4, for  $1 \leq d \leq D$ ,  $\lambda$  satisfying (3.59),  $1 \leq s \leq q^{J+k+1} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$ , we have

$$\begin{aligned} |p_d^{(J)}(\lambda)| &\leq X_0^{1/(c_0-1)}, \\ q^{2J(L_{-1}+1)(L_0+1)} &\leq L_n^{2(L_{-1}+1)(L_0+1)}, \end{aligned}$$

$$\begin{aligned} |\Delta(q^{-J} s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0)| &\leq \left(2e\left(2 + \frac{q^{k+1} S}{L_{-1}+1}\right)\right)^{(L_{-1}+1)(L_0+1)} \\ &\leq \left(2e\left(2 + \frac{S}{L_{-1}+1}\right)\right)^{q^{k+1}(L_{-1}+1)(L_0+1)}, \end{aligned}$$

$$\begin{aligned} (v(L_{-1}+1))^{r_0} \prod_{j=1}^{n-1} |\Delta(b_n \lambda_j - b_j \lambda_n; \tau_j)| &\leq 3^{(L_{-1}+1)r_0} e^{T - r_0} \left(1 + \frac{(n-1)(B_n L_j^{(J)} + B' L_n^{(J)})}{q^{-J} T}\right)^T \\ &\leq 3^{(L_{-1}+1)T} \left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right)^T, \end{aligned}$$

where  $L_j^{(J)} = \max_{1 \leq j < n} L_j^{(J)}$ . So the polynomial  $Q_{J;s,r}(x_1, \dots, x_n)$  has its length at most

$$\begin{aligned} \left(D \prod_{j=-1}^n (L_j+1)\right) X_0^{1/(c_0-1)} L_n^{2(L_{-1}+1)(L_0+1)} \left(2e\left(2 + \frac{S}{L_{-1}+1}\right)\right)^{q^{k+1}(L_{-1}+1)(L_0+1)} \\ \times 3^{(L_{-1}+1)T} \left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right)^T. \end{aligned}$$

Now assume there exist  $s, \tau$  with

$$1 \leq s \leq q^{J+k+1}S, \quad (s, q) = 1, \quad |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right)\frac{k+1}{n}\right)q^{-J}T$$

such that

$$\varphi_J(s, \tau) \neq 0,$$

and we proceed to deduce a contradiction. By Lemma 2.1 and the definition of  $X_0$  (see (3.11)), and by (3.14)–(3.16), (3.18)–(3.21), the assumption  $\varphi_J(s, \tau) \neq 0$  implies that

$$\begin{aligned} & \text{ord}_p \varphi_J(s, \tau) \\ & \leq \text{ord}_p(\zeta^{-r(J)s} q^{2J(L_{-1}+1)(L_0+1)} (v(L_{-1}+1))^{r_0} \varphi_J(s, \tau)) \\ & \leq \frac{D}{e_p f_p \log p} \left\{ \log(D \prod_{j=-1}^n (L_j+1)) \right. \\ & \quad + \frac{1}{c_0-1} \log X_0 + \log 3 \cdot T(L_{-1}+1) + T \log\left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right) \\ & \quad \left. + 2(L_{-1}+1)(L_0+1) \log L_n + q^{k+1}(L_{-1}+1)(L_0+1) \log\left(2e\left(2 + \frac{S}{L_{-1}+1}\right)\right) \right. \\ & \quad \left. + p^* q^{k+1} S \sum_{j=1}^n L_j V_j + nD \max_{1 \leq j \leq n} V_j \right\} \\ & \leq q^{k+1-n} \frac{q^n D}{e_p f_p \log p} \left\{ \frac{1}{q} \left(1 + \frac{1}{c_0-1}\right) (\log(D \prod_{j=-1}^n (L_j+1)) + nD \max_{1 \leq j \leq n} V_j) \right. \\ & \quad + \left(1 + \frac{1}{q(c_0-1)}\right) p^* S \sum_{j=1}^n L_j V_j + \frac{1}{q} \left(1 + \frac{1}{c_0-1}\right) \log 3 \cdot T(L_{-1}+1) \\ & \quad + \frac{1}{q} \left(1 + \frac{1}{c_0-1}\right) T \log\left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right) \\ & \quad + \left(1 + \frac{1}{q(c_0-1)}\right) (L_{-1}+1)(L_0+1) \log\left(2e\left(2 + \frac{S}{L_{-1}+1}\right)\right) \\ & \quad \left. + \frac{1}{q} \cdot 2(L_{-1}+1)(L_0+1) \log L_n \right\} \\ & \leq \frac{U}{c_1} q^{k+1-n} \left\{ \left(\frac{1}{h_6} + \frac{1}{h_7}\right) \left(1 + \frac{1}{c_0-1}\right) c_1 + \left(1 + \frac{1}{c_0-1}\right) \frac{1}{c_2} \right. \\ & \quad + \left(1 + \left(1 + \frac{1}{h_0}\right) \log 3\right) \left(\frac{1}{q} + \frac{1}{c_0-1}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_3} \right. \\ & \quad \left. + \left(1 + \frac{1}{h_4}\right) \left(1 + \frac{1}{c_0-1}\right) \frac{1}{n} \frac{1}{c_4} + \frac{1}{q} \left(1 + \frac{1}{h_4}\right) \left(4 + \frac{1}{2^{10} n q} + \frac{2 \log h_5}{h_0}\right) \frac{1}{c_4} \right\}. \end{aligned}$$

This together with (3.6) implies

$$\begin{aligned} (3.77) \quad \text{ord}_p \varphi_J(s, \tau) & \leq \frac{U}{c_1} q^{k+1-n} \left\{ \left(1 - \frac{1}{q}\right)^2 \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \right. \\ & \quad - \left(1 + \frac{1}{h_4}\right) \left(1 + \frac{1}{p-1}\right) \frac{1}{q^n} \frac{1}{c_4} \\ & \quad \left. - \left(1 - \frac{1}{q}\right) \left(1 + \frac{1}{h_4}\right) \left(4 + \frac{1}{2^{10} n q} + \frac{2 \log h_5}{h_0}\right) \frac{1}{c_4} \right\}. \end{aligned}$$

On noting that

$$\begin{aligned} & \left(1 + \frac{1}{p-1}\right) \frac{1}{q^n} + \left(1 - \frac{1}{q}\right) \left(4 + \frac{1}{2^{10} n q} + \frac{2 \log h_5}{h_0}\right) \\ & > \left(1 + \frac{1}{p-1}\right) \frac{1}{q^n} + 4 \left(1 - \frac{1}{q}\right) > \left(1 + \frac{1}{p-1}\right) \frac{1}{q} \geq \left(1 + \frac{1}{p-1}\right) \frac{1}{q^{k+1}}. \end{aligned}$$

(3.77) yields

$$\begin{aligned} & \text{ord}_p \varphi_J(s, \tau) \\ & < \frac{U}{c_1} q^{k+1-n} \left\{ \left(1 - \frac{1}{q}\right)^2 \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) - \frac{1}{q^{k+1}} \left(1 + \frac{1}{h_4}\right) \left(1 + \frac{1}{p-1}\right) \frac{1}{c_4} \right\}. \end{aligned}$$

contradicting (3.76). This contradiction proves

$$\varphi_J(s, \tau) = 0$$

for

$$1 \leq s \leq q^{J+k+1}S, \quad (s, q) = 1, \quad |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right)\frac{k+1}{n}\right)q^{-J}T.$$

Thus the proof of the lemma is complete.

LEMMA 3.4.

$$\varphi_J\left(\frac{s}{q}, \tau\right) = 0$$

$$1 \leq s \leq q^{J+1}S, \quad (s, q) = 1, \quad |\tau| \leq q^{-(J+1)}T.$$

Proof. We recall that (3.76) holds for  $k = n-1$ . This is

$$(3.78) \quad \text{ord}_p \varphi_J \left( \frac{s}{q}, \tau \right) > \left( 1 - \frac{1}{q} \right)^2 \frac{1}{n} q^{n-1} S T \theta - (L_{-1} + 1)(L_0 + 1) \left( \theta + \frac{1}{p-1} \right) \\ > \frac{U}{c_1} \left\{ \left( 1 - \frac{1}{q} \right)^2 \left( 1 - \frac{1}{c_3 n} \right) \left( 1 - \frac{1}{h_1} \right) \right. \\ \left. - \left( 1 + \frac{1}{h_4} \right) \left( 1 + \frac{1}{p-1} \right) \frac{1}{q^n} \frac{1}{c_4} \right\}$$

for  $s \geq 1, |\tau| \leq q^{-(J+1)} T$ .

On the other hand, on noting that, by §1.1 (d) and (3.3), we have for  $(\lambda_1, \dots, \lambda_n) \in N^n$  satisfying

$$r_1 \lambda_1 + \dots + r_n \lambda_n \equiv r^{(J)} \pmod{G},$$

$$(3.79) \quad \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j s/q} = \prod_{j=1}^n ((\alpha_j^{p^*} \zeta^{r_j})^{1/q})^{\lambda_j s} \\ = \prod_{j=1}^n \{ (\alpha_j^{1/q})^{p^*} \zeta^{br_j} \}^{\lambda_j s} \\ = \{ \prod_{j=1}^n (\alpha_j^{1/q})^{p^* \lambda_j s} \} \cdot \zeta^{bs(r_1 \lambda_1 + \dots + r_n \lambda_n)} \\ = \zeta^{bsr^{(J)}} \prod_{j=1}^n (\alpha_j^{1/q})^{p^* \lambda_j s},$$

we see that for  $1 \leq s \leq q^{J+1} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq q^{-(J+1)} T$ 

$$\zeta^{-bsr^{(J)}} (q^{J+1})^{2(L_{-1}+1)(L_0+1)} (v(L_{-1}+1))^{\tau_0} \varphi_J(s/q, \tau) \\ = \sum_{\lambda}^{(J)} \sum_{d=1}^D p_d^{(J)}(\lambda) q^{2(J+1)(L_{-1}+1)(L_0+1)} \Delta(q^{-(J+1)} s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) \\ \times (v(L_{-1}+1))^{\tau_0} \prod_{j=1}^{n-1} \Delta(b_n \lambda_j - b_j \lambda_n; \tau_j) \prod_{j=1}^n (\alpha_j^{1/q})^{p^* \lambda_j s + qk_j d}$$

is the value at the point  $(\alpha_1^{1/q}, \dots, \alpha_n^{1/q})$  of a polynomial, say,  $Q_{J;s,r}^*(x_1, \dots, x_n)$  in  $\mathbb{Z}[x_1, \dots, x_n]$  of degree at most

$$p^* q^{J+1} S L_j^{(J)} + qD \leq p^* q S L_j + qD$$

in  $x_j$  ( $1 \leq j \leq n$ ). By the main inductive hypothesis for  $J$ , Lemmas 2.3, 2.4 we have for  $1 \leq s \leq q^{J+1} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq q^{-(J+1)} T$ ,  $1 \leq d \leq D$ ,  $\lambda$  in the

range (3.59),

$$|p_d^{(J)}(\lambda)| \leq X_0^{1/(c_0-1)}, \\ q^{2(J+1)(L_{-1}+1)(L_0+1)} \leq (qL_n)^{2(L_{-1}+1)(L_0+1)}, \\ |\Delta(q^{-(J+1)} s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0)| \leq \left( 2e \left( 2 + \frac{S}{L_{-1}+1} \right) \right)^{(L_{-1}+1)(L_0+1)}, \\ (v(L_{-1}+1))^{\tau_0} \prod_{j=1}^{n-1} |\Delta(b_n \lambda_j - b_j \lambda_n; \tau_j)| \\ \leq 3^{(L_{-1}+1)\tau_0} e^{\frac{1}{q}T - \tau_0} \left( 1 + \frac{(n-1)(B_n L_j^{(J)} + B' L_n^{(J)})}{q^{-(J+1)} T} \right)^{q^{-(J+1)}T} \\ \leq 3^{\frac{1}{q}T(L_{-1}+1)} \left( 1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T} \right)^{\frac{1}{q}T}.$$

So the polynomial  $Q_{J;s,r}^*(x_1, \dots, x_n)$  has length not exceeding

$$\{D \prod_{j=-1}^n (L_j+1)\} X_0^{1/(c_0-1)} 3^{\frac{1}{q}T(L_{-1}+1)} \left( 1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T} \right)^{\frac{1}{q}T} \\ \times \left( 2e \left( 2 + \frac{S}{L_{-1}+1} \right) \right)^{(L_{-1}+1)(L_0+1)} (qL_n)^{2(L_{-1}+1)(L_0+1)}.$$

Now we assume that there exist  $s, \tau$  satisfying

$$1 \leq s \leq q^{J+1} S, \quad (s, q) = 1, \quad |\tau| \leq q^{-(J+1)} T$$

such that

$$\varphi_J(s/q, \tau) \neq 0,$$

and we proceed to deduce a contradiction. In Lemma 2.1, let  $E = K(\alpha_1^{1/q}, \dots, \alpha_n^{1/q})$ ,  $\mathfrak{P}$  be a prime ideal of  $O_E$  lying above  $\mathfrak{p}$ . Thus

$$[E:Q] = [E:K][K:Q] = q^n D$$

(see (0.6)) and

$$e_{\mathfrak{P}} \geq e_{\mathfrak{p}}, \quad f_{\mathfrak{P}} \geq f_{\mathfrak{p}}.$$

Note that  $h(\alpha_j^{1/q}) = \frac{1}{q} h(\alpha_j)$ . Then by Lemma 2.1 and the definition of  $X_0$  (see (3.11)), and by (3.14)–(3.16), (3.18)–(3.21), (3.6), we see that

$$\varphi_J \left( \frac{s}{q}, \tau \right) \neq 0 \quad \text{with } 1 \leq s \leq q^{J+1} S, \quad (s, q) = 1, \quad |\tau| \leq q^{-(J+1)} T$$

implies

$$\begin{aligned}
 & \text{ord}_p \varphi_J \left( \frac{s}{q}, \tau \right) \\
 & \leq \text{ord}_p \left\{ \zeta^{-bsr^{(J)}} q^{2(J+1)(L_{-1}+1)(L_0+1)} (v(L_{-1}+1))^{\tau_0} \varphi_J \left( \frac{s}{q}, \tau \right) \right\} \\
 & \leq \frac{q^n D}{e_p f_p \log p} \left\{ \log(D \prod_{j=-1}^n (L_j+1)) + \frac{1}{c_0-1} \log X_0 + p^x S \sum_{j=1}^n L_j V_j + nD \max_{1 \leq j \leq n} V_j \right. \\
 & \quad \left. + (\log 3) \frac{1}{q} T (L_{-1}+1) + \frac{1}{q} T \log \left( 1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T} \right) \right. \\
 & \quad \left. + (L_{-1}+1)(L_0+1) \log \left( 2e \left( 2 + \frac{S}{L_{-1}+1} \right) \right) + 2(L_{-1}+1)(L_0+1) \log(qL_n) \right\} \\
 & \leq \frac{U}{c_1} \left\{ \left( \frac{1}{h_6} + \frac{1}{h_7} \right) \left( 1 + \frac{1}{c_0-1} \right) c_1 + \left( 1 + \frac{1}{c_0-1} \right) \frac{1}{c_2} \right. \\
 & \quad \left. + \left( 1 + \left( 1 + \frac{1}{h_0} \right) \log 3 \right) \left( \frac{1}{q} + \frac{1}{c_0-1} \right) \left( 2 + \frac{1}{p-1} \right) \frac{1}{c_3} \right. \\
 & \quad \left. + \left( 1 + \frac{1}{h_4} \right) \left( 4 + \frac{1}{2^{10} n q} + \frac{2 \log h_5}{h_0} + \frac{1}{n} \left( 1 + \frac{1}{c_0-1} \right) \right) \frac{1}{c_4} \right\} \\
 & \leq \frac{U}{c_1} \left\{ \left( 1 - \frac{1}{q} \right)^2 \left( 1 - \frac{1}{c_3 n} \right) \left( 1 - \frac{1}{h_1} \right) - \left( 1 + \frac{1}{h_4} \right) \left( 1 + \frac{1}{p-1} \right) \frac{1}{q^n} \frac{1}{c_4} \right\},
 \end{aligned}$$

a contradiction to (3.78). This contradiction proves

$$\varphi_J \left( \frac{s}{q}, \tau \right) = 0 \quad \text{for } 1 \leq s \leq q^{J+1} S, \quad (s, q) = 1, \quad |\tau| \leq q^{-(J+1)} T.$$

The proof of the lemma is thus complete.

**LEMMA 3.5.** *The main inductive argument is true for  $J+1$ .*

**Proof.** Similarly to (3.79) we have for  $(\mu_1, \dots, \mu_n, r) \in N^{n+1}$  satisfying  $r_1 \mu_1 + \dots + r_n \mu_n \equiv r \pmod{G}$  the equality

$$(3.80) \quad \prod_{j=1}^n (\alpha_j^{p^x} \zeta^{r_j})^{\mu_j s/q} = \zeta^{bsr} \prod_{j=1}^n (\alpha_j^{1/q})^{p^x \mu_j s}.$$

Writing

$$\mu_j = \lambda_j^* + q \lambda_j, \quad 0 \leq \lambda_j^* < q \quad (1 \leq j \leq n),$$

$$(3.81) \quad (\alpha_j^{1/q})^{p^x \mu_j s} = \alpha_j^{p^x \lambda_j s} (\alpha_j^{1/q})^{p^x \lambda_j s} \quad (1 \leq j \leq n).$$

By Lemma 3.4, (3.80), (3.81), we obtain

$$\begin{aligned}
 (3.82) \quad & \sum_{\lambda_1^*=0}^{q-1} \dots \sum_{\lambda_n^*=0}^{q-1} \prod_{j=1}^n (\alpha_j^{1/q})^{p^x \lambda_j^* s} \\
 & \times \sum_{\lambda_{-1}=0}^{L_{-1}^{(J)}} \sum_{\lambda_0=0}^{L_0^{(J)}} \sum_{\lambda_1, \dots, \lambda_n} \sum_{d=1}^D p_d^{(J)} (\lambda_{-1}, \lambda_0, \lambda_1^* + q \lambda_1, \dots, \lambda_n^* + q \lambda_n) \zeta_d \\
 & \times \Delta(q^{-(J+1)} s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) \\
 & \times \prod_{j=1}^{n-1} \Delta(q(b_n \lambda_j - b_j \lambda_n) + (b_n \lambda_j^* - b_j \lambda_n^*); \tau_j) \prod_{j=1}^n \alpha_j^{p^x \lambda_j s} = 0
 \end{aligned}$$

for  $1 \leq s \leq q^{J+1} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq q^{-(J+1)} T$ , where  $\sum_{\lambda_1, \dots, \lambda_n}$  ranges over the rational integers  $\lambda_1, \dots, \lambda_n$  satisfying

$$(3.83) \quad 0 \leq \lambda_j \leq L_j^{(J+1)} (\lambda_1^*, \dots, \lambda_n^*): = \left[ \frac{L_j^{(J)} - \lambda_j^*}{q} \right] \quad (1 \leq j \leq n)$$

and

$$(3.84) \quad \sum_{j=1}^n r_j (\lambda_j^* + q \lambda_j) \equiv r^{(J)} \pmod{G}.$$

We emphasize that, by (0.1)  $(q, G) = 1$ , hence (3.84) is equivalent to

$$(3.84)' \quad r_1 \lambda_1 + \dots + r_n \lambda_n \equiv r^{(J+1)} (\lambda_1^*, \dots, \lambda_n^*) \pmod{G},$$

where  $r^{(J+1)} (\lambda_1^*, \dots, \lambda_n^*)$  is the unique solution of the congruence

$$qx \equiv r^{(J)} - (r_1 \lambda_1^* + \dots + r_n \lambda_n^*) \pmod{G}$$

in the range  $0 \leq x < G$ . Now by the main inductive hypothesis for  $J$ , there exists a  $n$ -tuple  $\lambda_1^*, \dots, \lambda_n^*$  with  $0 \leq \lambda_j^* < q$  ( $1 \leq j \leq n$ ), such that the rational integers

$$p_d^{(J)} (\lambda_{-1}, \lambda_0, \lambda_1^* + q \lambda_1, \dots, \lambda_n^* + q \lambda_n)$$

for  $1 \leq d \leq D$ ,  $0 \leq \lambda_j \leq L_j^{(J)}$  ( $j = -1, 0$ ),  $\lambda_1, \dots, \lambda_n$  satisfying (3.83), (3.84)', are not all zero. Fix this  $n$ -tuple  $\lambda_1^*, \dots, \lambda_n^*$ , take

$$r^{(J+1)} = r^{(J+1)} (\lambda_1^*, \dots, \lambda_n^*),$$

which is obviously divisible by g.c.d.  $(r_1, \dots, r_n, G)$ , and set

$$L_j^{(J+1)} = L_j^{(J)} = L_j \quad (j = -1, 0), \quad L_j^{(J+1)} = L_j^{(J+1)} (\lambda_1^*, \dots, \lambda_n^*) \quad (1 \leq j \leq n),$$

$$p_d^{(J+1)} (\lambda_{-1}, \lambda_0, \lambda_1, \dots, \lambda_n) = p_d^{(J)} (\lambda_{-1}, \lambda_0, \lambda_1^* + q \lambda_1, \dots, \lambda_n^* + q \lambda_n)$$

for

$$\begin{aligned}
 (3.85) \quad & 1 \leq d \leq D, \quad 0 \leq \lambda_j \leq L_j^{(J+1)} \quad (-1 \leq j \leq n), \\
 & r_1 \lambda_1 + \dots + r_n \lambda_n \equiv r^{(J+1)} \pmod{G}.
 \end{aligned}$$

By the condition (0.6) and the fact that  $(p^*s, q) = 1$ , we obtain from (3.82) that

$$(3.86) \quad \sum_{\lambda}^{(J+1)} \sum_{d=1}^p p_d^{(J+1)}(\lambda) \xi_d \Delta(q^{-(J+1)}s + \lambda_{-1}; L_{-1} + 1, \lambda_0 + 1, \tau_0) \\ \times \prod_{j=1}^{n-1} \Delta(q(b_n \lambda_j - b_j \lambda_n) + (b_n \lambda_j^* - b_j \lambda_n^*); \tau_j) \cdot \prod_{j=1}^n \alpha_j^{p^* \lambda_j s} = 0$$

for  $1 \leq s \leq q^{J+1}S$ ,  $(s, q) = 1$ ,  $|\tau| \leq q^{-(J+1)}T$ , where  $\sum_{\lambda}^{(J+1)}$  denotes the summation over the  $\lambda$ 's in (3.85). By Lemma 2.6 for each  $j$  with  $1 \leq j \leq n-1$  and  $0 \leq k \leq \tau_j$ 

$$\Delta(q(b_n \lambda_j - b_j \lambda_n) + (b_n \lambda_j^* - b_j \lambda_n^*); k)$$

is a linear combination of the  $k+1$  numbers

$$\Delta(b_n \lambda_j - b_j \lambda_n; t), \quad t = 0, 1, \dots, k,$$

with coefficients independent of  $\lambda_1, \dots, \lambda_n$ , where the coefficient of  $\Delta(b_n \lambda_j - b_j \lambda_n; k)$  is non-zero. Hence for each  $j$  with  $1 \leq j \leq n-1$ ,  $\Delta(b_n \lambda_j - b_j \lambda_n; \tau_j)$  is a linear combination of the  $\tau_j + 1$  numbers

$$\Delta(q(b_n \lambda_j - b_j \lambda_n) + (b_n \lambda_j^* - b_j \lambda_n^*); k), \quad k = 0, 1, \dots, \tau_j,$$

with coefficients independent of  $\lambda_1, \dots, \lambda_n$ . By this observation we see that (3.86) implies

$$\zeta^{-sp^{(J+1)}} \varphi_{J+1}(s, \tau) = 0$$

for

$$1 \leq s \leq q^{J+1}S, \quad (s, q) = 1, \quad |\tau| \leq q^{-(J+1)}T.$$

This completes the proof of the lemma.

Thus we have established the main inductive argument for  $J = 0, 1, \dots$ ,  $\dots$ ,  $\left[ \frac{\log L_n}{\log q} \right] + 1$ .

We should like to make some remarks on van der Poorten [26]. Recall that

$$g_p = \left[ \frac{1}{2} + \frac{e_p}{p-1} \right], \quad G_p = N p^{g_p} \cdot (Np - 1)$$

and let  $\zeta'$  be a  $G_p$ -th primitive root of unity in  $C_p$ . It is asserted in [26], p. 35 that for  $\alpha \in K$  with  $\text{ord}_p \alpha = 0$  there is an integer  $r$ ,  $0 \leq r < G_p$  such that

$$(3.87) \quad \text{ord}_p(\alpha \zeta'' - 1) \geq g_p + 1.$$

Note that this is false. A simple counter-example is the following. Take  $K = Q$ ,  $p = 3Z$ , then  $e_p = g_p = 1$ ,  $G_p = 6$ . Let  $\zeta'$  be a 6-th primitive root of unity. Take  $\alpha = 2/5$ , then  $\text{ord}_p \alpha = 0$  and it is readily verified that

$$\text{ord}_p(\alpha \zeta'' - 1) \leq 1 < g_p + 1 \quad \text{for } r = 0, 1, \dots, G_p - 1.$$

We should also point out that the assertion (3.87) does hold for the special case where  $g_p = 0$ , by virtue of our Lemma 1.3; but even in this special case, there are still some inaccuracies in [26]. For instance, in the proof of Lemma 7 in [26], pp. 46, 47, which corresponds to our Lemma 3.5, the author of [26] does not put an additional restriction on  $q$  that

$$(3.88) \quad (q, G_p) = 1,$$

which seems to be essential to make his proof work. On the other hand, if one does assume (3.88), then by Hasse [17], p. 220,  $K_p$ , whence  $K$ , does not contain the  $q$ th primitive roots of unity, and we cannot understand the arguments related to Kummer theory in Section 5 of [26], pp. 49–51. The same remark extends to the proofs of Theorems 2, 3, 4 of [26].

**3.5. The completion of the proof of Proposition 1.** We suppose that Proposition 1 is false, that is, there exist algebraic numbers  $\alpha_1, \dots, \alpha_n$  and rational integers  $b_1, \dots, b_n$  satisfying (0.5)–(0.8) such that

$$\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) \geq U,$$

then we proceed to deduce a contradiction. By the main inductive argument for

$$J = J_0 = \left[ \frac{\log L_n}{\log q} \right] + 1,$$

we have

$$(3.89) \quad \varphi_{J_0}(s, \tau) = 0 \quad \text{for } 1 \leq s \leq q^{J_0}S, \quad (s, q) = 1, \quad |\tau| \leq q^{-J_0}T.$$

Since  $0 \leq L_n^{(J_0)} \leq q^{-J_0}L_n$ , we see that  $L_n^{(J_0)} = 0$ . Further if  $\tau = (\tau_0, \dots, \tau_{n-1})$  satisfies

$$0 \leq \tau_0 \leq \frac{1}{2}q^{-J_0}T, \quad 0 \leq \tau_j \leq L_j^{(J_0)} \quad (1 \leq j \leq n-1),$$

then we see, by (3.26), that

$$|\tau| = \tau_0 + \dots + \tau_{n-1} \leq \frac{1}{2}q^{-J_0}T + L_1^{(J_0)} + \dots + L_{n-1}^{(J_0)} \\ \leq \frac{1}{2}q^{-J_0}T + q^{-J_0}(L_1 + \dots + L_{n-1}) \leq q^{-J_0}T.$$

By these observations, (3.89) implies (writing again  $p^{(J_0)}(\lambda) = \sum_{d=1}^p p_d^{(J_0)}(\lambda) \xi_d$ )

$$(3.90) \quad \sum_{\lambda_{n-1}=0}^{L_{n-1}^{(J_0)}} \left\{ \sum_{\lambda_{-1}=0}^{L_{-1}^{(J_0)}} \dots \sum_{\lambda_{n-2}=0}^{L_{n-2}^{(J_0)}} p^{(J_0)}(\lambda_{-1}, \dots, \lambda_{n-1}, 0) \Delta(q^{-J_0}s + \lambda_{-1}; L_{-1} + 1, \lambda_0 + 1, \tau_0) \right. \\ \times \left. \left( \prod_{j=1}^{n-2} \Delta(b_n \lambda_j; \tau_j) \cdot \prod_{j=1}^{n-1} (\alpha_j^{p^* \zeta' \tau_j} \lambda_j^{ss}) \right) \Delta(b_n \lambda_{n-1}; \tau_{n-1}) = 0 \right.$$

for  $1 \leq s \leq q^{J_0}S$ ,  $(s, q) = 1$ ,  $0 \leq \tau_0 \leq \frac{1}{2}q^{-J_0}T$ ,  $0 \leq \tau_j \leq L_j^{J_0}$  ( $1 \leq j \leq n-1$ ), where we have set

$$p^{(J_0)}(\lambda_{-1}, \dots, \lambda_{n-1}, 0) = 0$$

for  $\lambda_{-1}, \dots, \lambda_{n-1}$  satisfying

$$0 \leq \lambda_j \leq L_j^{J_0} \quad (-1 \leq j \leq n-1) \quad \text{and} \quad r_1 \lambda_1 + \dots + r_{n-1} \lambda_{n-1} \not\equiv r^{(J_0)} \pmod{G}.$$

By Lemma 2.5 we have

$$\det(\Delta(b_n \lambda_{n-1}; \tau_{n-1}))_{0 \leq \lambda_{n-1}, \tau_{n-1} \leq L_{n-1}^{(J_0)}} \neq 0.$$

So (3.90) implies that for each  $\lambda_{n-1}$  with  $0 \leq \lambda_{n-1} \leq L_{n-1}^{J_0}$ 

$$\sum_{\lambda_{n-2}=0}^{L_{n-2}^{(J_0)}} \left\{ \sum_{\lambda_{-1}=0}^{L_{-1}^{(J_0)}} \dots \sum_{\lambda_{n-3}=0}^{L_{n-3}^{(J_0)}} p^{(J_0)}(\lambda_{-1}, \dots, \lambda_{n-1}, 0) \Delta(q^{-J_0}s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) \times \left( \prod_{j=1}^{n-3} \Delta(b_n \lambda_j; \tau_j) \right) \prod_{j=1}^{n-2} (\alpha_j^{p^*} \zeta^{r_j} \lambda_j^{s_j}) \Delta(b_n \lambda_{n-2}; \tau_{n-2}) = 0$$

for  $1 \leq s \leq q^{J_0}S$ ,  $(s, q) = 1$ ,  $0 \leq \tau_0 \leq \frac{1}{2}q^{-J_0}T$ ,  $0 \leq \tau_j \leq L_j^{J_0}$  ( $1 \leq j \leq n-2$ ). On repeating this argument  $n-1$  times and noting

$$L_j^{J_0} = L_j \quad (j = -1, 0),$$

we obtain

$$\sum_{\lambda_{-1}=0}^{L_{-1}} \sum_{\lambda_0=0}^{L_0} p^{(J_0)}(\lambda_{-1}, \lambda_0, \lambda_1, \dots, \lambda_{n-1}, 0) \Delta(q^{-J_0}s + \lambda_{-1}; L_{-1}+1, \lambda_0+1, \tau_0) = 0$$

for

$$0 \leq \lambda_j \leq L_j^{J_0} \quad (1 \leq j \leq n-1)$$

and

$$1 \leq s \leq q^{J_0}S, \quad (s, q) = 1, \quad 0 \leq \tau_0 \leq \frac{1}{2}q^{-J_0}T.$$

This implies that each polynomial

$$(3.91) \quad Q_{\lambda_1, \dots, \lambda_{n-1}}(x) = \sum_{\lambda_{-1}=0}^{L_{-1}} \sum_{\lambda_0=0}^{L_0} p^{(J_0)}(\lambda_{-1}, \lambda_0, \lambda_1, \dots, \lambda_{n-1}, 0) \Delta(x + \lambda_{-1}; L_{-1}+1, \lambda_0+1, 0)$$

with  $0 \leq \lambda_j \leq L_j^{J_0}$  ( $1 \leq j \leq n-1$ ) has at least

$$\left(1 - \frac{1}{q}\right) q^{J_0} S \left( \left[ \frac{1}{2}q^{-J_0}T \right] + 1 \right) > \frac{1}{2} \left(1 - \frac{1}{q}\right) ST > \frac{1}{4}ST$$

zeros. But (3.27) yields

$$\frac{1}{4}ST > (L_{-1}+1)(L_0+1) \geq \deg Q_{\lambda_1, \dots, \lambda_{n-1}}(x).$$

$$(3.92) \quad Q_{\lambda_1, \dots, \lambda_{n-1}}(x) = 0 \quad \text{for } 0 \leq \lambda_j \leq L_j^{J_0} \quad (1 \leq j \leq n-1).$$

According to Lemma 2.3, the polynomials

$$\begin{aligned} \Delta(x + \lambda_{-1}; L_{-1}+1, \lambda_0+1, 0) &= (\Delta(x + \lambda_{-1}; L_{-1}+1))^{\lambda_0+1}, \\ 0 &\leq \lambda_{-1} \leq L_{-1}, \quad 0 \leq \lambda_0 \leq L_0 \end{aligned}$$

are linearly independent. Thus (3.91) and (3.92) imply

$$p^{(J_0)}(\lambda_{-1}, \lambda_0, \lambda_1, \dots, \lambda_{n-1}, 0) = 0 \quad \text{for } 0 \leq \lambda_j \leq L_j^{J_0} \quad (-1 \leq j \leq n-1),$$

that is,

$$p_d^{(J_0)}(\lambda_{-1}, \dots, \lambda_{n-1}, 0) = 0 \quad \text{for } 1 \leq d \leq D, \quad 0 \leq \lambda_j \leq L_j^{J_0} \quad (-1 \leq j \leq n-1),$$

contradicting the construction in the main inductive argument. This contradiction proves Proposition 1.

### Chapter 4. A proposition towards the proof of Theorem 2

In this chapter we prove a proposition towards the proof of Theorem 2. The proof goes along the same line as in Chapter 3. Since we do not introduce the polynomials  $\Delta(x; k, l, m)$  in our auxiliary functions, we have some simplification. We use the notations introduced for Theorem 2 and those introduced at the beginning of Chapter 3.

#### 4.1. Statement of the proposition. We define

$$h_j = h_j(n, q; c_0, c_2) \quad (0 \leq j \leq 5), \quad h_6 = h_6(n, q; c_0, c_2, c_3),$$

$$\varepsilon_j = \varepsilon_j(n, q; c_0, c_2) \quad (j = 1, 2)$$

by the following 9 formulas, which will be referred as (4.1):

$$h_0 = n \log(2^{11} nq),$$

$$h_1 = 16c_0(2c_2q)^n(q-1) \frac{n^{2n+2}}{n!} h_0,$$

$$h_2 = 16c_0(2c_2q)^{n-1}(q-1) \frac{n^{2n}}{n!}, \quad 1 + \varepsilon_1 = \left(1 - \frac{1}{h_2}\right)^{-n},$$

$$(4.1) \quad h_3 = \frac{h_1 - 1}{(n-1)^2}, \quad 1 + \varepsilon_2 = e^{h_3^{-1}},$$

$$h_4 = \frac{2^5 h_1}{n},$$

$$h_5^{-1} = \frac{1.02 \times 10^{-10}}{h_0 h_1} + \frac{n \log(2^5 h_0 h_1)}{2^5 h_0 h_1},$$

$$h_6 = c_2 n(q-1) \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right).$$

In this chapter we suppose  $c_0, c_1, c_2, c_3$  to be real numbers satisfying the following conditions (4.2), (4.3), (4.4):

$$(4.2) \quad 2 \leq c_0 \leq 2^4, \quad 2 \leq c_1 \leq 7/2, \quad c_2 \geq 5/2, \quad 2^4 \leq c_3 \leq 2^8;$$

$$(4.3) \quad \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \left(1 - \frac{1}{q}\right)^2 \geq \left(\frac{1}{h_4} + \frac{1}{h_5}\right) \left(1 + \frac{1}{c_0 - 1}\right) c_1 + \left(1 + \frac{1}{c_0 - 1}\right) \frac{1}{c_2} + \left(\frac{1}{q} + \frac{1}{c_0 - 1}\right) \left(1 + \frac{1}{h_0}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_3};$$

$$(4.4) \quad c_1 \geq \left(1 + \frac{1}{h_6}\right) \left(2 + \frac{1}{p-1}\right) + \left\{2 + \frac{1}{h_6} + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q}\right\} \cdot \frac{2 + \frac{1}{p-1}}{n q^n} \cdot \frac{1}{c_3}.$$

The existence of such real numbers  $c_0, c_1, c_2, c_3$  will be proved in Chapter 5. Let

$$(4.5) \quad W^* = \max(W, n \log(2^{11} n q D)),$$

where  $W$  is a real number satisfying (0.9), and let  $U$  be a real number satisfying

$$(4.6) \quad U = (1 + \varepsilon_1)(1 + \varepsilon_2) c_0 c_1 c_2^n c_3^{2n+2} \frac{n^{2n+2}}{n!} q^{2n} (q-1) \times \frac{G(2+1/(p-1))^n}{(f_p \log p)^{n+2}} D^{n+2} V_1 \dots V_n (W^*)^2.$$

**PROPOSITION 2.** Suppose that (0.5)–(0.8) hold. Then

$$\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) < U.$$

**4.2. Notations.** The following 6 formulas will be referred as (4.7).

$$Y = \frac{e_p f_p \log p}{q^n D} U,$$

$$S = q \left[ \frac{c_3 n D W^*}{f_p \log p} \right],$$

$$T = \left[ \frac{U f_p \log p}{q^n D} \cdot \frac{1}{c_1 c_3 W^* \theta} \right] = \left[ \frac{Y}{c_1 c_3 W^* e_p \theta} \right],$$

$$(4.7) \quad L_j = \left[ \frac{U e_p f_p \log p}{q^n D} \cdot \frac{1}{c_1 c_2 n p^* S V_j} \right] = \left[ \frac{Y}{c_1 c_2 n p^* S V_j} \right] \quad (1 \leq j \leq n),$$

$$L = \max_{1 \leq j < n} L_j = L_1 \text{ (see (0.2))},$$

$$X_0 = \left( D \prod_{j=1}^n (L_j + 1) \right) e^T \left( 1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T} \right)^T \times \exp \left( p^* S \sum_{j=1}^n L_j V_j + n D \max_{1 \leq j \leq n} V_j \right).$$

The following 11 inequalities (4.8)–(4.18), which can be established in almost the same way as in § 3.2, will be required later. We give only the proofs of (4.11) and (4.14), and omit the proof of the rest.

$$(4.8) \quad (L_1 + 1 - G) \dots (L_n + 1 - G) \geq c_0 G \left( 1 - \frac{1}{q} \right) S \binom{T+n-1}{n-1},$$

$$(4.9) \quad \frac{1}{n} q^{n-1} S T \theta > \left( 1 - \frac{1}{c_3 n} \right) \left( 1 - \frac{1}{h_1} \right) \frac{1}{c_1} U,$$

$$(4.10) \quad p^* S \sum_{j=1}^n L_j V_j \leq \frac{1}{c_1 c_2} Y,$$

$$(4.11) \quad T \leq \frac{1}{h_0} \left( 2 + \frac{1}{p-1} \right) \frac{1}{c_1 c_3} Y,$$

$$(4.12) \quad T \log \left( 1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T} \right) \leq \left( 2 + \frac{1}{p-1} \right) \frac{1}{c_1 c_3} Y,$$

$$(4.13) \quad n D \max_{1 \leq j \leq n} V_j \leq \frac{1}{h_4} Y,$$

$$(4.14) \quad \log(D(L_1 + 1) \dots (L_n + 1)) \leq \frac{1}{h_5} Y,$$

$$(4.15) \quad \left( \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-j} T + 1 \right) \text{ord}_p b_n \leq \left( 1 + \frac{1}{h_6} \right) \frac{2 + 1/(p-1)}{n q^n} \cdot \frac{1}{c_1 c_3} U,$$

$$(4.16) \quad \left( \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-j} T + 1 \right) q^{j+k} S \left( \frac{1}{p-1} + \left( 1 - \frac{1}{q} \right) \theta \right) \leq \left( 1 + \frac{1}{h_6} \right) \left( 2 + \frac{1}{p-1} \right) \frac{1}{c_1} U,$$

$$(4.17) \quad \left( 1 - \frac{1}{q} \right) \frac{1}{n} q^{-j} T \frac{\log(q^{j+k} S)}{\log p} \leq \left( 1 + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q} \right) \frac{2 + 1/(p-1)}{n q^n} \cdot \frac{1}{c_1 c_3} U.$$

(In (4.15)–(4.17),  $J, k$  are integers with  $0 \leq J \leq \frac{\log L_n}{\log q}$ ,  $0 \leq k \leq n-1$ .)

$$(4.18) \quad L_1 + \dots + L_{n-1} \leq T.$$

Proof of (4.11). By (4.5),  $W^* \geq n \log(2^{11} nqD) \geq h_0$ . Hence the definition of  $T$  in (4.7) and (1.7) imply

$$T \leq \frac{Y}{c_1 c_3 W^* e_p \theta} \leq \frac{1}{h_0} \left( 2 + \frac{I}{p-1} \right) \frac{1}{c_1 c_3} Y.$$

Proof of (4.14). By (0.1), (0.2), (0.9), (4.1), (4.2), (4.5)–(4.7), we have

$$q \geq 3, \quad W^* \geq h_0 \geq 2 \log(2^{11} \cdot 2 \cdot 3) \geq 18.832, \quad h_2 \geq 2^9 \cdot 15,$$

$$Y \geq 2^5 h_0 h_1 D,$$

$$\frac{Y}{c_1 c_2 n p^* S V_j} \geq h_0 h_2,$$

$$c_1 c_2 n p^* S V_j \geq c_1 c_2 n(c_3 n - 1) q W^* \geq 17513.76.$$

Thus we see that

$$\begin{aligned} \prod_{j=1}^n (L_j + 1) &\leq \prod_{j=1}^n \left( \frac{Y}{c_1 c_2 n p^* S V_j} + 1 \right) \\ &\leq \prod_{j=1}^n \left\{ \frac{Y}{c_1 c_2 n p^* S V_j} \left( 1 + \frac{1}{h_0 h_2} \right) \right\} \\ &\leq Y^n \left( \frac{1 + 6.9143 \cdot 10^{-6}}{17513.76} \right)^2 \\ &\leq 3.2603 \cdot 10^{-9} Y^n. \end{aligned}$$

So

$$\begin{aligned} \frac{\log(D \prod_{j=1}^n (L_j + 1))}{Y} &\leq \frac{1}{Y} (\log(3.2603 \cdot 10^{-9} D) + n \log Y) \\ &\leq \frac{1.02 \cdot 10^{-10}}{h_0 h_1} + \frac{n \log(2^5 h_0 h_1)}{2^5 h_0 h_1} = h_5^{-1}. \end{aligned}$$

This proves (4.14).

In the sequel we abbreviate  $(\lambda_1, \dots, \lambda_n) \in N^n$  as  $\lambda, (\tau_1, \dots, \tau_{n-1}) \in N^{n-1}$  as  $\tau$ , and write

$$\begin{aligned} |\tau| &= \tau_1 + \dots + \tau_{n-1}, \\ A(\tau) &= \prod_{j=1}^{n-1} A(b_n \lambda_j - b_j \lambda_n; \tau_j). \end{aligned}$$

### 4.3. Construction of the rational integers $p_d(\lambda)$ .

LEMMA 4.1. For  $d = 1, \dots, D$  and  $\lambda = (\lambda_1, \dots, \lambda_n)$  satisfying

$$(4.19) \quad 0 \leq \lambda_j \leq L_j \quad (1 \leq j \leq n), \quad r_1 \lambda_1 + \dots + r_n \lambda_n \equiv 0 \pmod{G}$$

there exist rational integers  $p_d(\lambda)$  with

$$0 < \max_{d, \lambda} |p_d(\lambda)| \leq X_0^{1/(c_0 - 1)}$$

such that

$$\sum_{\lambda} \sum_{d=1}^D p_d(\lambda) \xi_d A(\tau) \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j s} = 0$$

for  $1 \leq s \leq S$ ,  $(s, q) = 1, |\tau| \leq T$ , where  $\sum_{\lambda}$  denotes the summation over the range (4.19).

Proof. Similar to the proof of Lemma 3.1.

**4.4. The main inductive argument.** For rational integers  $r^{(J)}, L_j^{(J)}$  ( $1 \leq j \leq n$ ) and  $p_d^{(J)}(\lambda) = p_d^{(J)}(\lambda_1, \dots, \lambda_n)$ , which will be constructed in the following “main inductive argument”, we set

$$(4.20) \quad \varphi_J(z, \tau) = \sum_{\lambda}^{(J)} \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d A(\tau) \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j z},$$

where  $\sum_{\lambda}^{(J)}$  denotes the summation over the range of  $\lambda = (\lambda_1, \dots, \lambda_n)$ :

$$(4.21) \quad 0 \leq \lambda_j \leq L_j^{(J)} \quad (1 \leq j \leq n), \quad r_1 \lambda_1 + \dots + r_n \lambda_n \equiv r^{(J)} \pmod{G}.$$

THE MAIN INDUCTIVE ARGUMENT. Suppose that there are algebraic numbers  $\alpha_1, \dots, \alpha_n$  and rational integers  $b_1, \dots, b_n$ , satisfying (0.5)–(0.8), such that

$$(4.22) \quad \text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) \geq U.$$

Then for every rational integer  $J$  with

$$0 \leq J \leq \left[ \frac{\log L_n}{\log q} \right] + 1$$

there exist rational integers  $r^{(J)}, L_j^{(J)}$  ( $1 \leq j \leq n$ ) with

$$\begin{aligned} 0 &\leq r^{(J)} < G, \quad \text{g.c.d.} (r_1, \dots, r_n, G) | r^{(J)}, \\ 0 &\leq L_j^{(J)} \leq q^{-J} L_j \quad (1 \leq j \leq n), \end{aligned}$$

and rational integers  $p_d^{(J)}(\lambda)$  for  $d = 1, \dots, D$  and  $\lambda$  satisfying (4.21), not all zero, with absolute values not exceeding  $X_0^{1/(c_0 - 1)}$ , such that

$$\varphi_J(s, \tau) = 0 \quad \text{for } 1 \leq s \leq q^J S, \quad (s, q) = 1, \quad |\tau| \leq q^{-J} T.$$

The proof of the main inductive argument is similar to that in § 3.4. So we only give a detailed sketch. We prove it by an induction on  $J$ . On taking  $r^{(0)} = 0$ ,  $L_j^{(0)} = L_j$  ( $1 \leq j \leq n$ ),  $p_d^{(0)}(\lambda) = p_d(\lambda)$  ( $1 \leq d \leq D$ ,  $\lambda$  satisfying (4.21)), we see, by Lemma 4.1, that the case  $J = 0$  is true. In the remaining part of this section, we assume the main inductive argument is valid for some  $J$  with

$$0 \leq J \leq \left\lceil \frac{\log L_n}{\log q} \right\rceil,$$

and we shall prove it for  $J + 1$ . So we always keep the hypothesis (4.22). We first show the following Lemmas 4.2, 4.3, 4.4, then deduce the main inductive argument for  $J + 1$ .

Let

$$\gamma_j = \lambda_j - \frac{b_j}{b_n} \lambda_n \quad (1 \leq j \leq n-1)$$

and put

$$f_J(z, \tau) = \sum_{\lambda}^{(J)} \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d A(\tau) \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j z}.$$

We write  $p^{(J)}(\lambda)$  for  $\sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d$ .

LEMMA 4.2. For any  $\tau = (\tau_1, \dots, \tau_{n-1})$  with  $|\tau| \leq T$  and any  $y \in Q$ ,  $y > 0$ , with  $\text{ord}_p y \geq 0$ , we have

$$\text{ord}_p(\varphi_J(y, \tau) - f_J(y, \tau)) \geq U - \text{ord}_p b_n.$$

Proof. By the definitions of  $\varphi_J(z, \tau)$  and  $f_J(z, \tau)$ , we have

$$\varphi_J(y, \tau) - f_J(y, \tau) = \sum_{\lambda}^{(J)} p^{(J)}(\lambda) A(\tau) \left\{ \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} - \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j y} \right\}.$$

It is easy to see  $\text{ord}_p A(\tau) \geq 0$  (since  $A(\tau) \in Z$ ) and  $\text{ord}_p p^{(j)}(\lambda) \geq 0$  by (0.5). Similarly to the proof of (3.63), we can readily show that

$$\text{ord}_p \left\{ \prod_{j=1}^n (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j y} - \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j y} \right\} \geq U - \text{ord}_p b_n.$$

Now the lemma follows from the above observations at once.

LEMMA 4.3. For  $k = 0, 1, \dots, n-1$ , we have

$$(4.23) \quad \varphi_J(s, \tau) = 0$$

$$\text{for } 1 \leq s \leq q^{J+k} S, (s, q) = 1, |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k}{n}\right) q^{-J} T.$$

Proof. We argue by an induction on  $k$ . By the main inductive hypothesis for  $J$ , (4.23) with  $k = 0$  is true. Assuming (4.23) is valid for some  $k$  with

 $0 \leq k \leq n-1$ , we shall prove it for  $k+1$  if  $k < n-1$  and include the case  $k = n-1$  for later use. Thus, we see, by Lemma 4.2, that

$$(4.24) \quad \text{ord}_p f_J(s, \tau) \geq U - \text{ord}_p b_n$$

for  $1 \leq s \leq q^{J+k} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k}{n}\right) q^{-J} T$ . By (0.7), (3.1) and the remark below the proof of Lemma 1.1,

$$\prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\gamma_j p^{-\theta} z}$$

is a  $p$ -adic normal function, whence so are

$$(4.25) \quad F_J(z, \tau) = f_J(p^{-\theta} z, \tau) \quad \text{for } |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T.$$

We now apply Lemma 1.4 to each  $F_J(z, \tau)$  in (4.25), taking

$$(4.26) \quad R = q^{J+k} S, \quad M = \left[ \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T \right] + 1.$$

Similarly to the proof of Lemma 3.3, we see, by (4.24), (4.25) and (4.15), that

$$(4.27) \quad \min_{\substack{1 \leq s \leq R, (s, q) = 1 \\ 0 \leq l \leq M-1}} \left\{ \text{ord}_p \left( \frac{1}{t!} \frac{d'}{dz^l} F_J(sp^\theta, \tau) \right) + t\theta \right\} \\ \geq U - \left( \left(1 - \frac{1}{q}\right) \frac{1}{n} q^{-J} T + 1 \right) \text{ord}_p b_n \geq U - \left(1 + \frac{1}{h_6}\right) \frac{2+1/(p-1)}{nq^n} \cdot \frac{1}{c_1 c_3} U$$

for  $|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$ , where  $R, M$  are given by (4.26). On the other hand, by (4.16) and (4.17)

$$(4.28) \quad \left(1 - \frac{1}{q}\right) R M \theta + M \text{ord}_p R! + (M-1) \frac{\log R}{\log p} \\ \leq \left(1 + \frac{1}{h_6}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_1} U + \left(1 + \frac{\log h_0}{h_0} + \frac{1}{h_0} \cdot \frac{\log q}{q}\right) \frac{2+1/(p-1)}{nq^n} \cdot \frac{1}{c_1 c_3} U.$$

By (4.27), (4.28), (4.4), we see that each  $F_J(z, \tau)$  in (4.25) satisfies the condition (1.8) of Lemma 1.4 with  $R, M$  given by (4.26). So Lemma 1.4 and (4.25) imply

$$\text{ord}_p f_J\left(\frac{s}{q}, \tau\right) \geq \left(1 - \frac{1}{q}\right) R M \theta > \left(1 - \frac{1}{q}\right) \frac{2}{n} q^k S T \theta$$

$$\text{for } s \in Z, |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T.$$

By the second inequality of (4.27), we have

$$U - \text{ord}_p b_n \geq U - \left(1 + \frac{1}{h_6}\right) \frac{2 + 1/(p-1)}{nq^n} \cdot \frac{1}{c_1 c_3} U.$$

The right-hand side of the above inequality is, by (4.4), at least the right-hand side of (4.28). Thus by Lemma 4.2 and the fact that  $\text{ord}_p q = 0$ , by the above observation and by (4.28), we get for  $s \geq 1$ 

$$\text{ord}_p \left( \varphi_J \left( \frac{s}{q}, \tau \right) - f_J \left( \frac{s}{q}, \tau \right) \right) \geq U - \text{ord}_p b_n > \left(1 - \frac{1}{q}\right)^2 \frac{1}{n} q^k S T \theta.$$

Hence

$$\begin{aligned} (4.29) \quad \text{ord}_p \varphi_J \left( \frac{s}{q}, \tau \right) &\geq \min \left( \text{ord}_p f_J \left( \frac{s}{q}, \tau \right), \text{ord}_p \left( \varphi_J \left( \frac{s}{q}, \tau \right) - f_J \left( \frac{s}{q}, \tau \right) \right) \right) \\ &> \left(1 - \frac{1}{q}\right)^2 \frac{1}{n} q^k S T \theta \\ &> \frac{U}{c_1} q^{k+1-n} \left(1 - \frac{1}{q}\right)^2 \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \end{aligned}$$

for  $s \geq 1, |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$ , where the last inequality follows from (4.9). From now on we assume that  $0 \leq k \leq n-2$ .

Now assuming there exist  $s, \tau$  with

$$1 \leq s \leq q^{J+k+1} S, \quad (s, q) = 1, \quad |\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T$$

such that

$$\varphi_J(s, \tau) \neq 0,$$

we proceed to deduce a contradiction. On applying Lemma 2.1, in a way similar to that in the proof of Lemma 3.3, to the polynomial in  $\mathbf{Z}[x_1, \dots, x_n]$ , whose value at the point  $(\alpha_1, \dots, \alpha_n)$  is  $\zeta^{-r^{(J)}s} \varphi_J(s, \tau)$ , we see, by (4.10)-(4.14),  $|p_q^{(J)}(\lambda)| \leq X_0^{1/(c_0-1)}$  (from the main inductive argument for  $J$ ) and the definition of  $X_0$  in (4.7), that

$$\begin{aligned} \text{ord}_p \varphi_J(s, \tau) &= \text{ord}_p (\zeta^{-r^{(J)}s} \varphi_J(s, \tau)) \\ &\leq \frac{D}{e_p f_p \log p} \left\{ \log(D(L_1+1) \dots (L_n+1)) + \frac{1}{c_0-1} \log X_0 + T \right. \\ &\quad \left. + T \log \left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right) \right\} \end{aligned}$$

$$\begin{aligned} &+ p^{\alpha} q^{k+1} S \sum_{j=1}^n L_j V_j + nD \max_{1 \leq j \leq n} V_j \left\{ \right. \\ &\leq q^{k+1-n} \frac{q^n D}{e_p f_p \log p} \left\{ \frac{1}{q} \left(1 + \frac{1}{c_0-1}\right) (\log(D(L_1+1) \dots (L_n+1)) + nD \max_{1 \leq j \leq n} V_j) \right. \\ &\quad \left. + \left(1 + \frac{1}{q(c_0-1)}\right) p^{\alpha} S \sum_{j=1}^n L_j V_j \right. \\ &\quad \left. + \frac{1}{q} \left(1 + \frac{1}{c_0-1}\right) \left(T + T \log \left(1 + \frac{(n-1)(B_n L_1 + B' L_n)}{T}\right)\right) \right\} \\ &\leq \frac{U}{c_1} q^{k+1-n} \left\{ \left(\frac{1}{h_4} + \frac{1}{h_5}\right) \left(1 + \frac{1}{c_0-1}\right) c_1 + \left(1 + \frac{1}{c_0-1}\right) \frac{1}{c_2} \right. \\ &\quad \left. + \left(\frac{1}{q} + \frac{1}{c_0-1}\right) \left(1 + \frac{1}{h_0}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_3} \right\} \\ &\leq \frac{U}{c_1} q^{k+1-n} \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \left(1 - \frac{1}{q}\right)^2 \end{aligned}$$

(where the last inequality follows from (4.3)), contrary to (4.29). This contradiction proves

$$\varphi_J(s, \tau) = 0 \quad \text{for } 1 \leq s \leq q^{J+k+1} S, \quad (s, q) = 1,$$

$$|\tau| \leq \left(1 - \left(1 - \frac{1}{q}\right) \frac{k+1}{n}\right) q^{-J} T,$$

thereby establishes the lemma.

LEMMA 4.4.

$$\varphi_J \left( \frac{s}{q}, \tau \right) = 0$$

for  $1 \leq s \leq q^{J+1} S$ ,  $(s, q) = 1$ ,  $|\tau| \leq q^{-(J+1)} T$ .

Proof. We recall that (4.29) holds for  $k = n-1$ . This is

$$(4.30) \quad \text{ord}_p \varphi_J \left( \frac{s}{q}, \tau \right) > \frac{U}{c_1} \left(1 - \frac{1}{q}\right)^2 \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right)$$

$$1 \leq s \leq q^{J+1} S, \quad (s, q) = 1, \quad |\tau| \leq q^{-(J+1)} T$$

such that

$$\varphi_J\left(\frac{s}{q}, \tau\right) \neq 0,$$

we proceed to deduce a contradiction. On applying Lemma 2.1, in a way similar to that in the proof of Lemma 3.4, to the polynomial in  $\mathbf{Z}[x_1, \dots, x_n]$ , whose value at the point  $(\alpha_1^{1/q}, \dots, \alpha_n^{1/q})$  is  $\zeta^{-bsr^{(J)}} \varphi_J(s/q, \tau)$  (recalling that  $b$  is introduced in (3.3)) and whose degree in  $x_j$  ( $1 \leq j \leq n$ ) is at most

$$p^* L_j^{(J)} q^{j+1} S + qD \leq q(p^* S L_j + D) \quad (1 \leq j \leq n),$$

and on utilizing (4.10)–(4.14),  $|p_d^{(J)}(\lambda)| \leq X_0^{1/(c_0-1)}$  (from the main inductive argument for  $J$ ) and the definition of  $X_0$  in (4.7), we obtain

$$\begin{aligned} & \text{ord}_p \varphi_J\left(\frac{s}{q}, \tau\right) \\ & \leq \frac{q^n D}{e_p f_p \log p} \left\{ \left(1 + \frac{1}{c_0-1}\right) \left(\log(D(L_1+1) \dots (L_n+1)) + nD \max_{1 \leq j \leq n} V_j\right) \right. \\ & \quad \left. + \left(1 + \frac{1}{c_0-1}\right) p^* S \sum_{j=1}^n L_j V_j \right. \\ & \quad \left. + \left(\frac{1}{q} + \frac{1}{c_0-1}\right) \left(T + T \log\left(1 + \frac{(n-1)q(B_n L_1 + B' L_n)}{T}\right)\right) \right\} \\ & \leq \frac{U}{c_1} \left\{ \left(\frac{1}{h_4} + \frac{1}{h_5}\right) \left(1 + \frac{1}{c_0-1}\right) c_1 + \left(1 + \frac{1}{c_0-1}\right) \frac{1}{c_2} \right. \\ & \quad \left. + \left(\frac{1}{q} + \frac{1}{c_0-1}\right) \left(1 + \frac{1}{h_0}\right) \left(2 + \frac{1}{p-1}\right) \frac{1}{c_3} \right\} \\ & \leq \frac{U}{c_1} \left(1 - \frac{1}{c_3 n}\right) \left(1 - \frac{1}{h_1}\right) \left(1 - \frac{1}{q}\right)^2 \end{aligned}$$

(where the last inequality follows from (4.3)), contrary to (4.30). This contradiction proves

$$\varphi_J\left(\frac{s}{q}, \tau\right) = 0 \quad \text{for } 1 \leq s \leq q^{j+1} S, (s, q) = 1, |\tau| \leq q^{-(j+1)} T,$$

thereby establishes the lemma.

**LEMMA 4.5.** *The main inductive argument is true for  $J+1$ .*

**Proof.** Similar to the proof of Lemma 3.5.

Thus we have established the main inductive argument for  $J = 0, 1, \dots, \left\lceil \frac{\log L_n}{\log q} \right\rceil + 1$ .

**4.5. The completion of the proof of Proposition 2.** We assume that Proposition 2 is false, that is, there exist algebraic numbers  $\alpha_1, \dots, \alpha_n$  and rational integers  $b_1, \dots, b_n$  satisfying (0.5)–(0.8), such that

$$\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) \geq U,$$

and we proceed to deduce a contradiction. By the main inductive argument for

$$J = J_0 = \left\lceil \frac{\log L_n}{\log q} \right\rceil + 1,$$

we have

$$(4.31) \quad \varphi_{J_0}(s, \tau) = 0 \quad \text{for } 1 \leq s \leq q^{J_0} S, (s, q) = 1, |\tau| \leq q^{-J_0} T.$$

Since  $0 \leq L_n^{(J_0)} \leq q^{-J_0} L_n$ , we see that  $L_n^{(J_0)} = 0$ . Further if  $\tau = (\tau_1, \dots, \tau_{n-1})$  satisfies

$$0 \leq \tau_j \leq L_j^{(J_0)} \quad (1 \leq j \leq n-1),$$

then by (4.18)

$$|\tau| = \tau_1 + \dots + \tau_{n-1} \leq q^{-J_0} (L_1 + \dots + L_{n-1}) \leq q^{-J_0} T.$$

Thus (4.31) implies (writing  $p^{(J)}(\lambda) = \sum_{d=1}^D p_d^{(J)}(\lambda) \xi_d$ )

$$(4.32) \quad \sum_{\lambda_{n-1}=0}^{L_{n-1}^{(J_0)}} \left\{ \sum_{\lambda_1=0}^{L_1^{(J_0)}} \dots \sum_{\lambda_{n-2}=0}^{L_{n-2}^{(J_0)}} p^{(J)}(\lambda_1, \dots, \lambda_{n-1}, 0) \prod_{j=1}^{n-2} \Delta(b_n \lambda_j; \tau_j) \right. \\ \left. \times \prod_{j=1}^{n-1} (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j s} \right\} \Delta(b_n \lambda_{n-1}; \tau_{n-1}) = 0$$

for  $1 \leq s \leq q^{J_0} S$ ,  $(s, q) = 1$ ,  $0 \leq \tau_j \leq L_j^{(J_0)}$  ( $1 \leq j \leq n-1$ ), where we have set

$$p^{(J_0)}(\lambda_1, \dots, \lambda_{n-1}, 0) = 0$$

for  $\lambda_1, \dots, \lambda_{n-1}$  satisfying  $0 \leq \lambda_j \leq L_j^{(J_0)}$  ( $1 \leq j \leq n-1$ ) and  $r_1 \lambda_1 + \dots + r_{n-1} \lambda_{n-1} \neq r^{(J_0)} \pmod{G}$ . By Lemma 2.5 we have

$$\det(\Delta(b_n \lambda_{n-1}; \tau_{n-1}))_{0 \leq \lambda_{n-1}, \tau_{n-1} \leq L_{n-1}^{(J_0)}} \neq 0.$$

So (4.32) implies that for each  $\lambda_{n-1}$  with  $0 \leq \lambda_{n-1} \leq L_{n-1}^{(J_0)}$ 

$$\sum_{\lambda_{n-2}=0}^{L_{n-2}^{(J_0)}} \left\{ \sum_{\lambda_1=0}^{L_1^{(J_0)}} \dots \sum_{\lambda_{n-3}=0}^{L_{n-3}^{(J_0)}} p^{(J_0)}(\lambda_1, \dots, \lambda_{n-1}, 0) \prod_{j=1}^{n-3} \Delta(b_n \lambda_j; \tau_j) \right. \\ \left. \times \prod_{j=1}^{n-2} (\alpha_j^{p^*} \zeta^{r_j})^{\lambda_j s} \right\} \Delta(b_n \lambda_{n-2}; \tau_{n-2}) = 0$$

Repeating this argument  $n-1$  times, we obtain

$$p^{(j,0)}(\lambda_1, \dots, \lambda_{n-1}, 0) = 0 \quad \text{for } 0 \leq \lambda_j \leq L_j^{(j,0)} \quad (1 \leq j \leq n-1),$$

contrary to the construction in the main inductive argument. This contradiction proves Proposition 2.

**Chapter 5. Completion of the proofs of Theorems 1 and 2**

**5.1. Solving the system of inequalities (3.5)–(3.7).** We solve the system of inequalities (3.5)–(3.7) in the following cases:

- (1.a)  $p = 2, 2 \leq n \leq 7$ ;
- (1.b)  $p = 2, n \geq 8$ ;
- (2.a)  $p = 3, 2 \leq n \leq 7$ ;
- (2.b)  $p = 3, n \geq 8$ ;
- (3.a)  $p \geq 5, 2 \leq n \leq 6$ ;
- (3.b)  $p \geq 5, n = 7$ ;
- (3.c)  $p \geq 5, n \geq 8$ .

We abbreviate  $h_i(n, q; c_0, c_2)$  as  $h_i(0 \leq i \leq 7)$ ,  $h_8(n, q; c_0, c_2, c_3)$  as  $h_8$ ,  $e_i(n, q; c_0, c_2)$  as  $e_i$  ( $i = 1, 2$ ).

We first deal with the cases (1.a), (2.a), (3.a), (3.b). In these cases

$$n \geq 2, \quad q \geq 3$$

and we fix

$$c_0 = 8, \quad c_2 = 56/15.$$

Then we have the following inequalities:

$$h_0 \geq h_0(2, 3) \geq 18.832756, \quad 1/h_0 \leq 5.3099 \cdot 10^{-2}, \quad h_0(2, 3) \leq 18.832758,$$

$$\frac{\log h_0}{h_0} \leq 1.5587732 \cdot 10^{-1}, \quad \frac{\log(h_0+1)}{h_0} \leq 0.1586245,$$

$$h_1 \geq h_1(2, 3; 8, 56/15) \geq 7.74103 \cdot 10^7, \quad 1/h_1 \leq 1.291818 \cdot 10^{-8},$$

$$h_2(2, 3; 8, 56/15) \geq \frac{7}{8} \cdot 2^{15}, \quad (h_2(2, 3; 8, 56/15))^{-1} \leq 2.17983 \cdot 10^{-5},$$

$$1 + e_1 \leq 1 + e_1(2, 3; 8, 56/15) \leq (1 - 2.17983 \cdot 10^{-5})^{-2} \leq 1 + 4.35986 \cdot 10^{-5},$$

$$(h_3(2, 3; 8, 56/15))^{-1} \leq \frac{4}{7.74103 \cdot 10^7 - 1} \leq 5.167273 \cdot 10^{-8},$$

$$1 + e_2 \leq 1 + e_2(2, 3; 8, 56/15) \leq 1 + 5.167274 \cdot 10^{-8},$$

$$(1 + e_1)(1 + e_2) \leq 1 + 4.366 \cdot 10^{-5},$$

$$1/h_4 \leq (h_4(2, 3; 8, 56/15))^{-1} \leq 1.291818 \cdot 10^{-8} \cdot 19.832758 \leq 2.5620315 \cdot 10^{-7},$$

$$\log h_5 \leq \log h_5(2, 3; 8, 56/15) \leq 6.3749002,$$

$$1/h_6 \leq (h_6(2, 3; 8, 56/15))^{-1} \leq 4.03694 \cdot 10^{-10},$$

$$1/h_7 \leq (h_7(2, 3; 8, 56/15))^{-1} \leq 8.1217 \cdot 10^{-10}.$$

The above inequalities will be repeatedly used in the cases (1.a), (2.a), (3.a), (3.b).

Case (1.a):  $p = 2, 2 \leq n \leq 7$ . It is easy to verify that

$$c_0 = 8, \quad c_1 = 3.2119513, \quad c_2 = 56/15, \quad c_3 = 47.766502, \quad c_4 = 79.102681$$
satisfy the system of inequalities (3.5)–(3.7).

Case (2.a):  $p = 3, 2 \leq n \leq 7$ . By (0.1), we have  $q \geq 5$ . It is easy to verify that

$$c_0 = 8, \quad c_1 = 2.5889785, \quad c_2 = 56/15, \quad c_3 = c_4 = 32$$

satisfy the system of inequalities (3.5)–(3.7).

Case (3.a):  $p \geq 5, 2 \leq n \leq 6$ . It is easy to verify that

$$c_0 = 8, \quad c_1 = 1.0723192 \left( 2 + \frac{1}{p-1} \right), \quad c_2 = \frac{56}{15},$$

$$c_3 = 16.457689 \left( 2 + \frac{1}{p-1} \right), \quad c_4 = 77.89776$$

satisfy the system of inequalities (3.5)–(3.7).

Case (3.b):  $p \geq 5, n = 7$ . It is easy to verify that

$$c_0 = 8, \quad c_1 = 1.0192253 \left( 2 + \frac{1}{p-1} \right), \quad c_2 = \frac{56}{15},$$

$$c_3 = 16 \left( 2 + \frac{1}{p-1} \right), \quad c_4 = 69.994513$$

satisfy the system of inequalities (3.5)–(3.7).

Now we treat the cases (1.b), (2.b), (3.c). In these cases  $n \geq 8, q \geq 3$  and we fix  $c_0 = 16, c_2 = 8/3$ . Then it is easy to establish the following inequalities:

$$h_0 \geq h_0(8, 3) \geq 86.42138, \quad 1/h_0 \leq 1.157122 \cdot 10^{-2}, \quad h_0(8, 3) \leq 86.421384,$$

$$\frac{\log h_0}{h_0} \leq 5.1598793 \cdot 10^{-2}, \quad \frac{\log(h_0+1)}{h_0} \leq 5.1731917 \cdot 10^{-2},$$

$$\begin{aligned}
 h_1 &\geq h_1(8, 3; 16, 8/3) \geq 2.1226 \cdot 10^{25}, \quad 1/h_1 \leq 4.711204 \cdot 10^{-26}, \\
 h_2(8, 3; 16, 8/3) &= \frac{2^{76}}{5 \cdot 7 \cdot 9}, \quad (h_2(8, 3; 16, 8/3))^{-1} \leq 4.1689994 \cdot 10^{-21}, \\
 1 + \varepsilon_1 &\leq 1 + \varepsilon_1(8, 3; 16, 8/3) \leq (1 - 4.1689994 \cdot 10^{-21})^{-8} \leq 1 + 3.3352 \cdot 10^{-20}, \\
 (h_3(8, 3; 16, 8/3))^{-1} &\leq \frac{8^2}{2.1226 \cdot 10^{25} - 1} \leq 3.0151703 \cdot 10^{-24}, \\
 1 + \varepsilon_2 &\leq 1 + \varepsilon_2(8, 3; 16, 8/3) \leq 1 + 3.0151704 \cdot 10^{-24}, \\
 (1 + \varepsilon_1)(1 + \varepsilon_2) &\leq 1 + 4 \cdot 10^{-20}, \\
 \frac{1}{h_4} &\leq (h_4(8, 3; 16, 8/3))^{-1} \leq \frac{87.421384}{2.1226 \cdot 10^{25}} \leq 4.1185992 \cdot 10^{-24}, \\
 \log h_5 &\leq \log h_5(8, 3; 16, 8/3) \leq 6.3630211, \\
 1/h_6 &\leq (h_6(8, 3; 16, 8/3))^{-1} \leq 5.889006 \cdot 10^{-27}, \\
 1/h_7 &\leq (h_7(8, 3; 16, 8/3))^{-1} \leq 5.13132 \cdot 10^{-27}.
 \end{aligned}$$

The above inequalities will be repeatedly used in the cases (1.b), (2.b), (3.c).

Case (1.b):  $p = 2, n \geq 8$ . It is easy to verify that

$$\begin{aligned}
 c_0 &= 16, \quad c_1 = 3.0703894, \quad c_2 = 8/3, \quad c_3 = 116.51153, \quad c_4 = 192.64207 \\
 &\text{satisfy the system of the inequalities (3.5)-(3.7).}
 \end{aligned}$$

Case (2.b):  $p = 3, n \geq 8$ . By (0.1) we have  $q \geq 5$ . It is easy to verify that

$$\begin{aligned}
 c_0 &= 16, \quad c_1 = 2.52941225, \quad c_2 = 8/3, \quad c_3 = 32, \quad c_4 = 35.671814 \\
 &\text{satisfy the system of inequalities (3.5)-(3.7).}
 \end{aligned}$$

Case (3.c):  $p \geq 5, n \geq 8$ . It is easy to verify that

$$\begin{aligned}
 c_0 &= 16, \quad c_1 = 1.0234756 \left(2 + \frac{1}{p-1}\right), \quad c_2 = 8/3, \\
 c_3 &= 39.253842 \left(2 + \frac{1}{p-1}\right), \quad c_4 = 192.63692
 \end{aligned}$$

satisfy the system of inequalities (3.5)-(3.7).

On summing up all the cases (1.a)-(3.c) and applying Proposition 1, we obtain the following

PROPOSITION 3. Let

$$\varepsilon = \varepsilon(n) = \begin{cases} 4.366 \cdot 10^{-5}, & 2 \leq n \leq 7, \\ 4 \cdot 10^{-20}, & n \geq 8 \end{cases}$$

| Case    |                   | $c_0$ | $c_1$      | $c_2$         | $c_3$     | $c_4$     |
|---------|-------------------|-------|------------|---------------|-----------|-----------|
| $p = 2$ | $2 \leq n \leq 7$ | 8     | 3.2119513  | $\frac{7}{8}$ | 47.766502 | 79.102681 |
|         | $n \geq 8$        | 16    | 3.0703894  | $\frac{8}{8}$ | 116.51153 | 192.64207 |
| $p = 3$ | $2 \leq n \leq 7$ | 8     | 2.5889785  | $\frac{7}{8}$ | 32        | 32        |
|         | $n \geq 8$        | 16    | 2.52941225 | $\frac{8}{8}$ | 32        | 35.671814 |

| Case       |                   | $c_0$ | $c_1 \left(2 + \frac{1}{p-1}\right)$ | $c_2$         | $c_3 \left(2 + \frac{1}{p-1}\right)$ | $c_4$     |
|------------|-------------------|-------|--------------------------------------|---------------|--------------------------------------|-----------|
| $p \geq 5$ | $2 \leq n \leq 6$ | 8     | 1.0723192                            | $\frac{7}{8}$ | 16.457689                            | 77.89776  |
|            | $n = 7$           | 8     | 1.0192253                            | $\frac{7}{8}$ | 16                                   | 69.994513 |
|            | $n \geq 8$        | 16    | 1.0234756                            | $\frac{8}{8}$ | 39.253842                            | 192.63692 |

Let

$$U = (1 + \varepsilon)c_0c_1c_2c_3c_4 \frac{n^{2n+1}}{n!} q^{2n} (q-1) \frac{G(2+1/(p-1))^n}{e_p(f_p \log p)^{n+2}} D^{n+2} V_1 \dots V_n W^* \log V_{n-1}^*.$$

Suppose that (0.5)-(0.8) hold. Then

$$\text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) < U.$$

5.2. Solving the system of inequalities (4.2)-(4.4). We solve the system of inequalities (4.2)-(4.4) in the following cases:

- (1.a)  $p = 2, 2 \leq n \leq 7,$
- (1.b)  $p = 2, n \geq 8,$
- (2.a)  $p = 3, 2 \leq n \leq 7,$
- (2.b)  $p = 3, n \geq 8,$
- (3.a)  $p \geq 5, 2 \leq n \leq 7,$
- (3.b)  $p \geq 5, n \geq 8.$

We abbreviate  $h_i(n, q; c_0, c_2)$  ( $0 \leq i \leq 5$ ) as  $h_i, h_6(n, q; c_0, c_2, c_3)$  as  $h_6, \varepsilon_i(n, q; c_0, c_2)$  ( $i = 1, 2$ ) as  $\varepsilon_i$ .

We first deal with the cases (1.a), (2.a), (3.a). In these cases  $n \geq 2, q \geq 3$  and we fix  $c_0 = 16, c_2 = 8/3$ . Then we have the following inequalities

$$\begin{aligned}
 h_0 &\geq h_0(2, 3) \geq 18.832756, \quad \frac{1}{h_0} \leq 5.3099 \cdot 10^{-2}, \quad \frac{\log h_0}{h_0} \leq 1.5587732 \cdot 10^{-1}, \\
 h_1 &\geq h_1(2, 3; 16, 8/3) \geq 78990303, \quad 1/h_1 \leq 1.26598 \cdot 10^{-8}, \\
 (h_2(2, 3; 16, 8/3))^{-1} &= 2^{-16} \leq 1.52588 \cdot 10^{-5},
 \end{aligned}$$

$$\begin{aligned}
 1 + \varepsilon_1 &\leq 1 + \varepsilon_1(2, 3; 16, 8/3) \leq 1 + 3.05192 \cdot 10^{-5}, \\
 (h_3(2, 3; 16, 8/3))^{-1} &\leq 1.26598 \cdot 10^{-8}, \\
 1 + \varepsilon_2 &\leq 1 + \varepsilon_2(2, 3; 16, 8/3) \leq 1 + 1.266 \cdot 10^{-8}, \\
 (1 + \varepsilon_1)(1 + \varepsilon_2) &\leq 1 + 3.0532 \cdot 10^{-5}, \\
 1/h_4 &\leq (h_4(2, 3; 16, 8/3))^{-1} \leq 7.91238 \cdot 10^{-10}, \\
 1/h_5 &\leq (h_5(2, 3; 16, 8/3))^{-1} \leq 1.03297 \cdot 10^{-9}.
 \end{aligned}$$

The above inequalities will be repeatedly used in the cases (1.a), (2.a), (3.a).

Case (1.a):  $p = 2, 2 \leq n \leq 7$ . It is easy to verify that

$$c_0 = 16, \quad c_1 = 3.2968387, \quad c_2 = 8/3, \quad c_3 = 33.433683$$

satisfy the system of inequalities (4.2)–(4.4).

Case (2.a):  $p = 3, 2 \leq n \leq 7$ . By (0.1) we have  $q \geq 5$ . It is easy to verify that

$$c_0 = 16, \quad c_1 = 2.62791175, \quad c_2 = 8/3, \quad c_3 = 16$$

satisfy the system of inequalities (4.2)–(4.4).

Case (3.a):  $p \geq 5, 2 \leq n \leq 7$ . It is easy to verify that

$$c_0 = 16, \quad c_1 = 1.1010155 \left(2 + \frac{1}{p-1}\right), \quad c_2 = 8/3, \quad c_3 = 11.977897 \left(2 + \frac{1}{p-1}\right)$$

satisfy the system of inequalities (4.2)–(4.4).

Remark. Note that the inequalities for  $h_0, \dots, h_5, h_6, \varepsilon_1, \varepsilon_2$  we used in the cases (1.a), (2.a), (3.a) depend on the fact that  $n \geq 2$ , but not on  $n \leq 7$ . Hence the solutions  $c_0, c_1, c_2, c_3$  of the system of inequalities (4.2)–(4.4), which we obtained in the cases (1.a), (2.a), (3.a), are also the solutions of the system (4.2)–(4.4) for the cases (1.b), (2.b), (3.b).

Now we treat the cases (1.b), (2.b), (3.b). In these cases  $n \geq 8, q \geq 3$  and we fix  $c_0 = 16, c_2 = 5/2$ . Then we have the following inequalities

$$\begin{aligned}
 h_0 &\geq h_0(8, 3) \geq 86.42138, \quad 1/h_0 \leq 1.157122 \cdot 10^{-2}, \\
 \frac{\log h_0}{h_0} &\leq 5.1598793 \cdot 10^{-2}, \\
 h_1 &\geq h_1(8, 3; 16, 5/2) \geq 5.06661 \cdot 10^{25}, \quad 1/h_1 \leq 1.974 \cdot 10^{-26}, \\
 h_2(8, 3; 16, 5/2) &\geq 6.1068935 \cdot 10^{20}, \quad (h_2(8, 3; 16, 5/2))^{-1} \leq 1.637494 \cdot 10^{-21}, \\
 1 + \varepsilon_1 &\leq 1 + \varepsilon_1(8, 3; 16, 5/2) \leq 1 + 1.31 \cdot 10^{-20},
 \end{aligned}$$

$$\begin{aligned}
 h_3(8, 3; 16, 5/2) &\geq \frac{1}{49} \cdot 5.0666 \cdot 10^{25}, \quad (h_3(8, 3; 16, 5/2))^{-1} \leq 9.67112 \cdot 10^{-25}, \\
 1 + \varepsilon_2 &\leq 1 + \varepsilon_2(8, 3; 16, 5/2) \leq 1 + 9.68 \cdot 10^{-25}, \\
 (1 + \varepsilon_1)(1 + \varepsilon_2) &\leq 1 + 1.4 \cdot 10^{-20}, \\
 1/h_4 &\leq (h_4(8, 3; 16, 5/2))^{-1} \leq 4.935 \cdot 10^{-27}, \\
 1/h_5 &\leq (h_5(8, 3; 16, 5/2))^{-1} \leq 3.835 \cdot 10^{-27}.
 \end{aligned}$$

The above inequalities will be repeatedly used in the cases (1.b), (2.b), (3.b).

Case (1.b):  $p = 2, n \geq 8$ . It is easy to verify that

$$c_0 = 16, \quad c_1 = 3.0751334, \quad c_2 = 5/2, \quad c_3 = 71.406058$$

satisfy the system of inequalities (4.2)–(4.4).

Case (2.b):  $p = 3, n \geq 8$ . By (0.1) we have  $q \geq 5$ . It is easy to verify that

$$c_0 = 16, \quad c_1 = 2.5314965, \quad c_2 = 5/2, \quad c_3 = 16$$

satisfy the system of inequalities (4.2)–(4.4).

Case (3.b):  $p \geq 5, n \geq 8$ . It is easy to verify that

$$c_0 = 16, \quad c_1 = 1.0250654 \left(2 + \frac{1}{p-1}\right), \quad c_2 = 5/2, \quad c_3 = 24.322856 \left(2 + \frac{1}{p-1}\right)$$

satisfy the system of inequalities (4.2)–(4.4).

On summing up all the cases (1.a)–(3.b) and the remark at the end of the discussion of the case (3.a), and applying Proposition 2, we obtain the following

PROPOSITION 4. (i) *Let*

$$\varepsilon = \varepsilon(n) = \begin{cases} 1 + 3.0532 \cdot 10^{-5}, & 2 \leq n \leq 7, \\ 1 + 1.4 \cdot 10^{-20}, & n \geq 8 \end{cases}$$

and  $c_0, c_1, c_2, c_3$  be positive numbers given by the following two tables:

| Case    |                   | $c_0$ | $c_1$      | $c_2$         | $c_3$     |
|---------|-------------------|-------|------------|---------------|-----------|
| $p = 2$ | $2 \leq n \leq 7$ | 16    | 3.2968387  | $\frac{1}{8}$ | 33.433683 |
|         | $n \geq 8$        | 16    | 3.0751334  | $\frac{1}{2}$ | 71.406058 |
| $p = 3$ | $2 \leq n \leq 7$ | 16    | 2.62791175 | $\frac{1}{8}$ | 16        |
|         | $n \geq 8$        | 16    | 2.5314965  | $\frac{1}{2}$ | 16        |

| Case       |                   | $c_0$ | $c_1 \left( 2 + \frac{1}{p-1} \right)$ | $c_2$         | $c_3 \left( 2 + \frac{1}{p-1} \right)$ |
|------------|-------------------|-------|----------------------------------------|---------------|----------------------------------------|
| $p \geq 5$ | $2 \leq n \leq 7$ | 16    | 1.1010155                              | $\frac{8}{3}$ | 11.977897                              |
|            | $n \geq 8$        | 16    | 1.0250654                              | $\frac{4}{3}$ | 24.322856                              |

Let

$$(5.1) \quad U = (1+\varepsilon)c_0 c_1 c_2^2 c_3^2 \frac{n^{2n+2}}{n!} q^{2n} (q-1) \frac{G(2+1/(p-1))^n}{(f_p \log p)^{n+2}} D^{n+2} V_1 \dots V_n(W^*)^2.$$

Suppose that (0.5)–(0.8) hold. Then

$$(5.2) \quad \text{ord}_p(\alpha_1^{b_1} \dots \alpha_n^{b_n} - 1) < U.$$

(ii) Suppose that (0.5)–(0.8) hold. If in (5.1),  $\varepsilon, c_0, c_1, c_2, c_3$  take the values (given in the above two tables) for the cases  $p = 2, 2 \leq n \leq 7$ ;  $p = 3, 2 \leq n \leq 7$ ;  $p \geq 5, 2 \leq n \leq 7$ , respectively, then (5.2) holds also for the cases  $p = 2, n \geq 8$ ;  $p = 3, n \geq 8$ ;  $p \geq 5, n \geq 8$ , respectively.

**5.3. Estimates for  $\log V_{n-1}^*$  and  $W^*$ .**

LEMMA 5.1. Let

$$v_2 = 5.2336533, \quad v_3 = 3.81275, \quad v_4 = 3.2814667, \quad v_5 = 2.9909667,$$

$$v_6 = 2.8030858, \quad v_7 = 2.66939, \quad v_n = 2.5681639 \quad (n \geq 8);$$

$$w_2 = 3.7909562, \quad w_3 = 3.2245056, \quad w_4 = 2.9347108, \quad w_5 = 2.7523294,$$

$$w_6 = 2.6242173, \quad w_7 = 2.5278708, \quad w_n = 2.4519668 \quad (n \geq 8).$$

Then for  $n \geq 2$  we have

$$(5.3) \quad \log V_{n-1}^* \leq v_n n \log(nq) \cdot \left( \log(4DV_{n-1}^+) + \frac{f_p \log p}{8n} \right),$$

$$W^* \leq w(n) n \log(nq) \cdot \left( \frac{W}{6n} + \log(4D) \right),$$

where

$$(5.4) \quad w(n) = \frac{\log(2^{11} \cdot 3n)}{\log 4 \cdot \log(3n)}$$

$$(5.5) \quad W^* \leq w_n n \log(nq) \cdot \left( \frac{W}{6n} + \log(4D) \right).$$

Proof. Note that by  $q \geq 3$  we have

$$(5.6) \quad \begin{aligned} \log(2^{11} n q^{\frac{n+1}{n-1}} D^{\frac{n}{n-1}} V_{n-1}^+) &= \log(2^9 n q^{\frac{n+1}{n-1}}) + \log(4D^{\frac{n}{n-1}} V_{n-1}^+) \\ &= \frac{n+1}{n-1} \log(2^{\frac{9(n-1)}{n+1}} n^{-\frac{2}{n+1}} nq) + \frac{n}{n-1} \log((4V_{n-1}^+)^{-\frac{1}{n}} 4DV_{n-1}^+) \\ &\leq \log(nq) \cdot \log(4DV_{n-1}^+) \\ &\quad \times \left\{ \frac{n+1}{n-1} \left( \frac{\log(2^{\frac{9(n-1)}{n+1}} n^{-\frac{2}{n+1}})}{\log 4 \cdot \log(nq)} + \frac{1}{\log 4} \right) + \frac{n}{n-1} \cdot \frac{1}{\log(nq)} \right\} \\ &\leq \log(nq) \cdot \log(4DV_{n-1}^+) \frac{\log(2^{9(n-1)} n^{-2}) + (n+1) \log(3n) + n \log 4}{\log 4 \cdot (n-1) \log(3n)} \\ &= \log(nq) \cdot \log(4DV_{n-1}^+) \\ &\quad \times \frac{(n-1) \log n + \log(2^{9(n-1)}) + (n+1) \log 3 + n \log 4}{\log 4 \cdot (n-1) \log(3n)} \\ &= \log(nq) \cdot \log(4DV_{n-1}^+) v(n) \text{ (say).} \end{aligned}$$

It is easy to verify that  $v(n)$  decreases monotonically and by a direct computation we see that

$$(5.7) \quad v(n) \leq v_n \quad (n \geq 2).$$

Now by the definition of  $V_{n-1}^*$  (see (3.8)) and by (5.6), (5.7), we have

$$\begin{aligned} \log V_{n-1}^* &\leq n \log(2^{11} n q^{\frac{n+1}{n-1}} D^{\frac{n}{n-1}} V_{n-1}^+) + f_p \log p \\ &\leq v_n n \log(nq) \left( \log(4DV_{n-1}^+) + \frac{f_p \log p}{n v_n \log(3n)} \right). \end{aligned}$$

This together with the fact that  $v_n \log(3n) \geq 8$  ( $n \geq 2$ ), which can be verified by a direct calculation, yields (5.3) at once.

Further, we have

$$(5.8) \quad \begin{aligned} \log(2^{11} n q D) &= \log(nq) \cdot \log(4D) \cdot \frac{\log 2^9 + \log(nq) + \log(4D)}{\log(nq) \cdot \log(4D)} \\ &\leq \log(nq) \cdot \log(4D) \left\{ \frac{\log 2^9}{\log 4 \cdot \log(3n)} + \frac{1}{\log 4} + \frac{1}{\log(3n)} \right\} \\ &= \log(nq) \cdot \log(4D) \frac{\log(2^{11} \cdot 3n)}{\log 4 \cdot \log(3n)} \\ &= w(n) \log(nq) \cdot \log(4D). \end{aligned}$$

$$(5.9) \quad w(n) \leq w_n \quad (n \geq 2).$$

Now by the definition of  $W^*$  (see (3.9) and (4.5)) and by (5.8), we get

$$W^* \leq W + n \log(2^{11} nqD) \leq w(n) n \log(nq) \left( \frac{W}{nw(n) \log(3n)} + \log(4D) \right).$$

This together with the fact that

$$w(n) \log(3n) = \frac{\log(2^{11} \cdot 3n)}{\log 4} > 6 \quad (n \geq 2)$$

implies (5.4) immediately. Now (5.5) follows from (5.4) and (5.9). The proof of the lemma is thus complete.

**5.4. Completion of the proofs of Theorems 1 and 2.**

Completion of the proof of Theorem 1. By Proposition 3, Lemma 5.1 and Lemma 2.7, we see that, in order to prove Theorem 1, it suffices to show

$$(5.10) \quad (1+\varepsilon) c_0 c_1 c_3 c_4 v_n w_n / \sqrt{2\pi} \leq C_1(p, n),$$

where  $\varepsilon, c_0, c_1, c_3, c_4$  are given in Proposition 3 and  $v_n, w_n$  are given in Lemma 5.1. We can easily prove (5.10) by a direct calculation, thereby complete the proof of Theorem 1.

Completion of the proof of Theorem 2. Theorem 2 is a direct consequence of Proposition 4, Lemma 5.1 and Lemma 2.7.

(1)  $p = 2$ . If  $2 \leq n \leq 17$ , it suffices to show that

$$(5.11) \quad (1+\varepsilon) c_0 c_1 c_3^2 w_n^2 / \sqrt{2\pi} \leq C_2(2, n),$$

where  $c_0, c_1, c_3, \varepsilon$  are given by Proposition 4, (ii).

If  $n \geq 18$ , on noting that  $w(n) \geq w(18)$ , it suffices to show that

$$(5.12) \quad (1+\varepsilon) c_0 c_1 c_3^2 (w(18))^2 / \sqrt{2\pi} \leq C_2(2, n),$$

where  $c_0, c_1, c_3, \varepsilon$  are given by Proposition 4, (i),  $w(18) \leq 2.1001457$  (see Lemma 5.1).

(2)  $p = 3$ . It suffices to show that

$$(5.13) \quad (1+\varepsilon) c_0 c_1 c_3^2 w_n^2 / \sqrt{2\pi} \leq C_2(3, n),$$

where  $c_0, c_1, c_3, \varepsilon$  are given by Proposition 4, (i).

(3)  $p \geq 5$ . If  $2 \leq n \leq 16$ , it suffices to show that

$$(5.14) \quad (1+\varepsilon) c_0 c_1 c_3^2 w_n^2 / \sqrt{2\pi} \leq C_2(p, n),$$

$$(5.15) \quad (1+\varepsilon) c_0 c_1 c_3^2 (w(17))^2 / \sqrt{2\pi} \leq C_2(p, n),$$

where  $c_0, c_1, c_3, \varepsilon$  are given by Proposition 4, (i), and  $w(17) \leq 2.1201893$  (see Lemma 5.1).

Now the inequalities (5.11)–(5.15) can be easily verified by a direct calculation. This completes the proof of Theorem 2.

**Appendix. Hermite interpolation**

Let  $E$  be an algebraically closed field of characteristic 0. Suppose that  $n \geq 2$ ,  $\tau_1 > 0, \dots, \tau_n > 0$  are integers,

$$T = \tau_1 + \dots + \tau_n.$$

Let  $\beta_1, \dots, \beta_n$  ( $\beta_i \neq \beta_j$  for  $1 \leq i < j \leq n$ ) and  $q_{i,t}$  ( $1 \leq i \leq n, 0 \leq t < \tau_i$ ) be given elements in  $E$ .

**THEOREM A.** *The unique polynomial  $Q(z) \in E[z]$  of degree at most  $T-1$  satisfying*

$$(1) \quad Q^{(t-1)}(\beta_i) = q_{i,t-1} \quad (1 \leq i \leq n, 1 \leq t \leq \tau_i)$$

*is given by the formula*

$$(2) \quad Q(z) = \sum_{h=1}^n \sum_{t=1}^{\tau_h} q_{h,t-1} (-1)^{\tau_h-t} \frac{(z-\beta_h)^{t-1}}{(t-1)!} \left\{ \prod_{k=1}^n \left( \frac{z-\beta_k}{\beta_h-\beta_k} \right)^{\tau_k} \right\} \\ \times \sum_{s=1}^{\tau_h-t} (-1)^{s-1} \sum_{\substack{\lambda_1+\dots+\lambda_{\tau_h-t}=\tau_h-t \\ \lambda_j=0 (j < s), \lambda_j \geq 1 (j \geq s)}} \prod_{j=1}^{\tau_h-t} \frac{\left( \frac{\partial}{\partial y} \right)^{\lambda_j} \{(z-y) \prod_{k=1}^n (y-\beta_k)^{\tau_k}\}_{y=\beta_h}}{\lambda_j! \prod_{k=1}^n (\beta_h-\beta_k)^{\tau_k}},$$

where the second line of (2) reads as 1 when  $t = \tau_h$ .

I am indebted to R. Tijdeman and R. J. Kooman for giving an elegant Proof of Theorem A (see below). It is simpler than the proof given in the Appendix to Yu [37]. The argument is based on the following lemma.

**LEMMA.** *If  $g$  is  $k \geq 1$  times differentiable, then*

$$\frac{d^k}{dx^k} \left( \frac{1}{g} \right) = \sum_{j=1}^k (-1)^j \sum_{\substack{\lambda_1+\dots+\lambda_j=k \\ \lambda_1 > 0, \dots, \lambda_j > 0}} \binom{k}{\lambda_1 \dots \lambda_j} g^{(\lambda_1)} \dots g^{(\lambda_j)} g^{-j-1}.$$

formula is correct for  $k = 1, \dots, l - 1$ . Then

$$\begin{aligned} 0 &= \left(\frac{1}{g}\right)^{(l)} = \sum_{h=0}^l \binom{l}{h} g^{(l-h)} \left(\frac{1}{g}\right)^{(h)} \\ &= g \left(\frac{1}{g}\right)^{(l)} + \frac{1}{g} g^{(l)} + \sum_{h=1}^{l-1} \binom{l}{h} g^{(l-h)} \sum_{j=1}^h (-1)^j \sum_{\substack{\lambda_1 + \dots + \lambda_j = h \\ \lambda_1 > 0, \dots, \lambda_j > 0}} \binom{h}{\lambda_1 \dots \lambda_j} g^{(\lambda_1)} \dots g^{(\lambda_j)} g^{-j-1} \\ &= g \left(\frac{1}{g}\right)^{(l)} + \frac{1}{g} g^{(l)} + \sum_{j=1}^{l-1} (-1)^j \sum_{\substack{\lambda_1 + \dots + \lambda_{j+1} = l \\ \lambda_1 > 0, \dots, \lambda_{j+1} > 0}} \binom{l}{\lambda_1 \dots \lambda_{j+1}} g^{(\lambda_1)} \dots g^{(\lambda_j)} g^{(\lambda_{j+1})} g^{-j-1}. \end{aligned}$$

Hence

$$\begin{aligned} \left(\frac{1}{g}\right)^{(l)} &= -\frac{g^{(l)}}{g^2} - \sum_{j=2}^l (-1)^{j-1} \sum_{\substack{\lambda_1 + \dots + \lambda_j = l \\ \lambda_1 > 0, \dots, \lambda_j > 0}} \binom{l}{\lambda_1 \dots \lambda_j} g^{(\lambda_1)} \dots g^{(\lambda_j)} g^{-j-1} \\ &= \sum_{j=1}^l (-1)^j \sum_{\substack{\lambda_1 + \dots + \lambda_j = l \\ \lambda_1 > 0, \dots, \lambda_j > 0}} \binom{l}{\lambda_1 \dots \lambda_j} g^{(\lambda_1)} \dots g^{(\lambda_j)} g^{-j-1}. \end{aligned}$$

Remark. A. Schinzel supplied further reference on the formula for  $k$ th derivative of  $1/g(x)$ , namely Faa di Bruno [10] and E. Goursat [15], p. 80.

Proof of Theorem A. According to Mahler [23], pp. 84–85, we have

$$Q(z) = \sum_{h=1}^n \sum_{l=1}^{\tau_h} q_{h,l-1} \frac{P(z)}{(t-1)!(\tau_h-t)!} \left(\frac{\partial}{\partial y}\right)^{\tau_h-t} \left\{ \frac{(y-\beta_h)^{\tau_h}}{(z-y)P(y)} \right\}_{y=\beta_h}$$

where

$$P(z) = \prod_{h=1}^n (z-\beta_h)^{\tau_h}.$$

Put

$$g(y) = g_h(y) = \frac{(z-y)P(y)}{(y-\beta_h)^{\tau_h}} = (z-y) \prod_{\substack{k=1 \\ k \neq h}}^n (y-\beta_k)^{\tau_k}.$$

By applying the lemma with  $s = k-j+1$  and  $k = \tau_h-t$  we obtain

$$\begin{aligned} &\left\{ \frac{\partial^{\tau_h-t}}{\partial y^{\tau_h-t}} \left( \frac{(y-\beta_h)^{\tau_h}}{(z-y)P(y)} \right) \right\}_{y=\beta_h} = \left\{ \frac{\partial^{\tau_h-t}}{\partial y^{\tau_h-t}} \left( \frac{1}{g(y)} \right) \right\}_{y=\beta_h} \\ &= \sum_{s=1}^{\tau_h-t} (-1)^{\tau_h-t-s+1} \sum_{\substack{\lambda_s + \dots + \lambda_{\tau_h-t} = \tau_h-t \\ \lambda_s > 0, \dots, \lambda_{\tau_h-t} > 0}} \binom{\tau_h-t}{\lambda_s \dots \lambda_{\tau_h-t}} \left( \prod_{j=s}^{\tau_h-t} g^{(\lambda_j)}(y) \right)_{y=\beta_h} (g(\beta_h))^{-\tau_h+t+s-2} \\ &= (-1)^{\tau_h-t} \frac{(\tau_h-t)!}{g(\beta_h)} \sum_{s=1}^{\tau_h-t} (-1)^{s-1} \sum_{\substack{\lambda_1 + \dots + \lambda_{\tau_h-t} = \tau_h-t \\ \lambda_j = 0 (j < s); \lambda_j > 0 (j \geq s)}} \prod_{j=1}^{\tau_h-t} \left( \frac{(g^{(\lambda_j)}(y))_{y=\beta_h}}{\lambda_j! g(\beta_h)} \right). \end{aligned}$$

Hence

$$\begin{aligned} Q(z) &= \sum_{h=1}^n \sum_{l=1}^{\tau_h} q_{h,l-1} \frac{(-1)^{\tau_h-t}}{(t-1)!} \cdot \frac{P(z)}{g_h(\beta_h)} \sum_{s=1}^{\tau_h-t} (-1)^{s-1} \sum_{\substack{\lambda_1 + \dots + \lambda_{\tau_h-t} = \tau_h-t \\ \lambda_1 > 0, \dots, \lambda_{\tau_h-t} > 0}} \left( \frac{(g^{(\lambda_1)}(y))_{y=\beta_h}}{\lambda_1! g_h(\beta_h)} \right) \\ &= \sum_{h=1}^n \sum_{l=1}^{\tau_h} q_{h,l-1} (-1)^{\tau_h-t} \frac{(z-\beta_h)^{\tau_h-t}}{(t-1)!} \left\{ \prod_{k=1}^n \left( \frac{z-\beta_k}{\beta_h-\beta_k} \right)^{\tau_k} \right\} \\ &\quad \times \sum_{s=1}^{\tau_h-t} (-1)^{s-1} \sum_{\substack{\lambda_1 + \dots + \lambda_{\tau_h-t} = \tau_h-t \\ \lambda_1 > 0, \dots, \lambda_{\tau_h-t} > 0}} \prod_{j=1}^{\tau_h-t} \left( \frac{(g^{(\lambda_j)}(y))_{y=\beta_h}}{\lambda_j! \prod_{\substack{k=1 \\ k \neq h}}^n (\beta_h-\beta_k)^{\tau_k}} \right). \end{aligned}$$

This proves Theorem A.

Remark. van der Poorten [25] gives a similar formula, but his conditions of summation and some signs are inaccurate; a simple counterexample can be obtained in the case  $n = 2$ ,  $\tau(1) = \tau(2) = 2$ . Consequently, the interpolation formula in Lemma 1 of van der Poorten [26] is incorrect also.

References

- [1] W. W. Adams, *Transcendental numbers in the p-adic domain*, Amer. J. Math. 88 (1966), 279–308.
- [2] M. Anderson and D. W. Masser, *Lower bounds for heights on elliptic curves*, Math. Zeitschr. 174 (1980), 23–34.
- [3] A. Baker, *Linear forms in the logarithms of algebraic numbers I, II, III*, Mathematika 13 (1966), 204–216; 14 (1967), 102–107, 220–228.
- [4] — *Linear forms in the logarithms of algebraic numbers IV*, ibid. 15 (1968), 204–216.
- [5] — *A sharpening of the bounds for linear forms in logarithms II*, Acta Arith. 24 (1973), 33–36.
- [6] — *The theory of linear forms in logarithms*, in: *Transcendence theory: advances and applications*, edited by A. Baker and D. W. Masser, Academic Press, London 1977, pp. 1–27.
- [7] A. Baker and J. Coates, *Fractional parts of powers of rationals*, Math. Proc. Camb. Phil. Soc. 77 (1975), 269–279.
- [8] D. Bertrand, *Approximations diophantiennes p-adiques sur les courbes elliptiques admettant une multiplication complexe*, Compositio Math. 37 (1978), 21–50.
- [9] A. Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124.
- [10] G. Faà di Bruno, Quarterly J. Pure Appl. Math. 1 (1864), p. 359.
- [11] P. J. Cijsouw and M. Waldschmidt, *Linear forms and simultaneous approximations*, Compositio Math. 34 (1977), 173–197.
- [12] J. Coates, *An effective p-adic analogue of a theorem of Thue I; II: The greatest prime factor of a binary form*, Acta Arith. 15 (1969), 279–305; 16 (1970), 399–412.
- [13] N. I. Feldman, *An improvement of the estimate of a linear form in the logarithms of algebraic numbers*, Mat. Sbornik 77 (1968), 423–436; = Math. USSR Sbornik 6 (1968), 393–406.
- [14] A. O. Gelfond, *Sur la divisibilité de la différence des puissances de deux nombres entières par une puissance d'un idéal premier*, Mat. Sbornik 7 (1940), 7–26.
- [15] E. Goursat, *Cours d'analyse mathématique*, 3 édition, Tome I, Paris 1917.
- [16] D. Hanson, *On the product of the primes*, Canad. Math. Bull. 15 (1972), 33–37.
- [17] H. Hasse, *Number theory*, Springer-Verlag, Berlin, Heidelberg, New York 1980.

[18] R. M. Kaufman, *Bounds for linear forms in the logarithms of algebraic numbers with p-adic metric*, Vestnik Moskov. Univ. Ser. I, 26 (1971), 3-10.

[19] J. H. Loxton, M. Mignotte, A. J. van der Poorten and M. Waldschmidt, *A lower bound for linear forms in the logarithms of algebraic numbers*, C. R. Math. Acad. Sci. Canada = Math. Report Acad. Sci. Canada 11 (1987), 119-124.

[20] K. Mahler, *Ein Beweis der Transzendenz der P-adischen Exponentialfunktion*, J. Reine Angew. Math. 169 (1932), 61-66.

[21] — *Über transzendente P-adische Zahlen*, Compositio Math. 2 (1935), 259-275.

[22] — *On some inequalities for polynomials in several variables*, J. London Math. Soc. 37 (1962), 341-344.

[23] — *On a class of entire functions*, Acta Math. Acad. Sci. Hungar. 18 (1967), 83-96.

[24] M. Mignotte and M. Waldschmidt, *Linear forms in two logarithms and Schneider's method*, Math. Annalen 231 (1978), 241-267.

[25] A. J. van der Poorten, *Hermite interpolation and p-adic exponential polynomials*, J. Austral. Math. Soc. 22 (1976), 12-26.

[26] — *Linear forms in logarithms in the p-adic case*, in: *Transcendence theory: advances and applications*, edited by A. Baker and D. W. Masser, Academic Press, London 1977, 29-57 pp.

[27] J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64-94.

[28] A. Schinzel, *On two theorems of Gelfond and some of their applications*, Acta Arith. 13 (1967), 177-236.

[29] L. G. Schnirelman, *On functions in normed algebraically closed fields*, Izv. Akad. Nauk SSSR, Ser. Mat. 5/6, 23 (1938), 487-496.

[30] V. G. Sprindžuk, *Concerning Baker's theorem on linear forms in logarithms*, Dokl. Akad. Nauk BSSR, 11 (1967), 767-769.

[31] — *Estimates of linear forms with p-adic logarithms of algebraic numbers*, Vesci Akad. Nauk BSSR, Ser. Fiz-Mat. (1968), no. 4, 5-14.

[32] R. Tijdeman, *On the equation of Catalan*, Acta Arith. 29 (1976), 197-209.

[33] M. Waldschmidt, *A lower bound for linear forms in logarithms*, ibid. 37 (1980), 257-283.

[34] E. T. Whittaker and G. N. Watson, *A course of modern analysis*, Reprint of 4th ed., Cambridge Univ. Press, 1969.

[35] G. Wüstholz, *A new approach to Baker's theorem on linear forms in logarithms I, II*, Lecture Notes in Math. 1290 (1987), 189-202, 203-211, III, in: *New advances in transcendence theory, the Proceedings of the Durham Symposium on Transcendental Number Theory*, July 1986, edited by A. Baker, Cambridge Univ. Press, Cambridge 1988, pp. 399-410.

[36] K. R. Yu, *Linear forms in logarithms in the p-adic case*, in: *New advances in transcendence theory, the Proceedings of the Durham Symposium on Transcendental Number Theory*, July 1986, edited by A. Baker, Cambridge Univ. Press, Cambridge 1988, pp. 411-434.

[37] — *Linear forms in the p-adic logarithms*, Max-Planck-Institut für Mathematik, Bonn, MP1/87-20.

MAX-PLANCK-INSTITUT FÜR MATHEMATIK  
 Gottfried-Claren-Str. 26  
 D-5300 Bonn 3, Federal Republic of Germany  
 INSTITUTE OF MATHEMATICS  
 ACADEMIA SINICA  
 Beijing 100080, China

**Integers with identical digits**

by  
 T. N. SHOREY (Bombay)

*In memory of Professor V. G. Sprindžuk*

1. For an integer  $v > 1$ , we denote by  $\omega(v)$  the number of distinct prime factors of  $v$  and we write  $\omega(1) = 0$ . Let  $N > 2$  be an integer. Let  $S(N)$  be the set of all integers  $x$  with  $1 < x < N-1$  such that  $N$  has all the digits equal to one in its  $x$ -adic expansion. We write  $s(N)$  for the number of distinct elements of  $S(N)$ . Goormaghtigh in 1917 observed that  $s(31) = s(8191) = 2$ ;

$$31 = \frac{2^5 - 1}{2 - 1} = \frac{5^3 - 1}{5 - 1}, \quad 8191 = \frac{2^{13} - 1}{2 - 1} = \frac{90^3 - 1}{90 - 1}.$$

It has been conjectured that

(1)  $s(N) \leq 1, \quad N \neq 31 \quad \text{and} \quad N \neq 8191.$ 

A weaker conjecture states that  $s(N) \leq 1$  whenever  $N$  is a prime number different from 31 and 8191. See Dickson [3], p. 703 and Guy [4], p. 45. For  $x \in S(N)$ , we have

(2)  $N = \frac{x^\mu - 1}{x - 1}$ 

and

(3)  $N - 1 = x \frac{x^{\mu-1} - 1}{x - 1}$ 

for some integer  $\mu \geq 3$ . We write

(4)  $\mu = l(N; x) \geq 3.$ 

THEOREM 1. Let  $N > 2, N \neq 31$  and  $N \neq 8191$  be an integer satisfying  $\omega(N-1) \leq 5$ . There is at most one  $y \in S(N)$  such that  $l(N; y)$  is an odd integer.