# A NOTE ON LAURENT'S PAPER ON LINEAR FORMS IN TWO LOGARITHMS: THE ARGUMENT OF AN ALGEBRAIC POWER

### TOMOHIRO YAMADA\*

ABSTRACT. In this note, we use Laurent's lower bound for linear forms in two logarithms in [L2] to give an improved lower bound for the argument of a power of a given algebraic number which has absolute value one but is not a root of unity.

# 1. Introduction

Since Baker [B1, B2] found lower bounds for linear forms in logarithms

$$(1.1) b_1 \log \alpha_1 + b_2 \log \alpha_2 + \dots + b_n \log \alpha_n$$

with  $\alpha_i$  complex algebraic numbers and  $b_i$  integers, many authors such as Matveev [M] have given improved lower bounds for linear forms in logarithms of algebraic numbers.

Lower bounds for linear forms in two logarithms

$$\Lambda = b_2 \log \alpha_2 - b_1 \log \alpha_1,$$

with  $\alpha_1, \alpha_2$  two complex algebraic numbers and  $b_1, b_2$  two positive integers had already been given by Gel'fond [G] and several authors such as Laurent [L1, L2] and Laurent, Mignotte and Nesterenko [LMN] have given improved lower bounds.

For any algebraic number  $\alpha$  of degree d over  $\mathbb{Q}$ , we define the absolute logarithmic height of  $\alpha$  by

(1.3) 
$$h(\alpha) = \frac{1}{d} \left( \log|a| + \sum_{i=1}^{d} \log \max\{1, \left|\alpha^{(i)}\right|\} \right),$$

where a is the leading coefficient of the minimal polynomial of  $\alpha$  over  $\mathbb{Z}$  and  $\alpha^{(i)} (i = 1, ..., d)$  denote the conjugates of  $\alpha$  in complex numbers.

As an application of their lower bound for linear forms in two logarithms, Laurent, Mignotte and Nesterenko [LMN, Théorème 3] gave an lower bound for this special logarithmic form

$$\Lambda_0 = b_2 \log \alpha - b_1 \pi i,$$

<sup>2020</sup> Mathematics Subject Classification. 11J86.

Key words and phrases. linear form in two logarithms, power of algebraic numbers.

where α is an algebraic number of absolute value one but not a root of unity, log α takes the principal branch, and b1, b<sup>2</sup> are positive integers. Putting

(1.5) 
$$D = [\mathbb{Q}(\alpha) : \mathbb{Q}]/2,$$

$$a = \max\{20, 10.98 |\log \alpha| + 2Dh(\alpha)\},$$

$$h = \max\{17, \sqrt{D}/10, D(\log(b_1/2a + b_2/68.9) + 2.35) + 5.03\},$$

we have

$$|\Lambda_0| \ge -8.87ah^2$$

We note that the quantity h here is denoted by H in [\[LMN\]](#page-9-4). We use h in order to be consistent with the notation [\[L2\]](#page-9-0).

.

.

Later, Laurent [\[L2\]](#page-9-0) obtained the stronger lower bound for general linear forms in two logarithms in the following form:

<span id="page-1-0"></span>Theorem 1.1. Let Λ = b<sup>2</sup> log α<sup>2</sup> − b<sup>1</sup> log α<sup>1</sup> be a linear form of two logarithms with b1, b<sup>2</sup> positive integers and α1, α<sup>2</sup> complex algebraic numbers. Put D = [Q(α1, α2) : Q]/[R(α1, α2) : R].

Let K be an integer ≥ 2 and L, R1, R2, S1, S<sup>2</sup> be positive integers. Let ρ and µ be real numbers with ρ > 1 and 1/3 ≤ µ ≤ 1. Put

(1.7) 
$$R = R_1 + R_2 - 1, S = S_1 + S_2 - 1, N = KL, g = \frac{1}{4} - \frac{N}{12RS},$$
$$\sigma = \frac{1 + 2\mu - \mu^2}{2}, b = \frac{(R - 1)b_2 + (S - 1)b_1}{2} \left(\prod_{k=1}^{K-1} k!\right)^{-2/(K^2 - K)}$$

Let a1, a<sup>2</sup> be positive real numbers such that

<span id="page-1-1"></span>
$$(1.8) a_i \ge \rho |\log \alpha_i| - \log |\alpha_i| + 2Dh(\alpha_i)$$

for i = 1, 2. Assume that

<span id="page-1-3"></span>(1.9) 
$$\#\{\alpha_1^r \alpha_2^s : 0 \le r < R_1, 0 \le s < S_1\} \ge L, \\ \#\{rb_2 + sb_1 : 0 \le r < R_2, 0 \le s < S_2\} > (K-1)L$$

and

<span id="page-1-2"></span>(1.10) 
$$K(\sigma L - 1) \log \rho - (D + 1) \log N - D(K - 1) \log b - gL(Ra_1 + Sa_2) > \epsilon(N),$$
  
where  $\epsilon(N) = 2 \log(N!N^{-N+1}(e^N + (e-1)^N))/N.$ 

Then |Λ ′ | > ρ−µKL, where

(1.11) 
$$\Lambda' = \Lambda \max \left\{ \frac{LSe^{LS|\Lambda|/(2b_2)}}{2b_2}, \frac{LRe^{LR|\Lambda|/(2b_1)}}{2b_1} \right\}.$$

However, Laurent has not given an improved lower bound for the special logarithmic form Λ0. Among two-logarithmic forms, this special form may be of some interest and improving lower bounds for this logarithmic form may have some applications. The purpose of this note is to deduce an improved lower bound for the special logarithmic form Λ<sup>0</sup> from Theorem [1.1.](#page-1-0)

<span id="page-2-0"></span>Theorem 1.2. Let

(1.12) 
$$\Lambda_1 = b_2 \log \alpha - \frac{b_1 \pi i}{2},$$

where  $b_1, b_2$  are nonzero integers and  $\alpha$  is an complex algebraic number of absolute value one but not a root of unity. Put

(1.13) 
$$a = 9\pi + 2Dh(\alpha), \quad b' = \frac{|b_1|}{a} + \frac{|b_2|}{9\pi}, \quad D = \frac{[\mathbb{Q}(\alpha) : \mathbb{Q}]}{2},$$
$$h = \max\{17, D, D(\log b' + 2.96) + 0.01\}.$$

<span id="page-2-1"></span>Then.

(1.14) 
$$\log |\Lambda_1| > -(2.76701a + 0.12945)h^2.$$

Moreover, taking  $h' = \max\{1000, D, D(\log b' + 2.96) + 0.01\}$ , we have

<span id="page-2-2"></span>(1.15) 
$$\log |\Lambda_1| > -(1.86151a + 0.00143)h'^2.$$

Recently, combining Theorem 1.2 and three-logarithmic forms, the author [Y] proved that there exist only finitely many three-term Machin-type formulae for integer multiples of  $\pi/4$  which are non-degenerate (i.e. not derived from two-term Machin-type formulae) and gave explicit upper bounds for the sizes of the variables.

It immediately follows from Theorem 1.2 that if  $\alpha$  is a complex algebraic number of absolute value one and positive real part but not a root of unity, n is a nonzero integer, then, using the same notation as in Theorem 1.2 with  $b_1$  the nearest integer to  $2n |\arg \alpha|/\pi$  and  $b_2 = n$ ,

(1.16) 
$$\log |\arg(\alpha^n)| > -\min\{(2.76701a + 0.12945)h^2, (1.86151a + 0.00143)h'^2\},$$
  
where the argument  $\arg z$  is taken from the range  $-\pi < \arg z \le \pi$ .

We used PARI-GP [PARI] for our calculations. Our script can be downloaded from

https://drive.google.com/file/d/1HYTuCuveIHwgs84hiy8R4\_qBacnkBBPO/.

## 2. Preliminaries to the proof

We note that we work with a slightly generalized form  $\Lambda_1$  rather than  $\Lambda_0$ .

We begin by noting that we may assume that  $b_2 > 0$ . Moreover, we may assume that  $\alpha$  has positive imaginary part by changing  $\alpha$  into  $\overline{\alpha}$  if necessary.

For now, we limit ourselves that  $\log \alpha$  takes its principal value. Taking the assumption made above, we have  $0 < \operatorname{Im} \log \alpha < \pi$ . We see that  $b_1, b_2 > 0$  since if  $b_1$  and  $b_2$  have opposite signs, then  $|\Lambda_1| \ge \pi/2$  and Theorem 1.2 immediately follows. Moreover, we limit ourselves in the case  $\operatorname{Re} \alpha > 0$  and therefore we have  $0 < \operatorname{Im} \log \alpha < \pi/2$  and  $b_1, b_2$  are positive integers. Indeed, it is easy to prove Theorem 1.2 in the general case once we prove Theorem 1.2 for  $\operatorname{Re} \alpha > 0$  and  $0 < \operatorname{Im} \log \alpha < \pi/2$  as we shall see later.

If  $d = \gcd(b_1, b_2) > 1$ , then we divide  $b_i$ 's by d to have another logarithmic form  $\Lambda_1/d = (b_2/d)\log\alpha - (b_1/d)\pi i/2$ . If Theorem 1.2 holds for  $|\Lambda_1/d|$ , then this would give the desired lower bound for  $|\Lambda_1|$ . Thus we may assume that  $\gcd(b_1, b_2) = 1$ .

Moreover, we may assume that  $b' > 5.52h^2$ . Indeed, if  $b' \le 5.52h^2$ , then, after observing that  $ah > 153.85\pi > 480$  and  $D \log 2 < h \log 2 < 0.002ah^2$ , Liouville's inequality in the form of Exercise 3.6.b in p. 109 of [W] gives

(2.1) 
$$\log |\Lambda_1| \ge -b' Dh(\alpha) - D \log 2 > -2.76ah^2 - D \log 2 > -2.762ah^2$$
.

We set

<span id="page-3-1"></span>(2.2) 
$$\mu = 0.59, \quad \rho = 18, \quad \alpha_1 = i, \quad \alpha_2 = \alpha, \\ a_1 = \frac{\rho \pi}{2}, \quad a_2 = \frac{\rho \pi}{2} + 2Dh(\alpha) = a \ge a_1.$$

We see that  $\alpha_i$ 's and  $a_i$ 's satisfy the condition (1.8) in Theorem 1.1 since we have assumed that  $\log \alpha = \kappa i$  with  $0 < \kappa < \pi/2$ .

According to p.336, (8) and succeeding formulae of [L2], we put

<span id="page-3-0"></span>(2.3) 
$$\sigma = \frac{1 + 2\mu - \mu^2}{2} = 0.91595, \quad \lambda = \sigma \log \rho = 2.647436 \cdots, \\ H = \frac{h}{\lambda} + \frac{1}{\sigma}, \quad L_0 = H + \sqrt{H^2 + \frac{1}{4}}, \quad L = \left| L_0 + \frac{1}{2} \right|,$$

and  $k=(v_1(L)+\sqrt{v_1(L)^2+4v_0(L)v_2(L)})^2/(2v_2(L))^2$  to be the positive real number such that  $\sqrt{k}$  satisfies the quadratic equation  $v_2(L)k-v_1(L)\sqrt{k}-v_0(L)=0$ , where

$$(2.4) v_0(x) = \frac{1}{4a_1} + \frac{4}{3a_2} + \frac{x}{12a_1}, v_1(x) = \frac{x}{3}, v_2(x) = \lambda(x - H).$$

We note that  $v_0(x), v_1(x), v_2(x)$  correspond to W, V, U in p. 336, l.5 of [L2] respectively. Moreover, as in (7.1) of [LMN] and p.336, l.10-11 of [L2], we set

(2.5) 
$$K = 1 + \lfloor kLa_1a_2 \rfloor, \quad R_1 = 4, \quad S_1 = \left\lfloor \frac{L+3}{4} \right\rfloor,$$
$$R_2 = 1 + \left\lfloor \sqrt{(K-1)La_2/a_1} \right\rfloor, \quad S_2 = 1 + \left\lfloor \sqrt{(K-1)La_1/a_2} \right\rfloor.$$

We see that  $L^{\pm} = L_0 \pm 1/2$  satisfies the quadratic equation  $(L^{\pm})^2 - 2L_0(L^{\pm} - H) = 0$  and therefore  $(L^{\pm})^2/(L^{\pm} - H) = 2L_0$ . Moreover, we can easily see that  $L^- < 2H < L^+$  and the function  $x^2/(x - H)$  takes its minimum at x = 2H and is monotone below and above x = 2H. Hence, we obtain

<span id="page-3-3"></span>(2.6) 
$$\frac{L^2}{L-H} \le \frac{(L^{\pm})^2}{L^{\pm}-H} = 2L_0$$

and

<span id="page-3-2"></span>(2.7) 
$$\sqrt{k} > \frac{v_1(L)}{v_2(L)} = \frac{L}{3\lambda(L-H)} > \frac{L^+}{3\lambda(L^+-H)} > 0.2437.$$

Since both v0(x)/v2(x) and v1(x)/v2(x) are clearly decreasing for x > H, we have

(2.8) 
$$\sqrt{k} < \frac{v_1(L^-)}{2v_2(L^-)} + \sqrt{\left(\frac{v_1(L^-)}{2v_2(L^-)}\right)^2 + \frac{v_0(L^-)}{v_2(L^-)}} < 0.2795.$$

Moreover, we have

<span id="page-4-1"></span>(2.9) 
$$H > 7.5, 15 \le L \le L_0 + \frac{1}{2} < 0.92h, K > kLa_1a_2 > 712.$$

Indeed, since h ≥ 17, [\(2.3\)](#page-3-0) immediately gives H > 7.5, L<sup>0</sup> > 15, and L ≥ 15. We observe that (L<sup>0</sup> + 1/2)/h is monotonically decreasing for h ≥ 17. Hence, (L<sup>0</sup> + 1/2)/h < 0.92 for h ≥ 17. Combining the fact that L ≥ 15 with [\(2.2\)](#page-3-1) and [\(2.7\)](#page-3-2), we have kLa1a<sup>2</sup> > 15(0.2437 × 9π) <sup>2</sup> > 712.

We see that

(2.10) 
$$\sqrt{k}L = \frac{L^2}{6U} + \frac{1}{2}\sqrt{\left(\frac{L^2}{3U}\right)^2 + \frac{L^3}{3a_1U} + \left(\frac{1}{a_1} + \frac{16}{3a_2}\right)\frac{L^2}{U}},$$

where U = λ(L − H). Using [\(2.6\)](#page-3-3) and then recalling from [\(2.2\)](#page-3-1) that a<sup>2</sup> ≥ a1, we have

(2.11) 
$$\sqrt{k}L \le \frac{L_0}{3\lambda} + \sqrt{\left(\frac{L_0}{3\lambda}\right)^2 + \frac{2L_0}{\lambda}\left(\frac{19 + L^+}{12a_1}\right)} < 0.239537h.$$

# <span id="page-4-2"></span>3. Confirmation of the conditions of Theorem [1.1](#page-1-0)

In this section, we shall confirm the conditions of Theorem [1.1.](#page-1-0)

In order to obtain an upper bound for gL(Ra<sup>1</sup> + Sa2), we follow the proof of Lemme 9 of [\[LMN\]](#page-9-4). We begin by quoting the upper bound

<span id="page-4-0"></span>
$$(3.1) \ gL(Ra_1 + Sa_2) \le \frac{L}{4}(R_1a_1 + S_1a_2) + \frac{L^{3/2}\sqrt{(K-1)a_1a_2}}{2} - \frac{KL^2}{12}\left(\frac{a_1}{S} + \frac{a_2}{R}\right)$$
 from (5.19) of [LMN].

As in [\[LMN\]](#page-9-4), using the identity <sup>1</sup> <sup>x</sup>+<sup>y</sup> = 1 <sup>x</sup> − y <sup>x</sup><sup>2</sup> + y 2 x2(x+y) , we obtain

(3.2) 
$$\frac{1}{R} > \frac{1}{R_1 + \sqrt{(K-1)La_2/a_1}} = \frac{1}{\sqrt{(K-1)La_2/a_1}} - \frac{R_1}{(K-1)La_2/a_1} + \frac{a_1 R_1^2}{(K-1)La_2(R_1 + \sqrt{(K-1)La_2/a_1})}$$

and

(3.3) 
$$\frac{1}{S} > \frac{1}{S_1 + \sqrt{(K-1)La_1/a_2}} = \frac{1}{\sqrt{(K-1)La_1/a_2}} - \frac{S_1}{(K-1)La_1/a_2} + \frac{a_2S_1^2}{(K-1)La_1(S_1 + \sqrt{(K-1)La_1/a_2})}.$$

These lower bounds yield that

$$(3.4) KL^{2}\left(\frac{a_{1}}{S} + \frac{a_{2}}{R}\right) > (K-1)L^{2}\left(\frac{a_{1}}{S} + \frac{a_{2}}{R}\right)$$

$$> 2L^{3/2}\sqrt{(K-1)a_{1}a_{2}} - L(R_{1}a_{1} + S_{1}a_{2}) + \frac{a_{2}LS_{1}^{2}}{S_{1} + \sqrt{(K-1)La_{1}/a_{2}}}$$

$$+ \frac{a_{1}LR_{1}^{2}}{R_{1} + \sqrt{(K-1)La_{2}/a_{1}}}.$$

Now, (3.1) gives

<span id="page-5-0"></span>
$$gL(Ra_1 + Sa_2) < \frac{L}{3}(R_1a_1 + S_1a_2) + \frac{L^{3/2}\sqrt{(K-1)a_1a_2}}{3}$$

$$-\frac{a_2LS_1^2}{12(S_1 + \sqrt{(K-1)La_1/a_2})}$$

$$-\frac{a_1LR_1^2}{12(R_1 + \sqrt{(K-1)La_2/a_1})}.$$

Recalling that  $R_1 = 4$ ,  $S_1 = \lfloor (L+3)/4 \rfloor \geq L/4$  and  $K-1 < kLa_1a_2$ , we have

$$gL(Ra_1 + Sa_2) < \frac{L}{3} \left( 4a_1 + \frac{a_2(L+3)}{4} \right) + \frac{\sqrt{k}L^2 a_1 a_2}{3}$$

$$- \frac{a_2 L^2}{48 + 192a_1 \sqrt{k}} - \frac{4a_1 L}{12 + 3a_2 L \sqrt{k}}$$

$$< \left( \frac{\sqrt{k}}{3} + \frac{1}{12a_1} \right) a_1 a_2 L^2 + \left( \frac{4}{3}a_1 + \frac{a_2}{4} \right) L.$$

Now we follow the proof of Lemme 10 of [LMN]. We put  $\delta_1 = 0.044$ . From (2.7) and (2.9), we see that

(3.7) 
$$\frac{R_1 - 1}{R_2 - 1} < \frac{3}{\sqrt{(K - 1)La_2/a_1 - 1}} < 0.03 < \delta_1$$

and

(3.8) 
$$\frac{S_1 - 1}{S_2 - 1} < \frac{S_1}{S_2} < \frac{1 + 3/L}{4a_1\sqrt{k}} \sqrt{\frac{K}{K - 1}} < 0.044 = \delta_1.$$

Hence, we have

(3.9) 
$$\log b < \log b' + \frac{3}{2} + \log \left( \frac{1 + \delta_1}{2\sqrt{k}} \right) + f_1(K) - \frac{\log(2\pi K/\sqrt{e})}{K - 1},$$

where

(3.10) 
$$f_1(x) = \frac{1}{2} \log \left( \frac{x}{x-1} \right) + \frac{\log x}{6x(x-1)} + \frac{\log(x/(x-1))}{x-1}.$$

(2.9) implies that  $f_1(K) < f_1(712) < 0.00072$ . Moreover, it follows from (2.7) that  $f_2(K) := f_1(K) + 3/2 + \log((1 + \delta_1)/2\sqrt{k}) < 2.96$  and therefore

<span id="page-5-1"></span>(3.11) 
$$\log b < \frac{h - \delta_2}{D} - \frac{\log(2\pi K/\sqrt{e})}{K - 1},$$

where we put  $\delta_2 = 0.01$ .

From (3.5) and (3.11), we see that the left of (1.10) is at least

$$KL\lambda - K\log\rho - (D+1)\log(KL) - (K-1)(h-\delta_2) + D\log(2\pi K/\sqrt{e})$$

$$-\left(\frac{\sqrt{k}}{3} + \frac{1}{12a_1}\right)a_1a_2L^2 + \left(\frac{4}{3}a_1 + \frac{a_2}{4}\right)L$$

$$(3.12) > \left(L\left(k\lambda - \frac{\sqrt{k}}{3} - \frac{1}{12a_1}\right) - k\lambda H - \frac{1}{4a_1} - \frac{4}{3a_2}\right)La_1a_2$$

$$+ \delta_2(K-1) + h + D\log(2\pi K/\sqrt{e}) - (D+1)\log(KL)$$

$$= \Phi La_1a_2 + \Theta,$$

say. We can easily see that  $\Phi = v_2(L)k - v_1(L)\sqrt{k} - v_0(L) = 0$  and therefore

$$(3.13) K(\sigma L - 1) \log \rho - (D + 1) \log N - D(K - 1) \log b - gL(Ra_1 + Sa_2) > \Theta.$$

Now we would like to show that  $\Theta > \epsilon(N)$ . Our argument is similar to the argument in Section 3.2.2 of [L2]. Observing that  $h - \delta_2 > D(f_2(K) + \log b')$ , we have  $\Theta \geq (D - 1)\Theta_0 + \Theta_1$ , where

(3.14) 
$$\Theta_0 = \log b' + f_2(K) - \log L + \log(2\pi/\sqrt{e}), \\ \Theta_1 = \delta_2 K - \log K - 2\log L + \log b' + f_2(K) + \log(2\pi/\sqrt{e}).$$

We recall the assumption that  $b' > 5.52h^2$  and we see that  $L \le L^+ < h$  from (2.9). Thus we obtain

(3.15) 
$$\Theta_0 > \log(5.52h) + f_2(K) + \log(2\pi/\sqrt{e}) > 0$$

and

$$(3.16) \Theta_1 > \log 4 + \delta_2 K - \log K + f_2(K) + \log(2\pi/\sqrt{e}) > \delta_2 K - \log K > 0.004.$$

On the other hand, (2.9) gives that N = KL > 10000 and, using Stirling's formula in the form given in Section II.9 of [F] or [R] we have  $\epsilon(N) < \epsilon(10000) < 0.003$ . This implies that our values for  $k, L, R_1, S_1, R_2, S_2$  satisfy (1.10).

Now we shall confirm (1.9). Since  $\alpha_2 = \alpha$  is not a root of unity,  $\alpha_1^r \alpha_2^s$  ( $0 \le r \le 3, 0 \le s \le S_1 - 1$ ) take  $4S_1 \ge L$  different values and therefore the former part of (1.9) holds.

It follows from (2.11) that  $R_2-1<\sqrt{(K-1)La_2/a_1}<\sqrt{k}La_2< a_2h/4<2a_2h^2$  and, similarly,  $S_2-1< a_1h/4<2a_1h^2$ . Since we have assumed that  $b'>5.52h^2$ ,  $b_1>2a_2h^2>R_2-1$  or  $b_2>2a_1h^2>S_2-1$ .

Thus we can see that  $R_2-1 < b_1$  or  $S_2-1 < b_2$ . If we have  $r_1b_2-s_1b_1 = r_2b_2-s_2b_1$  for some integers  $r_1, r_2, s_1, s_2$  with  $0 \le r_1, r_2 \le R_2-1, 0 \le s_1, s_2 \le S_2-1$ , then  $(r_1-r_2)b_2 = (s_1-s_2)b_1$  and  $|r_1-r_2| \le R_2-1, |s_1-s_2| \le S_2-1$ . Since we have assumed that  $\gcd(b_1,b_2)=1$ ,  $r_1 \equiv r_2 \pmod{b_1}$  and  $s_1 \equiv s_2 \pmod{b_2}$ . If  $R_2-1 < b_1$ , then  $r_1=r_2$ . If  $S_2-1 < b_2$ , then  $s_1=s_2$ . Hence, we must have  $r_1=r_2$  and  $s_1=s_2$ . This yields that  $rb_2-sb_1$  ( $0 \le r \le R_2-1, 0 \le s \le S_2-1$ ) take  $R_2S_2 > (K-1)L$  different values. Hence, the latter part of (1.9) also holds.

Thus we have confirmed that Theorem 1.1 holds with our choice of parameters.

# 4. Computation of the constants

Now we apply Theorem 1.1 to obtain  $\log |\Lambda'_1| > -\mu K L \log \rho$ , where

(4.1) 
$$\Lambda_1' = \Lambda_1 \max \left\{ \frac{LSe^{LS|\Lambda_1|/(2b_2)}}{2b_2}, \frac{LRe^{LR|\Lambda_1|/(2b_1)}}{2b_1} \right\}.$$

<span id="page-7-0"></span>By (2.7) and (2.11), we have

$$(4.2) KL < L(1+kLa_1a_2) < kL^2\left(a_1a_2 + \frac{1}{kL}\right) < 0.057378(a_1a_2 + 1.12253)h^2.$$

Thus, recalling that  $a_1 = \rho \pi/2$  and  $a_2 = a$  from (2.2), we obtain  $KL < (1.62233a + 0.064409)h^2$ . Combined with the values of  $\mu$  and  $\rho$  in (2.2) again, we obtain  $\mu KL \log \rho < (2.7666a + 1.0984)h^2$ . Now Theorem 1.1 gives

(4.3) 
$$\log |\Lambda_1'| > -(2.7666a + 1.0984)h^2 > -2.7705ah^2.$$

<span id="page-7-1"></span>We may assume that  $\log |\Lambda_1| < -(2.7666a + 1.0984)h^2$ . We see that

$$(4.4) R < \frac{L+3}{4} + \sqrt{kLa_2} < 0.75 + 0.23h + 0.239537ha < 0.25ah$$

and  $S < 4 + \sqrt{k}La_1 < 4 + 0.239537ha_1 < 0.248ah$ . Thus, we obtain  $LR, LS < 0.23ah^2$ .

<span id="page-7-2"></span>We observe that  $\log(x)/x$  is monotonically decreasing for x > e and

$$(4.5) \qquad \log(ah^2) = \log a + \log(h^2) < (0.00041a + 0.01961)h^2 < 0.00111ah^2.$$

Hence, we see that  $\log \max\{LR, LS\} + \log |\Lambda_1| < -2.76939 h^2$  and

(4.6) 
$$\max\{LR |\Lambda_1| + \log(LR), LS |\Lambda_1| + \log(LS)\} < e^{-2.76939h^2} + \log(0.23ah^2) < (0.00041a + 0.01961)h^2.$$

This immediately gives that

$$(4.7) \log |\Lambda_1| > \log |\Lambda_1'| - (0.00041a + 0.01961)ah^2 > -(2.76701a + 0.12945)h^2.$$

This proves (1.14) provided that  $\operatorname{Re} \alpha > 0$ .

We can prove (1.15) in a quite similar way. We take  $\rho = 22.5$  and  $\mu = 0.62$ . From (2.3) with h replaced by  $h' \ge 1000$ , we see that H > 347.251,  $L_0 > 694.5$ ,  $L \ge |L_0 + 1/2| \ge 695$ , and  $\sqrt{k} > 0.2306$ . Hence, we obtain

$$(4.8) K > 46164, (R_1 - 1)/(R_2 - 1) < 0.001, (S_1 - 1)/(S_2 - 1) < 0.031$$

and we can confirm the condition of Theorem 1.1. We immediately have 1/(kL) < 0.02706 and, using the fact that  $\sqrt{k}L < 0.1651804h'$  instead of (2.11), (4.2) becomes  $KL < 0.1651804^2(a_1a_2+0.02706)h^2$  and (4.3) becomes  $\log |\Lambda'_1| > -(1.8615a+0.00143)h'^2$  now. Observing that  $\log(ah'^2) < 0.00001ah'^2$  in place of (4.5), we have (1.15) for  $\alpha$  with a positive real part.

We must prove Theorem 1.2 also for  $\alpha$  with a negative real part. Like above, we may assume that  $\alpha$  has a positive imaginary part and  $b_1, b_2 > 0$ . Hence, we have  $\pi/2 < \arg \alpha < \pi$ . Then, we can apply Theorem 1.2 to

(4.9) 
$$-\Lambda_1 = -b_2 \log \alpha + \frac{b_1 \pi i}{2} = b_2 \log(-\alpha) - \frac{(2b_2 - b_1)\pi i}{2}$$

and obtain (1.14) and (1.15) with  $b_1$  replaced by  $2b_2 - b_1$ .

Thus we see that if  $b_2 \leq b_1$ , then  $|2b_2 - b_1| \leq b_1$  and (1.14) and (1.15) hold. If  $b_1 < b_2$ , then we must have  $b_2 \geq b_1 + 1$ . However, since  $\pi/2 < \arg \alpha < \pi$ , we have

(4.10) 
$$|\Lambda_1| = \left| b_2 \arg \alpha - \frac{b_1 \pi}{2} \right| > \frac{(b_2 - b_1)\pi}{2} \ge \frac{\pi}{2}$$

and (1.14) and (1.15) clearly hold.

Finally, we must settle the case  $\log \alpha$  can take principal value. Writing  $\log \alpha = 2\pi ki + \text{Log }\alpha$  for some integer k, where  $\text{Log }\alpha$  denotes the principal value of  $\log \alpha$ , we have

(4.11) 
$$\Lambda_1 = b_2 \log \alpha - \frac{b_1 \pi i}{2} = b_2 \log \alpha - \frac{(b_1 - 4k)\pi i}{2} = b_2 \log \alpha - \frac{b_1' \pi i}{2}$$

by taking  $b'_1 = b_1 - 4k$ . We are reminded of the assumption that Im  $\alpha > 0$  to see that  $0 < \text{Im Log } \alpha < \pi$ . Moreover, we may assume that  $b'_1 \ge 0$  since otherwise  $|\Lambda_1| = \text{Im } \Lambda_1 \ge \pi/2$  recalling that  $b_2 > 0$ .

If  $k \geq 0$ , then  $\operatorname{Im} \log \alpha > 0$  and therefore  $b_1$  and  $b_2$  must have the same sign. Hence, we have  $0 \leq b_1' = b_1 - 4k \leq b_1$ . Now the theorem follows from the principal case.

If k < 0, then  $\operatorname{Im} \log \alpha \leq \operatorname{Im} \operatorname{Log} \alpha - 2\pi < -\pi$ . Hence,  $b_1$  and  $b_2$  must have opposite signs and  $b_1 < 0$ , recalling that  $b_2 > 0$  again. On the other hand, we see that  $b_1' \geq 0$  If  $b_1' > |b_1|$ , then, observing that  $|\log \alpha| > \pi > \operatorname{Log} \alpha$ , we have

$$(4.12) b_2 \operatorname{Log} \alpha < |b_2 \operatorname{log} \alpha| \le \frac{|b_1|\pi}{2} + |\Lambda_1| \le \frac{(b_1' - 1)\pi}{2} + |\Lambda_1|$$

and  $|\Lambda_1| \ge \pi/2$ . If  $0 \le b_1' \le |b_1|$ , then the theorem immediately follows from the principal case. This completes the proof of Theorem 1.2.

### 5. Acknowledgements

We would like to thank the anonymous referee for very careful reading and many useful comments.

## References

- <span id="page-8-0"></span>[B1] A. Baker, Linear forms in the logarithms of algebraic numbers, Mathamatika 13 (1966), 204–216.
- <span id="page-8-1"></span>[B2] A. Baker, Linear forms in the logarithms of algebraic numbers, IV, *Mathamatika* 15 (1968), 204–216.
- <span id="page-8-2"></span>[F] W. Feller, An Introduction to Probability Theory and Its Applications, Vol. I, Wiley, New York, 1950.

- <span id="page-9-2"></span>[G] A. O. Gel'fond, On the approximation of transcendental numbers by algebraic numbers (in Russian), Dokl. Akad. Nauk SSSR 2 (1935), 177–182.
- <span id="page-9-3"></span>[L1] Michel Laurent, Linear forms in two logarithms and interpolation determinants, Acta Arith. 66 (1994), 181–199.
- <span id="page-9-0"></span>[L2] Michel Laurent, Linear forms in two logarithms and interpolation determinants II, Acta Arith. 133 (2008), 325–348.
- <span id="page-9-4"></span>[LMN] Michel Laurent, Maurice Mignotte and Yuri Nesterenko, Formes lin´eaires en deux logarithmes et d´eterminants d'interpolation, J. Number Theory 55 (1995), 285–321.
- <span id="page-9-1"></span>[M] E. M. Matveev, An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180, Eng. trans., Izv. Math. 64 (2000), 127–169.
- <span id="page-9-6"></span>[PARI] The PARI Group, PARI/GP version 2.15.5, Univ. Bordeaux, 2023, [http://pari.math.](http://pari.math.u-bordeaux.fr/) [u-bordeaux.fr/](http://pari.math.u-bordeaux.fr/).
- <span id="page-9-8"></span>[R] Herbert Robbins, A remark on Stirling's formula, Amer. Math. Monthly 62 (1955), 26–29.
- <span id="page-9-7"></span>[W] Michel Waldschmidt, Diophantine Approximation on Linear Algebraic Groups - Transcendence Properties of the Exponential Function in Several Variables, Grundelehren Math. Wiss. 326, Springer-Verlag, Berlin, 2000.
- <span id="page-9-5"></span>[Y] Tomohiro Yamada, Three-term Machin-type formulae, [https://arxiv.org/abs/1811.](https://arxiv.org/abs/1811.09273) [09273](https://arxiv.org/abs/1811.09273).

Email address: tyamada1093@gmail.com

<sup>\*</sup> Center for Japanese language and culture, The University of Osaka 562-8678, 3-5-10, Semba-Higashi, Minoo, Osaka, JAPAN