[6] H. Niederreiter, *Distribution of Fibonacci numbers mod 5*<sup>k</sup>, Fibonacci Quarterly 10 (1972), pp. 373–374.  
 [7] William A. Webb and Calvin T. Long, *Distribution modulo p<sup>k</sup> of the general linear second order recurrence*, Atti. Accad. Naz. Lincei, Rend. Cl. Sci. fis. mat. nat., 58 (1975), pp. 92–100.

WASHINGTON STATE UNIVERSITY

Received on 22. 10. 1976  
 and in revised form on 24. 5. 1977 (884)

ACTA ARITHMETICA  
 XXXVI (1980)

## On the greatest prime factor of $(ax^m + by^n)$

by  
 T. N. SHOREY (Bombay, India)

1. Suppose that  $f$  is a polynomial with rational coefficients and has at least two distinct roots. Schinzel and Tijdeman [4] proved that the equation  $y^m = f(x)$  (with  $x, y, m \in \mathbb{Z}$ ,  $|y| > 1$ ) implies that  $m$  is bounded. In [5], it is shown that the polynomial  $f$  can be replaced by a binary form  $f(x, z)$  (where  $f(1, 0) \neq 0$ ) with at least two distinct linear factors, with  $(x, z) = 1$  and  $z$  composed solely of powers of primes from a fixed set. In this paper, we prove a generalization of this result. The purpose of this generalization is to strengthen Theorem 3 of [5] on the greatest prime factor of  $(ax^m + by^n)$ . All these results depend on Gelfond–Baker theory of linear forms in logarithms.

2. For a real number  $c$  between 0 and 1 and for an integer  $m$  greater than 1, set

$$A = \max(2, \exp(c((\log m)(\log \log m))^{1/2})),$$

$$B = \max(2, c((\log m)(\log \log m))^{1/2}).$$

Denote by  $S$  the set of all non zero integers composed of primes not exceeding  $B$ . Let  $f(x, y) \in Q[x, y]$  be a binary form of degree  $n$  with  $f(1, 0) \neq 0$ . Assume that  $f(x, 1)$  has at least two distinct roots. We define the height of a rational number  $a/b$ ,  $(a, b) = 1$ , as  $\max(|a|, |b|)$ . Assume that the maximum of the heights of the coefficients of  $f$  is not greater than  $A$ . Then we have:

THEOREM. Let  $d$  be a positive integer. Then there exist effectively computable positive constants  $c, c_1$  depending only on  $n$  and  $d$  such that the equation

$$(1) \quad wx^m = f(x, y)$$

in integers  $m, w, x, y, z$  with  $w \in S, y \in S, (x, y) = d, |z| > 1$  implies that  $m < c_1$ .

The proof of the theorem depends on the results of Baker [2] and Van der Poorten [3] on linear forms in logarithms. As remarked earlier, the theorem generalizes the results of [4] and [5], Theorem 2. The results on the greatest prime factor of a polynomial or a binary form are used in [4] and [5]. We remark that the theorem does not depend on these results. This feature appears to be essential for the proof of the theorem on the lines of [4].

Denote by  $P[x]$  the greatest prime factor of the integer  $x$ . An immediate consequence of the theorem is the following result that strengthens Theorem 3 of [5].

**COROLLARY.** Let  $n > 1$  be an integer. Let  $a$  and  $b$  be non zero integers. Then for all non zero integers  $x, y, m$  with  $|x| > 1$ ,  $(ax, by) = 1$  and  $m > e^c$ , we have

$$P[ax^m + by^n] \geq_{a,b,n} ((\log m)(\log \log m))^{1/2},$$

where the constant implied by  $\geq$  depends only on  $a, b, n$  and is effectively computable.

To prove the corollary from the theorem it suffices to write  $ax^m + by^n = c's^n$  for the smallest possible integer  $c'$  and to apply the theorem to the equation  $ax^m = f(y, z) = -by^n + c's^n$ .

Proof of the theorem. We shall choose later suitably the constant  $c$  depending only on  $n$  and  $d$ . Here, and below,  $c_2, c_3, \dots$  denote effectively computable positive constants depending only on  $n$  and  $d$ . By straightforward simplifications, the equation (1) can be transformed to

$$vvs^m = g(x, y),$$

where  $v$  with  $1 \leq v \leq A^{c_2}$  is an integer and

$$g(x, y) = (x - a_1y)^{k_1} \dots (x - a_qy)^{k_q}.$$

Here  $k_1, \dots, k_q$  are positive integers and  $a_1, \dots, a_q$  are distinct algebraic integers and  $g(x, y)$  is a binary form with rational integer as coefficients which, in absolute value, do not exceed  $A^{c_2}$ . Observe that  $|a_i| \leq A^{c_2}$ ,  $i = 1, \dots, q$ . Here  $|a|$  denotes the maximum of the absolute values of the conjugates of  $a$ .

Set  $K = Q(a_1, \dots, a_q)$  and  $[K:Q] = N$ . Then  $N \leq n^q$ . We suppose that there are  $r_1$  real conjugate fields of  $K$  and  $2r_2$  complex conjugate fields of  $K$  and that they are chosen in the usual manner. If  $a$  is in  $K$ , then  $a^{(q)}$  is real,  $1 \leq i \leq r_1$  and

$$a^{(i+r_2)} = a^{(i)}, \quad r_1+1 \leq i \leq r_1+r_2.$$

that

$$(2) \quad \prod_{j=1}^r \log |\eta_j| \leq c_s R,$$

where  $R$  denotes the regulator of the field  $K$ . (For this choice, see Stark [7], p. 253.)

We can assume that  $m$  exceeds a sufficiently large integer depending only on  $n$  and  $d$ . Denote by  $D$  and  $h$  the discriminant and class number, respectively, of the field  $K$ . It is easy to check that  $|D| \leq A^{c_2}$ . From this inequality and from a result of Siegel [6], it follows that  $R \leq A^{c_2}$ . Further it follows that  $h \leq A^{c_2}$ .

Denote by  $p_1, \dots, p_t$  all the prime ideals of  $K$  which divide the integers in  $S$  or the ideal  $[v] \prod_{\substack{1 \leq i < j \leq q \\ 1 \leq i < j \leq q}} [a_i - a_j]$ . Observe that the absolute value of the norm of the ideal  $[v] \prod_{\substack{1 \leq i < j \leq q \\ 1 \leq i < j \leq q}} [a_i - a_j]$  does not exceed  $A^{c_2}$ . Further the number of primes not greater than  $B$  does not exceed  $2c(\log m)^{1/2}(\log \log m)^{-1/2}$ . Thus

$$(3) \quad t \leq c_{10}c(\log m)^{1/2}(\log \log m)^{-1/2}.$$

Put  $\beta_i = x - a_i y$  for  $1 \leq i \leq q$  and  $[\pi_k] = p_k^h$  for  $1 \leq k \leq t$ . Observe that  $\log |\text{Norm}(\pi_k)| \leq A^{c_{11}}$ . Set  $s = m/|m, \{k_1, \dots, k_q\}|$ , where  $\{k_1, \dots, k_q\}$  denotes the least common multiple of  $k_1, \dots, k_q$ . Refer to [5] for details and conclude that

$$\beta_i^h = \varrho_i \prod_{j=1}^r \eta_j^{b_{i,j}} \prod_{k=1}^t \pi_{k_i}^{u_{i,k}} \gamma_i^s,$$

where  $\varrho_i$  is a root of unity of  $K$ ,  $b_{i,j} \in \mathbf{Z}$ ,  $u_{i,j}$  are non-negative integers and  $\gamma_i$  is an integer of  $K$ . Further  $\pi_k'$  is an associate on  $\pi_k$  and

$$(4) \quad \log |\pi_k'| \leq \log |\text{Norm}(\pi_k)| + c_{12}R \leq A^{c_{13}}.$$

By incorporating every  $s$ th power in  $\gamma_i$ , we may assume that the integers  $b_{i,j}$  and  $u_{i,j}$  satisfy

$$(5) \quad 0 \leq b_{i,j} < s, \quad 0 \leq u_{i,j} < s.$$

Set

$$\max(|\gamma_1^{(s)}|, |\gamma_2^{(s)}|) = \max \max(|\gamma_1^{(s)}|, |\gamma_2^{(s)}|),$$

where the maximum is taken over all the embeddings of  $K$ . If  $\beta_1^h = \beta_2^h$ , then by the argument of [5], we conclude that  $\log \max(|x|, |y|) \leq A^{c_{14}}$ . Now it follows from (1) that  $m < c_{15}$ . Hence we can assume that  $\beta_1^h \neq \beta_2^h$ .

Let  $p$  be any prime ideal of  $K$  dividing a rational prime  $p \leq B$ . We have

$$0 \neq |\beta_1^h - \beta_2^h|_p = |(x - a_1y)^h - (x - a_2y)^h|_p \leq |y|_p.$$

We can show that

$$\log \max(|\beta_1|_p^h, |\beta_2|_p^h) \geq -A^{c_{16}}.$$

Now it follows from a result of Van der Poorten ([3], Theorem 2) on  $p$ -adic linear forms in logarithms and from the inequalities  $p \leq B$ , (2), (3), (4), (5) that

$$(6) \quad |y| \leq \exp(m^{c_{17}} \log \max(|\gamma_1^{(r)}|, |\gamma_2^{(r)}|)).$$

For this conclusion, we also require Lemma C of [5].

For convenience set  $\alpha'_1 = \alpha_1^{(r)}$ ,  $\alpha'_2 = \alpha_2^{(r)}$ ,  $\beta'_1 = \beta_1^{(r)}$ ,  $\beta'_2 = \beta_2^{(r)}$ . We may assume that  $|\beta'_1| \leq |\beta'_2|$ . Then we have

$$(7) \quad |(\alpha'_2 - \alpha'_1)y| = |\beta'_1 - \beta'_2| > \max(|\beta'_1|, |\beta'_2|) \left(\frac{1}{h}\right) \left| \frac{\beta'_1^{(h)}}{\beta'_2^{(h)}} - 1 \right|.$$

It follows from the earlier estimates that

$$\max(|\beta'_1|, |\beta'_2|) > e^{-mA^{c_{18}}} \max(|\gamma_1^{(r)}|, |\gamma_2^{(r)}|)^{s/h}.$$

Now an application of Baker's result [2] on linear forms in logarithms gives

$$|(\alpha'_2 - \alpha'_1)y| > e^{-mA^{c_{18}}} (\max(|\gamma_1^{(r)}|, |\gamma_2^{(r)}|))^{\frac{s}{h} - m^{c_{19}}}.$$

Using (6), we get

$$(8) \quad |(\alpha'_2 - \alpha'_1)| > e^{-mA^{c_{18}}} (\max(|\gamma_1^{(r)}|, |\gamma_2^{(r)}|))^{\frac{s}{h} - m^{c_{20}}}.$$

Assume that

$$(9) \quad c < (2c_{20})^{-1}.$$

Now observe that  $s/h > mA^{-c_{21}}$ . Since the left-hand side of inequality (8) does not exceed  $2A^{c_4}$ , we obtain

$$(10) \quad \log \max(|\gamma_1^{(r)}|, |\gamma_2^{(r)}|) \leq A^{c_{22}}.$$

Combining (6) and (10), we get

$$(11) \quad \log |y| \leq m^{2c_{21}}.$$

We can assume that

$$(12) \quad \log |x| > 2m^{2c_{21}},$$

otherwise  $\log |f(x, y)| \leq 2nm^{2c_{21}}$  and it follows from (1) that  $m < c_{22}$  if we assume that

$$(13) \quad c < (4c_{17})^{-1}.$$

by (7)

$$0 < |\beta'_1^{(h)} / \beta'_2^{(h)} - 1| < |x|^{-1/4}.$$

Applying again a result of Baker [2] on linear forms in logarithms, we claim that the left-hand side of the above inequality exceeds  $\exp(-m^{c_{24}})$ . Thus we get  $\log |x| \leq 4m^{c_{24}}$ .

If we take

$$(14) \quad c < (4c_{24})^{-1},$$

we conclude, as earlier, from (1) that  $m < c_{25}$ . Now choose  $c$  with  $0 < c < 1$  satisfying the inequalities (9), (13) and (14). This completes the proof of the theorem.

Remarks. (i) The theorem can be generalized further. For example, it is obvious from the proof that  $d$  can be taken to be less than  $A$ . The restriction on the greatest prime factor of the members of  $S$  can be considerably relaxed. We have not stated the theorem in this generality, as our main purpose is to prove the result on the greatest prime factor of  $(ax^m + by^n)$ .

(ii) It is not necessary to use the result of [6] for the proof of the theorem. We could have utilized the choice of units of [1].

## References

- [1] A. Baker, *Contributions to the theory of Diophantine equations: II The Diophantine equation  $y^3 = x^3 + h$* , Phil. Trans. Roy. Soc. London, A 263 (1968), pp. 173–208.
- [2] — *The theory of linear forms in logarithms, Advances in transcendence theory*, Academic Press, London and New York 1977.
- [3] A. J. Van der Poorten, *Linear forms in logarithms in the  $p$ -adic case, Advances in transcendence theory*, Academic Press, London and New York 1977.
- [4] A. Schinzel and R. Tijdeman, *On the equation  $y^m = P(x)$* , Acta Arith. 31 (1976), pp. 199–204.
- [5] T. N. Shorey, A. J. Van der Poorten, R. Tijdeman and A. Schinzel, *Applications of the Gelfond–Baker method to Diophantine equations, Advances in transcendence theory*, Academic Press, London and New York 1977.
- [6] C. L. Siegel, *Abschließung von Finheiten*, Nachr. Akad. Wiss. Göttingen Math. Phys. Kl. II (1969), pp. 71–86.
- [7] H. M. Stark, *Effective estimates of solutions of some Diophantine equations*, Acta Arith. 24 (1973), pp. 251–259.

SCHOOL OF MATHEMATICS  
TATA INSTITUTE OF FUNDAMENTAL RESEARCH  
Bombay, India

Received on 14. 12. 1976  
and in revised form on 24. 5. 1977 (903)