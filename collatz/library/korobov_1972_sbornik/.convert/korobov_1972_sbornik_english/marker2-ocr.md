## ON THE DISTRIBUTION OF DIGITS IN PERIODIC FRACTIONS

UDC 511.13

N. M. KOROBOV

Abstract. In this paper the question of the distribution of arbitrary groups of digits in a period, or part of a period, of a fraction is studied for the expansion of a rational number  $a/m$  in any base  $q$  relatively prime to  $m$ .

Bibliography: 3 items.

Let  $a/m$  be an irreducible proper fraction and  $q \geq 2$  an arbitrary integer which is relatively prime to  $m$ . It is well known that in the representation of  $a/m$  using the base  $q$  there occurs an infinite purely periodic fraction

$$\frac{a}{m} = 0. \gamma_1 \gamma_2 \dots \gamma_x \dots, \quad \gamma_{x+\tau} = \gamma_x \quad (x \geq 1), \quad (1)$$

with period  $\tau$  equal to the exponent to which  $q$  belongs modulo  $m$ .

Let  $N_P(\delta_1 \dots \delta_n; a/m)$  denote the number of solutions of

$$\gamma_{x+1} \dots \gamma_{x+n} = \delta_1 \dots \delta_n \quad (x = 0, 1, \dots, P-1), \quad (2)$$

where  $P \leq \tau$ ,  $n \geq 1$  and  $\delta_1 \dots \delta_n$  is an arbitrary fixed  $n$ -digit number in base  $q$  notation. In other words,  $N_P(\delta_1 \dots \delta_n; a/m)$  is the number of appearances of a given group of  $n$  digits  $\delta_1 \dots \delta_n$  among the first  $P$  groups

$$\gamma_1 \dots \gamma_n, \quad \gamma_2 \dots \gamma_{n+1}, \dots, \quad \gamma_P \dots \gamma_{P+n-1}$$

of adjacent digits of the fraction (1).

Let  $R_n$  denote the deviation of  $N_P(\delta_1 \dots \delta_n; a/m)$  from its mean value:

$$N_P(\delta_1 \dots \delta_n; \frac{a}{m}) = \frac{1}{q^n} P + R_n.$$

The degree of uniformity of digit distribution in a period or part of a period of a fraction will obviously be described by an estimate of the quantity  $R_n$ .

For the case  $n = 1$  and  $P = \tau$  my paper [1] contains conditions under which there is a nontrivial estimate for the deviation  $R_1$ , i.e. uniformity conditions for the distribution of individual digits in the complete period of the fraction (1).

AMS (MOS) subject classifications (1970). Primary 10A30.

In the first section of this present paper the question of the uniformity of digit distribution in the complete period of a fraction is solved for arbitrary  $n \geq 1$  and any choice of digits  $\delta_1 \dots \delta_n$ . It is shown (Theorem 1) that the estimate obtained for  $R_n$  does not admit further improvement. This estimate depends on the nature of the prime factorization of the denominator of the fraction, and for fixed primes can be written in the form

$$N_\tau(\delta_1 \dots \delta_n; \frac{a}{m}) = \frac{1}{q^n} \tau + O(1).$$

Let  $T_P(b_1, b_2)$  denote the number of solutions of the congruence

$$aq^x \equiv y \pmod{m}, \quad 0 \leq x < P, \quad b_1 < y \leq b_2. \quad (3)$$

The proof of Theorem 1 is based on the identity

$$N_P(\delta_1 \dots \delta_n; \frac{a}{m}) = T_P(b_1, b_2), \quad (4)$$

which is valid for a special choice of integers  $b_1$  and  $b_2$ . This identity reduces the problem of the digit distribution to the problem of the number of solutions of (3), and hence to the problem of estimating the trigonometric sums

$$S(P) = \sum_{x=0}^{P-1} e^{\frac{aq^x}{m}} \quad (P \leq \tau). \quad (5)$$

Using (4), we establish in Theorem 2 a connection between the number of appearances of a given group of digits in the periods of two fractions  $a/m$  and  $a'/m'$ , where  $m$  and  $m'$  have the same prime divisors and  $m' < m$ .

Under specific conditions, when  $m \equiv m' \pmod{q^n}$  this connection can be expressed by the equality

$$N_\tau(\delta_1 \dots \delta_n; \frac{a}{m}) - \frac{1}{q^\nu} \tau = N_{\tau'}(\delta_1 \dots \delta_n; \frac{a'}{m'}) - \frac{1}{q^\nu} \tau', \quad (6)$$

where  $\tau$  and  $\tau'$  are the periods of the fractions,  $\nu$  is any integer in the interval  $1 \leq \nu \leq n$  and  $\delta_1 \dots \delta_n$  is an arbitrary  $n$ -digit number. If  $m$  increases but maintains the same prime divisors, so that  $m'$  does not change, then (6) allows us to judge the distribution of a group of digits in periods of the fractions  $a/m$  in terms of the distribution of the same group of digits in the period of the fixed fraction  $a'/m'$ .

In the second section we study the problem of digit distribution in a part of the period of (1). Using simple estimates of trigonometric sums of the form (5), we show in Theorem 3 that for any  $\epsilon > 0$  we have

$$N_P(\delta_1 \dots \delta_n; \frac{a}{m}) = \frac{1}{q^\epsilon} P + O(m^{\frac{1}{2} + \epsilon}).$$

It follows from this equality that in a sufficiently large part of the period  $(m^{1/2} + \epsilon < P < r)$  arbitrary  $n$ -digit numbers  $\delta_1 \dots \delta_n$  are distributed uniformly.

The problem of digit distribution in a small part of the period is significantly more difficult. In Theorem 5 we give its solution for the case where the denominator of the fraction is a prime power. It is based on the estimate, obtained in Theorem 4,

$$\left| \sum_{v=0}^{P-1} e^{2\pi i \frac{aq^x}{m}} \right| < 3P^{1-\frac{\gamma}{r^2}} \quad (m = p^a),$$

where  $\gamma > 0$  is an absolute constant and  $r$  is defined by the condition  $P^r = m$ . This estimate is nontrivial when  $P > e^{1651n^{2/3}r}$ , i.e. for all  $P$  greater than values comprising a very small part of the period  $r$ . Also nontrivial for roughly the same lower bound for  $P$  is the asymptotic formula obtained in Theorem 5:

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{p^a} \right) = \frac{1}{d^n} P + O(rP^{1-\frac{\gamma}{r^2}} \ln P).$$

### §1. Digit distribution in the complete period

Let  $m = p_1^{\alpha_1} \dots p_1^{\alpha_s}$  be the canonical decomposition of  $m$  into prime fractors,  $m_0 = p_1^{\alpha_1} \dots p_s^{\alpha_s}$ , and  $\tau_0$  the exponent to which  $q$  belongs modulo  $m_0$ . Define  $\beta_1, \dots, \beta_s$  by the conditions

$$q^{(\mu+1)\tau_0} - 1 = u_0 p_1^{\beta_1} \dots p_s^{\beta_s}, \quad (u_0, p_1 \dots p_s) = 1, \quad (7)$$

where  $\mu = 1$  if  $m \equiv 0 \pmod{2}$ ,  $\tau_0 \equiv 1 \pmod{2}$  and  $q \equiv 3 \pmod{4}$ , and  $\mu = 0$  in the remaining cases. We will assume, for definiteness, that those  $\alpha_\nu$  for which  $\alpha_\nu > \beta_\nu$  stand in the first  $r$  places ( $0 \leq r \leq s$ ), so that  $\alpha_\nu > \beta_\nu$  when  $\nu \leq r$  and  $\alpha_\nu \leq \beta_\nu$  when  $\nu > r$ .

Put

$$m' = p_1^{\beta_1} \dots p_r^{\beta_r} p_{r+1}^{\alpha_{r+1}} \dots p_s^{\alpha_s} \quad (8)$$

and denote by  $\tau$  and  $\tau'$  the exponents to which  $q$  belongs modulo  $m$  and  $m'$  respectively. It is easy to show (see, for example, [1], Lemma 1) that

$$q^\tau = 1 + um, \quad (u, p_1 \dots p_r) = 1,$$

$$\tau = \frac{m}{m'} \tau', \quad \tau' = \begin{cases} 2\tau_0, & \text{if } \mu = 1 \text{ and } \equiv 0 \pmod{4}, \\ \tau_0 & \text{otherwise.} \end{cases} \quad (9)$$

Suppose  $(a, m) = 1$  and  $T_P(b_1, b_2)$  is the number of solutions of the congruence

$$aq^x \equiv y \pmod{m}, \quad 0 \leq x < P, \quad h_1 < y \leq h_2.$$

If  $b_2 = b_1$ , we will assume that  $T_P(b_1, b_2) = 0$ . We note two properties of  $T_P(b_1, b_2)$  valid when  $P = r$ .

$$T_\tau(h_1, h_2) = \frac{h_2 - h_1 - h'}{m} \tau + T_{\tau'}(h_1, h_1 + h'). \quad (10)$$

2°. If  $b_1 \equiv b_1' \pmod{m'}$ ,  $b_2 \equiv b_2' \pmod{m'}$  and  $b_2' \geq b_1'$ , then

$$T_\tau(h_1, h_2) = \frac{h_2 - h_2' - (h_1 - h_1')}{m} \tau + T_{\tau'}(h_1', h_2').$$

The proof of the first property is based on the possibility of exactly calculating the sums  $S(\tau)$  given in Lemma 2 of [1]. To prove the second property we consider the congruences

$$\begin{aligned} aq^x &\equiv y \pmod{m'}, & 0 &\leq x < \tau', & h_1 < y &\leq h_1 + h, \\ aq^x &\equiv y \pmod{m'}, & 0 &\leq x < \tau', & h_1' < y &\leq h_1' + h, \end{aligned}$$

where  $b \geq 0$  is an arbitrary integer. Since by assumption  $b_1 \equiv b_1' \pmod{m'}$ , these congruences have the same number of solutions:

$$T_{\tau'}(h_1, h_1 + h) = T_{\tau'}(h_1', h_1' + h).$$

Observing that  $b_2 \equiv b_1 + b_2' - b_1' \pmod{m'}$  and using (10), we obtain 2°:

$$\begin{aligned} T_\tau(h_1, h_2) &= \frac{h_2 - h_1 - (h_2' - h_1')}{m} \tau + T_{\tau'}(h_1, h_1 + h_2' - h_1) \\ &= \frac{h_2 - h_2' - (h_1 - h_1')}{m} \tau + T_{\tau'}(h_1', h_2'). \end{aligned}$$

**Theorem 1.** Suppose  $(q, m) = 1$  and  $a/m$  is an arbitrary irreducible proper fraction. Then for any  $n \geq 1$  and any choice of digits  $\delta_1 \dots \delta_n$  we have

$$N_\tau(\delta_1 \dots \delta_n; \frac{a}{m}) = \frac{1}{q^n} \tau + R_n,$$

where the deviation  $R_n$  satisfies the estimate

$$|R_n| \leq \left(1 - \frac{1}{q^n}\right) \tau'. \quad (11)$$

**Proof.** Define  $t, b_1$  and  $b_2$  by

$$0_* \delta_1 \dots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[ \frac{tm}{q^n} \right], \quad h_2 = \left[ \frac{(t+1)m}{q^n} \right]$$

and let  $b'$  denote the smallest nonnegative residue of the difference  $b_2 - b_1$  modulo  $m'$ :

$$h_2 - h_1 \equiv h' \pmod{m'}, \quad 0 \leq h' < m'.$$

It is easy to show that we then have

$$\frac{h_2 - h_1 - h'}{m} \tau = \frac{\tau}{q^n} - \left\{ \frac{m}{m' q^n} \right\} \tau' + \begin{cases} \tau', & \text{if } h' = 0 \text{ and } \left\{ \frac{(t+1)m}{q^n} \right\} < \left\{ \frac{tm}{q^n} \right\}, \\ 0 & \text{otherwise.} \end{cases} \quad (12)$$

Indeed,

$$h_2 - h_1 = \frac{m}{q^n} - \left\{ \frac{(t+1)m}{q^n} \right\} + \left\{ \frac{tm}{q^n} \right\}$$

and therefore

$$\begin{aligned} \frac{h_2 - h_1 - h'}{m'} &= \left[ \frac{m}{m'q^n} \right] - \left[ \frac{m}{m'q^n} - \frac{h_2 - h_1 - h'}{m'} \right] \\ &= \left[ \frac{m}{m'q^n} \right] - \left[ \frac{h'}{m'} + \frac{1}{m'} \left( \left\{ \frac{(t+1)m}{q^n} \right\} - \left\{ \frac{tm}{q^n} \right\} \right) \right]. \end{aligned}$$

Using the fact that  $\tau' \approx m'\tau/m$ , we obtain

$$\begin{aligned} \frac{h_2 - h_1 - h'}{m} \tau &= \left[ \frac{m}{m'q^n} \right] \tau' - \left[ \frac{h' + \left\{ \frac{(t+1)m}{q^n} \right\} - \left\{ \frac{tm}{q^n} \right\}}{m'} \right] \tau' \\ &= \frac{\tau}{q^n} - \left\{ \frac{m}{m'q^n} \right\} \tau' - \left[ \frac{h' + \left\{ \frac{(t+1)m}{q^n} \right\} - \left\{ \frac{tm}{q^n} \right\}}{m'} \right] \tau', \end{aligned}$$

which agrees with (12).

Let  $x$  be any solution of the equation

$$\gamma_{x+1} \dots \gamma_{x+n} = \delta_1 \dots \delta_n \quad (0 \leq x < P). \quad (13)$$

Then, using (1), we obtain

$$\left\{ \frac{aq^x}{m} \right\} = 0. \gamma_{x+1} \dots \gamma_{x+n} \gamma_{x+n+1} \dots = 0. \delta_1 \dots \delta_n + \frac{\theta(x)}{q^n} = \frac{t + \theta(x)}{q^n},$$

where  $0 < \theta(x) < 1$ . It is now clear that (13) is satisfied for those and only those  $x$  for which

$$\frac{t}{q^n} < \left\{ \frac{aq^x}{m} \right\} < \frac{t+1}{q^n}, \quad 0 \leq x < P,$$

or, equivalently,

$$\frac{h_1}{m} < \left\{ \frac{aq^x}{m} \right\} \leq \frac{h_2}{m}, \quad 0 \leq x < P.$$

But the number of solutions of this inequality is equal to the number of solutions of the congruence

$$aq^x \equiv y \pmod{m}, \quad 0 \leq x < P, \quad h_1 < y \leq h_2;$$

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = T_P(h_1, h_2). \quad (14)$$

Thus, using property 1<sup>o</sup> with  $P = \tau$ , we obtain

$$N_\tau \left( \delta_1 \dots \delta_n, \frac{a}{m} \right) = \frac{h_2 - h_1 - h'}{m} \tau + T_{\tau'}(h_1, h_1 + h') = \frac{\tau}{q^n} + R_n,$$

where, in view of (12),

$$R_n = T_{\tau'}(h_1, h_1 + h') - \left\{ \frac{m}{m' q^n} \right\} \tau' + \begin{cases} \tau', & \text{if } h' = 0 \text{ and } \left\{ \frac{(t+1)m}{q^n} \right\} < \left\{ \frac{tm}{q^n} \right\}, \\ 0 & \text{otherwise.} \end{cases} \quad (15)$$

Now, observing that

$$m' \mid m, \quad T_{\tau'}(h_1, h_1) = 0 \text{ and } 0 \leq T_{\tau'}(h_1, h_1 + h') \leq \tau',$$

we obtain after obvious calculations the statement of the theorem:

$$|R_n| \leq \left( 1 - \frac{1}{q^n} \right) \tau'.$$

It is easy to see that the estimate (11) admits no essential sharpening, since it is obtained by an insignificant coarsening of the exact equality (15). We also note that when  $\tau' = 1$ , Theorem 1 implies that

$$\left| N_\tau \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) - \frac{1}{q^n} \tau \right| < 1.$$

This will be the case, for example, when  $q = 4$  and  $m = 3^\alpha$ . In general, for  $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}$  with fixed  $p_\nu$  and increasing  $\alpha_\nu$ , the quantity  $\tau'$  will be bounded; hence for any  $n$ -digit number  $\delta_1 \dots \delta_n$  we obtain

$$N_\tau \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = \frac{1}{q^n} \tau + O(1).$$

Let  $a'$  be the smallest nonnegative residue of the number  $a$  modulo  $m'$ . In the following theorem we establish a connection between the number of appearances of a given group of digits in the periods of the fractions

$$\frac{a}{m} = 0. \gamma_1 \gamma_2 \dots \gamma_x \dots \quad (\gamma_{x+\tau} = \gamma_x)$$

and

$$\frac{a'}{m'} = 0. \gamma'_1 \gamma'_2 \dots \gamma'_x \dots \quad (\gamma'_{x+\tau'} = \gamma'_x).$$

**Theorem 2.** If

$$m \equiv m' \pmod{q^n},$$

for some  $n \geq 1$ , then for any  $\nu = 1, \dots, n$  and any choice of digits  $\delta_1 \dots \delta_\nu$ 

$$N_\tau \left( \delta_1 \dots \delta_\nu; \frac{a}{m} \right) - \frac{\tau}{q^\nu} = N_{\tau'} \left( \delta_1 \dots \delta_\nu; \frac{a'}{m'} \right) - \frac{\tau'}{q^\nu}.$$

**Proof.** Define the integers  $t, b_1, b_1', b_2$  and  $b_2'$  by

$$0. \delta_1 \dots \delta_\nu = \frac{t}{q^\nu}, \quad h_1 = \left[ \frac{tm}{q^\nu} \right], \quad h_1' = \left[ \frac{tm'}{q^\nu} \right],$$

$$h_2 = \left[ \frac{(t+1)m}{q^\nu} \right], \quad h_2' = \left[ \frac{(t+1)m'}{q^\nu} \right],$$

where  $\nu$  is any integer in the interval  $1 \leq \nu \leq n$ .

Using the congruence  $m \equiv m' \pmod{q^\nu}$ , which is valid for  $1 \leq \nu \leq n$ , we obtain

$$h_1 - h_1' = \frac{t(m-m')}{q^\nu} - \left\{ \frac{tm}{q^\nu} \right\} + \left\{ \frac{tm'}{q^\nu} \right\} = \frac{t(m-m')}{q^\nu}. \quad (16)$$

Since  $(q, m) = 1$  and  $m'|m$ , it follows that

$$h_1 \equiv h_1' \pmod{m'}.$$

In analogous fashion we obtain the relations

$$h_2 - h_2' = \frac{(t+1)(m-m')}{q^\nu}, \quad h_2 \equiv h_2' \pmod{m'}. \quad (17)$$

Now, using property 2°, we obtain

$$T_\tau(h_1, h_2) = \frac{h_2 - h_2' - (h_1 - h_1')}{m} \tau + T_{\tau'}(h_1', h_2').$$

But, in view of (16) and (17),

$$\frac{h_2 - h_2' - (h_1 - h_1')}{m} \tau = \frac{m - m'}{q^\nu m} \tau = \frac{\tau - \tau'}{q^\nu}$$

and consequently

$$T_\tau(h_1, h_2) - \frac{\tau}{q^\nu} = T_{\tau'}(h_1', h_2') - \frac{\tau'}{q^\nu}.$$

Since by (14)

$$N_\tau \left( \delta_1 \dots \delta_\nu; \frac{a}{m} \right) = T_\tau(h_1, h_2) \text{ and } N_{\tau'} \left( \delta_1 \dots \delta_\nu; \frac{a'}{m'} \right) = T_{\tau'}(h_1', h_2'),$$

we obtain the assertion of the theorem:

$$N_\tau \left( \delta_1 \dots \delta_\nu; \frac{a}{m} \right) - \frac{\tau}{q^\nu} = N_{\tau'} \left( \delta_1 \dots \delta_\nu; \frac{a'}{m'} \right) - \frac{\tau'}{q^\nu}.$$

We take special note of the case  $q = 2$ ,  $m = p^\alpha$  and  $m' = p^\beta$ , where  $p > 2$  is a prime. Let  $k_0$  and  $k$  be defined by the conditions

$$p - 1 = 2^{k_0}u_0, 2 \nmid u_0; \quad \alpha - \beta = 2^{k_0}u, 2 \nmid u.$$

Then it is easy to show that  $m \equiv m' \pmod{2^n}$ , where  $n$  is defined by

$$n = \begin{cases} k + 2, & \text{if } k_0 = 1 \text{ and } k \geq 1, \\ k + k_0 & \text{otherwise.} \end{cases} \quad (18)$$

If, in particular,  $\beta = 1$ , then when  $\alpha > 1$  and  $\nu \leq n$  the number of appearances of any  $\nu$ -digit number in the period of the binary expansion of the fraction  $1/p^\alpha$  will be greater by the same amount (equal to  $(r - r')/2^\nu$ ) than in the period of the binary expansion of the fraction  $1/p$ .

Table of values of  $N_\tau \left( \delta_1 \dots \delta_\nu; \frac{1}{p^\alpha} \right)$ 

| $\delta_1 \dots \delta_\nu$ | $\frac{1}{p^\alpha}$ | $\frac{1}{3}$ | $\frac{1}{9}$ | $\frac{1}{27}$ | $\frac{1}{81}$ | $\frac{1}{5}$ | $\frac{1}{25}$ | $\frac{1}{125}$ | $\frac{1}{7}$ | $\frac{1}{49}$ |
|-----------------------------|----------------------|---------------|---------------|----------------|----------------|---------------|----------------|-----------------|---------------|----------------|
| 0                           | 1                    | 3             | 9             | 27             | 2              | 10            | 50             | 2               | 11            |                |
| 1                           | 1                    | 3             | 9             | 27             | 2              | 10            | 50             | 1               | 10            |                |
| 00                          | 0                    | 2             | 4             | 14             | 1              | 5             | 25             | 1               | 6             |                |
| 01                          | 1                    | 1             | 5             | 13             | 1              | 5             | 25             | 1               | 5             |                |
| 10                          | 1                    | 1             | 5             | 13             | 1              | 5             | 25             | 1               | 5             |                |
| 11                          | 0                    | 2             | 4             | 14             | 1              | 5             | 25             | 0               | 5             |                |
| 000                         | 0                    | 1             | 2             | 7              | 0              | 3             | 12             | 0               | 3             |                |
| 001                         | 0                    | 1             | 2             | 7              | 1              | 2             | 13             | 1               | 3             |                |
| 010                         | 1                    | 0             | 3             | 6              | 0              | 3             | 12             | 1               | 3             |                |
| 011                         | 0                    | 1             | 2             | 7              | 1              | 2             | 13             | 0               | 2             |                |
| 100                         | 0                    | 1             | 2             | 7              | 1              | 2             | 13             | 0               | 3             |                |
| 101                         | 1                    | 0             | 3             | 6              | 0              | 3             | 12             | 1               | 2             |                |
| 110                         | 0                    | 1             | 2             | 7              | 1              | 2             | 13             | 0               | 2             |                |
| 111                         | 0                    | 1             | 2             | 7              | 0              | 3             | 12             | 0               | 3             |                |

Thus, for example, when  $m = 27$  we obtain  $m' = 3$ ,  $r = 18$ ,  $r' = 2$  and  $n = 3$ . Therefore the number of appearances of any group of one, two or three digits in the period of the fraction

$$\frac{1}{27} = 0. (0000100110111101101)00 \dots \dots$$

will be greater by 8, 4 and 2, respectively, than the number of appearances of the same group of digits in the period of the fraction

$$\frac{1}{3} = 0. (01) 01 \dots . (1)$$

Similarly, the number of appearances of any group of one or two digits in the period of the fraction

$$\frac{1}{25} = 0. (00001010001111010111)00 \dots$$

is greater by 8 and 4, respectively, than the number of appearances of the same group of digits in the period of the fraction

$$\frac{1}{5} = 0. (0011) 00 \dots$$

For groups of three digits this property may not be true, since the  $n$  defined by (18) here turns out to be 2. It is evident from the above table that this property is indeed not true for three-digit numbers.

## §2. Digit distribution in part of a period

Suppose  $P < \tau$ ,  $n \geq 1$  and  $\delta_1 \dots \delta_n$  is an arbitrary  $n$ -digit number in base  $q$  notation,  $q \geq 2$ . The problem of the distribution of groups of digits in part of the period of the fraction  $a/m$ , i.e. the problem of finding an asymptotic formula for  $N_P(\delta_1 \dots \delta_n; a/m)$ , is solved in different ways depending on whether  $P$  is greater or less than  $m^{1/2+\epsilon}$ , where  $\epsilon$  is an arbitrary small positive number.

The distribution of digits in the large part of the period (when  $P > m^{1/2+\epsilon}$ ) is investigated in a comparatively simple way by means of the following lemma.

**Lemma 2.** Suppose  $m \geq 2$  is an arbitrary integer,  $m'$  is defined by (8),  $(b, m) = d$ ,  $(q, m) = 1$  and  $\tau$  is the exponent to which  $q$  belongs modulo  $m$ . Then when  $P \leq \tau$  and  $d < m/m'$  we have

$$\left| \sum_{x=0}^{P-1} e^{\frac{2\pi i}{m} \frac{bq^x}{m}} \right| < \sqrt{\frac{m}{d}} \left( 1 + \ln \frac{m}{d} \right). \quad (19)$$

**Proof.** Consider the sum

$$\sigma(a) = \sum_{x=0}^{\tau-1} e^{\frac{2\pi i}{m} \left( \frac{aq^x}{m} + \frac{cx}{\tau} \right)},$$

where  $(a, m) = 1$  and  $c$  is an arbitrary integer. Since it is obvious that

$$\left\{ \frac{aq^{x+\tau}}{m} + \frac{c(x+\tau)}{\tau} \right\} = \left\{ \frac{aq^x}{m} + \frac{cx}{\tau} \right\},$$

then for any integer  $y$  we obtain

(1) According to (2), the two-digit numbers 01 and 10 and the three-digit numbers 010 and 101 belong to the period of  $1/3$ .

$$\sigma(a) = \sum_{x=0}^{\tau-1} e^{2\pi i \left[ \frac{aq^x + y}{m} + \frac{c(x+y)}{\tau} \right]},$$

and hence

$$|\sigma(a)| = \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{aq^y q^x}{m} + \frac{cx}{\tau} \right)} \right|.$$

But then

$$\tau |\sigma(a)|^2 = \sum_{y=1}^{\tau} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{aq^y q^x}{m} + \frac{cx}{\tau} \right)} \right|^2 \leq \sum_{y=1}^m \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{yq^x}{m} + \frac{cx}{\tau} \right)} \right|^2 = m\tau,$$

$$|\sigma(a)| \leq \sqrt{m}.$$

When  $(b, m) = 1$  the assertion of the lemma is obtained from this by the usual reduction of the estimate of the incomplete sum (19) to the estimate of the complete sum  $\sigma(b)$ :

$$\sum_{x=0}^{P-1} e^{2\pi i \frac{bq^x}{m}} = \frac{1}{\tau} \sum_{c=1}^{\tau} \sum_{y=0}^{P-1} e^{-2\pi i \frac{cy}{\tau} \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{bq^x}{m} + \frac{cx}{\tau} \right)}}, \quad (20)$$

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{bq^x}{m}} \right| \leq \max_{1 \leq c \leq \tau} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{bq^x}{m} + \frac{cx}{\tau} \right)} \right| (1 + \ln \tau) \leq \sqrt{m} (1 + \ln m).$$

Consider the case  $(b, m) = d$ , where  $1 \leq d < m/m'$ . Let  $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}$  be the canonical decomposition of  $m$  into prime factors and let  $d = p_1^{k_1} \dots p_s^{k_s}$  ( $0 \leq k_\nu \leq \alpha_\nu$ ;  $1 \leq \nu \leq s$ ). Since  $d < m/m'$  and, by (8),  $m/m' = p_1^{\alpha_1 - \beta_1} \dots p_r^{\alpha_r - \beta_r}$ , we have  $d \not\equiv 0 \pmod{p_1^{\alpha_1 - \beta_1} \dots p_r^{\alpha_r - \beta_r}}$ . Hence for at least one  $\nu$  ( $1 \leq \nu \leq r$ ) we have  $k_\nu < \alpha_\nu - \beta_\nu$ . But, as shown in [1] (Theorem 2), in this case we have

$$\sum_{x=0}^{\tau-1} e^{2\pi i \frac{bq^x}{m}} = 0.$$

Let  $\tau_d$  be the exponent to which  $q$  belongs modulo  $m/d$ . Then obviously

$$\sum_{x=0}^{\tau_d-1} e^{2\pi i \frac{bq^x}{m}} = \frac{\tau_d}{\tau} \sum_{x=0}^{\tau-1} e^{2\pi i \frac{bq^x}{m}} = 0. \quad (21)$$

Define  $P_d$  by the conditions

$$P \equiv P_d \pmod{\tau_d}, \quad 1 \leq P_d \leq \tau_d.$$

Then, using (21) and applying (20), we obtain the assertion of the lemma:

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{bq^x}{m}} \right| = \left| \sum_{x=0}^{P_d-1} e^{2\pi i \frac{bq^x}{m}} \right| \leq \sqrt{\frac{m}{d}} \left( 1 + \ln \frac{m}{d} \right).$$

**Theorem 3.** Suppose  $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}$ ,  $\alpha_\nu \geq 2$  ( $\nu = 1, \dots, s$ ) and  $P \leq \tau$ . Then for any  $n \geq 1$  and any  $n$ -digit number  $\delta_1 \dots \delta_n$  we have for any  $\epsilon > 0$ 

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = \frac{1}{q^n} P + O \left( m^{\frac{1}{2} + \epsilon} \right),$$

where the constant in the symbol  $O$  depends only on  $\epsilon$ .

**Proof.** Let the integers  $t$ ,  $b_1$  and  $b_2$  be defined by

$$0 \cdot \delta_1 \dots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[ \frac{tm}{q^n} \right], \quad h_2 = \left[ \frac{(t+1)m}{q^n} \right] \quad (22)$$

and let  $T_P(b_1, b_2)$  be the number of solutions of the congruence

$$aq^x \equiv y \pmod{m}, \quad 0 \leq x < P, \quad h_1 < y \leq h_2.$$

Since by (14)

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = T_P(h_1, h_2),$$

we obviously have

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = \frac{1}{m} \sum_{x=0}^{P-1} \sum_{y=h_1+1}^{h_2} \sum_{z=0}^{m-1} e^{\frac{2\pi i(\frac{aq^x-y}{m})z}{m}} = \frac{h_2 - h_1}{m} P + R, \quad (23)$$

where

$$\begin{aligned} |R| &\leq \frac{1}{m} \sum_{z=1}^{m-1} \left| \sum_{y=h_1+1}^{h_2} \theta^{-2\pi i \frac{yz}{m}} \right| \left| \sum_{x=0}^{P-1} e^{\frac{2\pi i \frac{azq^x}{m}}{m}} \right| \\ &\leq \sum_{z=1}^{m-1} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{\frac{2\pi i \frac{azq^x}{m}}{m}} \right| = \sum_{\substack{d|m \\ 1 \leq z < m}} \sum_{\substack{(z,m)=d}} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{\frac{2\pi i \frac{azq^x}{m}}{m}} \right|. \end{aligned} \quad (24)$$

But (19) implies that when  $d < m/m'$ 

$$\left| \sum_{x=0}^{P-1} e^{\frac{2\pi i \frac{azq^x}{m}}{m}} \right| < \sqrt{m} (1 + \ln m).$$

Using this estimate and applying a trivial estimate when  $d \geq m/m'$ , we obtain

$$\begin{aligned} |R| &\leq \sqrt{m} (1 + \ln m) \sum_{\substack{d|m \\ m' < d < m}} \sum_{\substack{(z,m)=d \\ 1 \leq z < m}} \frac{1}{z} + P \sum_{\substack{d|m \\ m' < d < m}} \sum_{\substack{(z,m)=d \\ 1 \leq z < m}} \frac{1}{z} \\ &\leq \sqrt{m} (1 + \ln m)^2 + \tau \sum_{\substack{d|m \\ m' < d < m}} \frac{1}{d} \sum_{\substack{1 \leq z_1 \leq \frac{m}{d}}} \frac{1}{z_1}. \end{aligned}$$

$$|R| \leq \sqrt{m}(1 + \ln m)^2 + C(\varepsilon) \tau \frac{m'}{m} (1 + \ln m) m^{\varepsilon/2}. \quad (25)$$

But by assumption  $\alpha_\nu \geq 2$  ( $\nu = 1, \dots, s$ ), and hence

$$\tau \frac{m'}{m} = \tau' < p_1 \dots p_s \leq \sqrt{m}.$$

Substituting this estimate into (25), we obtain

$$|R| \leq \sqrt{m}(\Gamma + \ln m)^2 + C(\varepsilon) m^{\frac{1}{2} + \frac{\varepsilon}{2}} (1 + \ln m) = O(m^{\frac{1}{2} + \frac{\varepsilon}{2}}).$$

From this, by virtue of (23) and (22), we obtain the assertion of the theorem:

$$N_P(\delta_1 \dots \delta_n; \frac{a}{m}) = \frac{1}{q^n} P + \left( \left\{ \frac{tm}{q^n} \right\} - \left\{ \frac{(t+1)m}{q^n} \right\} \right) \frac{P}{m} + R = \frac{1}{q^n} P + O(m^{\frac{1}{2} + \frac{\varepsilon}{2}}).$$

It is clear that the uniformity of digit distribution follows from this asymptotic formula only when we consider a sufficiently large part of the period and when the period of  $a/m$  is itself sufficiently large:  $m^{1/2+\varepsilon} < P < \tau$ . It is easy to show that the lower bound of the period will be guaranteed if we require, for example, that  $\alpha_\nu > 2\beta_\nu$  ( $\nu = 1, \dots, s$ ).

Indeed, let  $\alpha = \max_{1 \leq \nu \leq s} \alpha_\nu$ . Then

$$\begin{aligned} p_1 \dots p_s &\geq (p_1^{\alpha_1} \dots p_s^{\alpha_s})^{\frac{1}{\alpha}} = m^{\frac{1}{\alpha}}, \\ p_1^{\alpha_1-\beta_1} \dots p_s^{\alpha_s-\beta_s} &\geq p_1^{\frac{\alpha_1+1}{2}} \dots p_s^{\frac{\alpha_s+1}{2}} \geq m^{\frac{1}{2} + \frac{1}{2\alpha}}; \end{aligned}$$

hence

$$\tau = \tau' \frac{m}{m'} \geq p_1^{\alpha_1-\beta_1} \dots p_s^{\alpha_s-\beta_s} \geq m^{\frac{1}{2} + \frac{1}{2\alpha}}.$$

We now turn to the problem of digit distribution in the small part of the period. This problem is more difficult than the previous one, and its solution requires the use of significantly more complicated methods of estimating the corresponding trigonometric sums.

Suppose  $n \geq 2$ ,  $f(x, y) = \alpha_1 xy + \dots + \alpha_n x^n y^n$  and that for  $\nu = 1, \dots, n$  we have

$$\alpha_\nu = \frac{\alpha_\nu}{q_\nu} + \frac{\theta_\nu}{q_\nu^2}, \quad (\alpha_\nu, q_\nu) = 1, \quad |\theta_\nu| \leq 1.$$

Let  $S$  denote the double trigonometric sum:

$$S = \sum_{x,y=1}^p e^{2\pi i f(x,y)}. \quad (26)$$

The following lemma, a corollary of Theorem 1 of [2], will be needed for the estimation of these incomplete sums involving exponential functions.

**Lemma 3.** For any natural number  $k$ , the double trigonometric sum (26) satisfies the estimate

$$|S|^{2k^2} \leq (8k \sqrt{\ln 3Q})^n P^{2k(2k-1)} N_{k,n}(P) W,$$

where  $Q = \max_{1 \leq v \leq n} q_v$ ,  $W$  is defined by

$$W = \prod_{v=1}^n \min \left( P^v, \frac{P}{\sqrt{q_v}} + \sqrt{q_v} \right)$$

and  $N_{k,n}(P)$  is the number of solutions of the system of equations

$$x_1^v + \dots + x_k^v = y_1^v + \dots + y_k^v \quad (1 \leq v \leq n, 1 \leq x_j, y_j \leq P).$$

**Proof.** According to the corollary of Theorem 1 of [2] we have for the double sum

$$S(P_1, P_2) = \sum_{x=1}^{P_1} \sum_{y=1}^{P_2} e^{\pi i f(x, y)}$$

and any natural numbers  $k_1$  and  $k_2$  the estimate

$$|S(P_1, P_2)|^{4k_1 k_2} \leq (32 k_1 k_2)^n P_1^{2k_1(2k_2-1)} P_2^{2k_2(2k_1-1)} N_{k_1,n}(P_1) N_{k_2,n}(P_2) W_1,$$

where

$$W_1 = \prod_{v=1}^n \min \left[ P_1^v P_2^v, \left( \frac{P_1^v}{q^v} + 1 \right) (P_2^v + q_v \ln q_v) \right].$$

Take  $P_1 = P_2 = P$  and  $k_1 = k_2 = k$ . We then obtain

$$|S|^{4k^2} \leq (8k)^{2n} P^{4k(2k-1)} N_{k,n}^2(P) W_1,$$

where

$$W_1 \leq (\ln 3Q)^n \prod_{v=1}^n \min \left[ P^{2v}, \left( \frac{P^v}{q^v} + 1 \right)^2 q_v \right] \leq (\ln 3Q)^n W^2.$$

After obvious transformations we get the assertion of the lemma:

$$|S|^{2k^2} \leq (8k)^n P^{2k(2k-1)} N_{k,n}(P) \sqrt{W_1} \leq (8k \sqrt{\ln 3Q})^n P^{2k(2k-1)} N_{k,n}(P) W.$$

From now on we will assume that  $p$  is a prime,  $m = p^\alpha$  and that the quantities  $\beta$ ,  $\tau$  and  $\tau'$  are chosen in accordance with (7) and (9).

**Theorem 4.** Suppose  $(q, p) = 1$ ,  $(a, p) = 1$ ,  $\alpha > 12\beta$ ,  $\gamma = 1/3 \cdot 10^6$  and that  $r$  is defined by  $P^r = p^\alpha$ . If  $1.5 < r < \alpha/8\beta$ , then

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aqx}{p^\alpha}} \right| < 3P^{1-\frac{\gamma}{r^2}}.$$

**Proof.** Since the theorem is trivial when  $P \leq e^{2^{9}3^5r^2}$ , we will assume that  $P > e^{2^{9}3^5r^2}$ . Define integers  $s$  and  $n$  by the conditions

$$\frac{\alpha}{4r} - 1 < s \leq \frac{\alpha}{4r}, \quad \frac{\alpha}{s} - 1 \leq n < \frac{\alpha}{s}.$$

It is easy to verify that we then have

$$n > 5, \quad s > \beta, \quad p^s \leq P^{\frac{1}{4}}, \quad (8r)^3s > n^2\alpha, \quad p^s > n^{3^2n}, \quad n < s(p-1). \quad (27)$$

Indeed,

$$\begin{aligned} n &\geq \frac{\alpha}{4r} - 1 \geq 4r - 1 > 5, \quad s > \frac{\alpha}{4r} - 1 > 2\beta - 1 \geq \beta, \quad p^s \leq p^{\frac{\alpha}{4r}} = P^{\frac{1}{4}}, \\ (8r)^3s &\geq \left[ \frac{4r(s+1)}{\alpha} \right]^3 \left( \frac{\alpha}{s} \right)^2 \alpha > n^2\alpha, \quad p^s = P^{\frac{rs}{\alpha}} > e^{3^s \frac{(8r)^3s}{\alpha}} > e^{3^{s+n^2}} > n^{3^{s+n}}, \\ &n < 3^5n \ln n < s \ln p < s(p-1). \end{aligned}$$

Let us define the integers  $a_1, \dots, a_n$  by

$$n! (C_x^1 u p^s + \dots + C_x^n u^n p^{sn}) = a_1 p^s x + \dots + a_n p^{sn} x^n \quad (28)$$

and show that when  $(u, p) = 1$  there are no multiples of  $p^s$  among the  $a_\nu$ .

Indeed, comparing the coefficients of  $x^\nu$  we obtain

$$a_\nu p^{s\nu} \equiv \frac{n!}{\nu!} u^s p^{s\nu} \pmod{p^{s(\nu+1)}}, \quad a_\nu \equiv \frac{n!}{\nu!} u^s \pmod{p^s}.$$

Let  $p^{\alpha_\nu}$  be the highest power of  $p$  dividing  $n!/\nu!$ . Then, since  $n \leq s(p-1)$ , we have

$$\omega_\nu \leq \left[ \frac{n}{p} \right] + \left[ \frac{n}{p^2} \right] + \dots < \frac{n}{p-1} < s;$$

hence

$$(a_\nu, p^s) = p^{\omega_\nu}, \quad 0 \leq \omega_\nu < s, \quad \omega_n = 0. \quad (29)$$

Let  $\tau_s$  denote the exponent to which  $q$  belongs modulo  $p^s$ . Since  $s > \beta$ , by (9) we have

$$q^{\tau_s} = 1 + up^s, \quad (u, p) = 1, \quad \tau_s = \tau' p^{s-\beta} < p^s. \quad (30)$$

But then, noting that  $s(n+1) \geq \alpha$ , we have for any integer  $x \geq 0$ 

$$q^{\tau_s x} = (1 + up^s)^x = 1 + C_x^1 up^s + C_x^2 u^2 p^{2s} + \dots,$$

$$q^{\tau_s x} - 1 \equiv C_x^1 up^s + \dots + C_x^n u^n p^{sn} \pmod{p^\alpha}.$$

In view of (28), (30) and (27) it follows that

$$\begin{aligned} \left| \sum_{x=0}^{P-1} e^{\frac{aq^x}{p^\alpha}} \right| &\leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} \theta^{\frac{aq^x}{p^\alpha} \frac{\tau_s yz}{p^\alpha}} \right| + \tau_s p^{2s} \\ &\leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{\frac{aq^x (C_y^1 u p^{s+\dots+C_z^n} u^n p^{sn})}{p^\alpha}} \right| + p^{3s}, \\ &\leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{\frac{aq^x (a_1 p^s yz + \dots + a_n p^{sn} y^n z^n)}{n! p^\alpha}} \right| + P^3 \end{aligned}$$

Now, using (29), we obtain

$$\left| \sum_{x=0}^{P-1} e^{\frac{aq^x}{p^\alpha}} \right| \leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right| + P^{\frac{3}{4}}. \quad (31)$$

where

$$f_x(y,z) = \frac{aq^x (a_1 p^s yz + \dots + a_n p^{sn} y^n z^n)}{n! p^\alpha} = \frac{b_1}{q_1} yz + \dots + \frac{b_n}{q_n} y^n z^n, \quad (32)$$

$$p^{\alpha-vs-\omega_v} \leq q_v \leq n! p^{\alpha-vs-\omega_v}, \quad (b_v, q_v) = 1 \quad (v = 1, 2, \dots, n).$$

To estimate the double sum appearing on the right-hand side of (31) we use Lemma 3:

$$\begin{aligned} \left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right|^{2k^2} &\leq (8k \sqrt{\ln(n! p^\alpha)})^n p^{2sk(2k-1)} N_{k,n}(p^s) W, \\ W &= \prod_{v=1}^n \min \left( p^{vs}, \frac{p^{vs}}{\sqrt{q_v}} + \sqrt{q_v} \right). \end{aligned} \quad (33)$$

Since  $sn < \alpha \leq s(n+1)$ , it follows by (29) that when  $v \geq (n+1)/2$  we have

$$q_v \leq n! p^{\alpha-vs} \leq n! p^{vs}, \quad q_v \geq p^{\alpha-vs-\omega_v} \geq \max(1, p^{(n-v-1)s});$$

hence

$$\begin{aligned}
 \Psi &\leq (2n!)^n \prod_{1 \leq v \leq \frac{n}{2}} p^{vs} \prod_{\substack{\frac{n}{2} < v \leq n \\ \frac{n}{2} < v < n}} \frac{p^{vs}}{V^{\frac{n}{q_v}}} \\
 &\leq (2n!)^n p^{\frac{s(n+1)}{2}} \prod_{\substack{\frac{n}{2} < v < n}} p^{-s \frac{n-v-1}{2}} \leq 2n^2 p^{\frac{s(n+1)}{2} - s \frac{(n-2)(n-4)}{8}}.
 \end{aligned} \tag{34}$$

But, as shown in [3] (Russian p. 491), it follows from Vinogradov's theorem of the mean that when  $n > 5$ ,  $k = 5n^2$  and  $P_1 > n^{3^5 n}$  we have

$$N_{k,n}(P_1) \leq (10n^2)^{10n^2} 3^{50^{1/3}} P_1^{2k - \frac{n(n+1)}{2} + \frac{n^2}{64}}.$$

Since, by (27),  $n > 5$  and  $p^s > n^{3^5 n}$ , when  $k = 5n^2$  and  $P_1 = p^s$  it follows that

$$N_{k,n}(p^s) \leq 3^{59n^3} p^{2sk - s \frac{n(n+1)}{2} + \frac{sn^2}{64}}. \tag{35}$$

Now, using the inequality

$$(8k \sqrt{\ln n!} p^\alpha)^n < (40n^2)^n (\ln p^{2sn})^{\frac{n}{2}} < n^2 p^{\frac{sn^2}{360}},$$

we obtain from (33), (34) and (35) that

$$\begin{aligned}
 \left| \sum_{y, z=1}^{p^s} e^{2\pi i f_x(y, z)} \right|^{2k^2} &\leq 2n^2 n^2 \cdot 3^{59n^3} p^{4sk^2 + \frac{sn^2}{64} + \frac{sn^2}{360} - s \frac{(n-2)(n-4)}{8}}, \\
 \left| \sum_{y, z=1}^{p^s} e^{2\pi i f_x(y, z)} \right| &\leq 3^{\frac{30n^3}{k^2}} p^{2s - \frac{sn^2}{214k^2}} < 2p^{2s - \frac{s}{5350n^2}}.
 \end{aligned}$$

Finally, since  $(sr)^3 s > n^2 \alpha$ , we have

$$p^{\frac{s}{n^2}} = P^{\frac{rs}{\alpha n^2}} > P^{\frac{1}{512r^2}},$$

and we obtain from (31) the assertion of the theorem:

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{p^\alpha}} \right| \leq 2Pp^{-\frac{s}{5350n^2}} + P^{\frac{3}{4}} < 3P^{1-\frac{1}{3 \cdot 10^4 r^2}}.$$

We remark, without going into the details, that for sufficiently large  $\alpha$  this estimate, complemented by that of Lemma 2, is nontrivial for all  $P$  greater than values comprising a very small part of the period  $r$ . In particular, for any fixed  $\epsilon \in (0, 1)$  we can find constants  $\gamma_1 > 0$  and  $\alpha_0 = \alpha_0(\beta, \epsilon)$  such that for  $\alpha > \alpha_0$  and any  $P > r^\epsilon$  we have

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{p^\alpha}} \right| < 3P^{1-\gamma_1 \epsilon^2}.$$

It is also easy to verify that the smallest values of  $P$  for which the estimate of Theorem 4 can be nontrivial are of order  $e^{M \ln 2/3r}$ , where  $M \leq 165$  is some absolute constant.

**Theorem 5.** Suppose  $(a, p) = 1$ ,  $(q, p) = 1$ ,  $\alpha > 16\beta$ ,  $\gamma = 1/3 \cdot 10^6$  and that  $r$  is defined by  $P^r = p^\alpha$ . If  $2 < r < \alpha/8\beta$ , then for any  $n \geq 1$  and any  $n$ -digit number  $\delta_1 \cdots \delta_n$  we have

$$N_P \left( \delta_1 \cdots \delta_n; \frac{a}{p^\alpha} \right) = \frac{1}{q^n} P + O(rP^{1-\frac{\gamma}{r^2}} \ln P).$$

**Proof.** As in the proof of Theorem 3, we define integers  $t$ ,  $b_1$  and  $b_2$  by

$$0 \cdot \delta_1 \cdots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[ \frac{tp^\alpha}{q^n} \right], \quad h_2 = \left[ \frac{(t+1)p^\alpha}{q^n} \right]. \quad (36)$$

Then, putting  $m = p^\alpha$  in (23), we obtain

$$N_P \left( \delta_1 \cdots \delta_n; \frac{a}{p^\alpha} \right) = \frac{h_2 - h_1}{p^\alpha} P + R, \quad (37)$$

where, by (24),  $R$  satisfies the estimate

$$|R| \leq \sum_{z=1}^{p^{\alpha-1}} \frac{1}{z} \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{azq^x}{p^\alpha}} \right| = \sum_{v=0}^{\alpha-1} \sum_{(z,p^\alpha)=p^v} \frac{1}{z} \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{azq^x}{p^\alpha}} \right|.$$

Putting  $z = p^v z_1$ , we obtain

$$|R| \leq \sum_{v=0}^{\alpha-1} \frac{1}{p^v} \sum_{\substack{(z_1,p)=1 \\ 1 \leq z_1 < p^{\alpha-v}}} \frac{1}{z_1} \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{az_1 q^x}{p^{\alpha-v}}} \right|.$$

Since by assumption  $P^r = p^\alpha$  and  $2 < r < \alpha/8\beta$ , it follows, putting  $r_v = r(\alpha - v)/\alpha$ , that when  $v < \alpha/4$  we have

$$P^{r_v} = p^{\alpha-v}, \quad 1:5 < r_v < \frac{\alpha-v}{8\beta},$$

and therefore, in view of Theorem 4,

$$\left| \sum_{x=0}^{p-1} e^{2\pi i \frac{az_1 q^x}{p^{\alpha-v}}} \right| < 3P^{1-\frac{\gamma}{r^2}} < 3P^{1-\frac{\gamma}{r^2}}.$$

Using this estimate and applying a trivial estimate when  $v \geq \alpha/4$ , we obtain

$$\begin{aligned} |R| &\leq 3P^{1-\frac{\gamma}{r^2}} \sum_{0 \leq v < \frac{\alpha}{4}} \frac{1}{p^v} \sum_{z_1=1}^{p^{\alpha-v}} \frac{1}{z_1} + P \sum_{\frac{\alpha}{4} \leq v < \alpha} \frac{1}{p^v} \sum_{z_1=1}^{p^{\alpha-v}} \frac{1}{z_1} \\ &\leq (6P^{1-\frac{\gamma}{r^2}} + 2Pp^{-\frac{\alpha}{4}})(1 + \ln p^\alpha) = O(rP^{1-\frac{\gamma}{r^2}} \ln P). \end{aligned}$$

This, by virtue of (36) and (37), implies the assertion of the theorem:

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{p^\alpha} \right) = \frac{1}{q^n} P + \left( \left\{ \frac{tp^\alpha}{q^n} \right\} - \left\{ \frac{(t+1)p^\alpha}{q^n} \right\} \right) \frac{P}{p^\alpha} + R$$

$$= \frac{1}{q^n} P + O \left( rP^{1-\frac{\gamma}{r^2}} \ln P \right).$$

Received 26/MAY/72

#### BIBLIOGRAPHY

1. 1. N. M. Korobov, *Trigonometric sums with exponential functions, and the distribution of periodic fractions*, Mat. Zametki 8 (1970), 641–652 = Math. Notes 8 (1970), 831–837. MR 43 #6165.
2. 2. ———, *Double trigonometric sums and their applications to the estimation of rational sums*, Mat. Zametki 6 (1969), 25–34 = Math. Notes 6 (1969), 472–478. MR 42 #3041.
3. 3. K. Prachar, *Primzahlverteilung*, Springer-Verlag, Berlin, 1957; Russian transl., ‘‘Mir’’, Moscow, 1967. MR 19, 393; 41 #8358.

Translated by G. A. KANDALL