# A note on Laurent’s paper on linear forms in two logarithms: the argument of an algebraic power

Tomohiro Yamada\*

## Abstract.

In this note, we use Laurent’s lower bound for linear forms in two logarithms in [L2] to give an improved lower bound for the argument of a power of a given algebraic number which has absolute value one but is not a root of unity.

*Key words and phrases:* linear form in two logarithms, power of algebraic numbers

*1991 Mathematics Subject Classification* 11J86

## 1. Introduction

Since Baker [B1, B2] found lower bounds for linear forms in logarithms

$$b_{1}\log\alpha_{1}+b_{2}\log\alpha_{2}+\cdots+b_{n}\log\alpha_{n} \tag{1.1}$$

with $\alpha_{i}$ complex algebraic numbers and $b_{i}$ integers, many authors such as Matveev [M] have given improved lower bounds for linear forms in logarithms of algebraic numbers.

Lower bounds for linear forms in two logarithms

$$\Lambda=b_{2}\log\alpha_{2}-b_{1}\log\alpha_{1}, \tag{1.2}$$

with $\alpha_{1},\alpha_{2}$ two complex algebraic numbers and $b_{1},b_{2}$ two positive integers had already been given by Gel’fond [G] and several authors such as Laurent [L1, L2] and Laurent, Mignotte and Nesterenko [LMN] have given improved lower bounds.

For any algebraic number $\alpha$ of degree $d$ over ${\mathbb{Q}}$, we define the absolute logarithmic height of $\alpha$ by

$${\mathrm{h}}(\alpha)=\frac{1}{d}\left(\log\left\lvert a\right\rvert+\sum_{i=1}^{d}\log\max\{1,\left\lvert\alpha^{(i)}\right\rvert\}\right), \tag{1.3}$$

where $a$ is the leading coefficient of the minimal polynomial of $\alpha$ over ${\mathbb{Z}}$ and $\alpha^{(i)}(i=1,\ldots,d)$ denote the conjugates of $\alpha$ in complex numbers.

As an application of their lower bound for linear forms in two logarithms, Laurent, Mignotte and Nesterenko [LMN, Théorème 3] gave an lower bound for this special logarithmic form

$$\Lambda_{0}=b_{2}\log\alpha-b_{1}\pi i, \tag{1.4}$$

where $\alpha$ is an algebraic number of absolute value one but not a root of unity, $\log\alpha$ takes the principal branch, and $b_{1},b_{2}$ are positive integers. Putting

$$\begin{split}D=~&[{\mathbb{Q}}(\alpha):{\mathbb{Q}}]/2,\\
a=~&\max\{20,10.98\left\lvert\log\alpha\right\rvert+2D{\mathrm{h}}(\alpha)\},\\
h=~&\max\{17,\sqrt{D}/10,D(\log(b_{1}/2a+b_{2}/68.9)+2.35)+5.03\},\end{split} \tag{1.5}$$

we have

$$\left\lvert\Lambda_{0}\right\rvert\geq-8.87ah^{2}. \tag{1.6}$$

We note that the quantity $h$ here is denoted by $H$ in [LMN]. We use $h$ in order to be consistent with the notation [L2].

Later, Laurent [L2] obtained the stronger lower bound for general linear forms in two logarithms in the following form:

**Theorem 1.1.** Let $\Lambda=b_{2}\log\alpha_{2}-b_{1}\log\alpha_{1}$ be a linear form of two logarithms with $b_{1},b_{2}$ positive integers and $\alpha_{1},\alpha_{2}$ complex algebraic numbers. Put $D=[{\mathbb{Q}}(\alpha_{1},\alpha_{2}):{\mathbb{Q}}]/[{\mathbb{R}}(\alpha_{1},\alpha_{2}):{\mathbb{R}}]$.

Let $K$ be an integer $\geq 2$ and $L,R_{1},R_{2},S_{1},S_{2}$ be positive integers. Let $\rho$ and $\mu$ be real numbers with $\rho>1$ and $1/3\leq\mu\leq 1$. Put

$$\begin{split}R=~&R_{1}+R_{2}-1,S=S_{1}+S_{2}-1,N=KL,g=\frac{1}{4}-\frac{N}{12RS},\\
\sigma=~&\frac{1+2\mu-\mu^{2}}{2},b=\frac{(R-1)b_{2}+(S-1)b_{1}}{2}\left(\prod_{k=1}^{K-1}k!\right)^{-2/(K^{2}-K)}.\end{split} \tag{1.7}$$

Let $a_{1},a_{2}$ be positive real numbers such that

$$a_{i}\geq\rho\left\lvert\log\alpha_{i}\right\rvert-\log\left\lvert\alpha_{i}\right\rvert+2D{\mathrm{h}}(\alpha_{i}) \tag{1.8}$$

for $i=1,2$. Assume that

$$\begin{split}&\#\{\alpha_{1}^{r}\alpha_{2}^{s}:0\leq r<R_{1},0\leq s<S_{1}\}\geq L,\\
&\#\{rb_{2}+sb_{1}:0\leq r<R_{2},0\leq s<S_{2}\}>(K-1)L\end{split} \tag{1.9}$$

and

$$K(\sigma L-1)\log\rho-(D+1)\log N-D(K-1)\log b-gL(Ra_{1}+Sa_{2})>\epsilon(N), \tag{1.10}$$

where $\epsilon(N)=2\log(N!N^{-N+1}(e^{N}+(e-1)^{N}))/N$.

Then $\left\lvert\Lambda^{\prime}\right\rvert>\rho^{-\mu KL}$, where

$$\Lambda^{\prime}=\Lambda\max\left\{\frac{LSe^{LS\left\lvert\Lambda\right\rvert/(2b_{2})}}{2b_{2}},\frac{LRe^{LR\left\lvert\Lambda\right\rvert/(2b_{1})}}{2b_{1}}\right\}. \tag{1.11}$$

However, Laurent has not given an improved lower bound for the special logarithmic form $\Lambda_{0}$. Among two-logarithmic forms, this special form may be of some interest and improving lower bounds for this logarithmic form may have some applications. The purpose of this note is to deduce an improved lower bound for the special logarithmic form $\Lambda_{0}$ from Theorem 1.1.

**Theorem 1.2.** Let

$$\Lambda_{1}=b_{2}\log\alpha-\frac{b_{1}\pi i}{2}, \tag{1.12}$$

where $b_{1},b_{2}$ are nonzero integers and $\alpha$ is an complex algebraic number of absolute value one but not a root of unity. Put

$$\begin{split}a=~&9\pi+2D{\mathrm{h}}(\alpha),\quad{b^{\prime}}=\frac{\left\lvert b_{1}\right\rvert}{a}+\frac{\left\lvert b_{2}\right\rvert}{9\pi},\quad D=\frac{[{\mathbb{Q}}(\alpha):{\mathbb{Q}}]}{2},\\
h=~&\max\{17,D,D(\log{b^{\prime}}+2.96)+0.01\}.\end{split} \tag{1.13}$$

Then,

$$\log\left\lvert\Lambda_{1}\right\rvert>-(2.76701a+0.12945)h^{2}. \tag{1.14}$$

Moreover, taking $h^{\prime}=\max\{1000,D,D(\log{b^{\prime}}+2.96)+0.01\}$, we have

$$\log\left\lvert\Lambda_{1}\right\rvert>-(1.86151a+0.00143)h^{\prime\,2}. \tag{1.15}$$

Recently, combining Theorem 1.2 and three-logarithmic forms, the author [Y] proved that there exist only finitely many three-term Machin-type formulae for integer multiples of $\pi/4$ which are non-degenerate (i.e. not derived from two-term Machin-type formulae) and gave explicit upper bounds for the sizes of the variables.

It immediately follows from Theorem 1.2 that if $\alpha$ is a complex algebraic number of absolute value one and positive real part but not a root of unity, $n$ is a nonzero integer, then, using the same notation as in Theorem 1.2 with $b_{1}$ the nearest integer to $2n\left\lvert\arg\alpha\right\rvert/\pi$ and $b_{2}=n$,

$$\log\left\lvert\arg(\alpha^{n})\right\rvert>-\min\{(2.76701a+0.12945)h^{2},(1.86151a+0.00143)h^{\prime\,2}\}, \tag{1.16}$$

where the argument $\arg z$ is taken from the range $-\pi<\arg z\leq\pi$.

We used PARI-GP [PARI] for our calculations. Our script can be downloaded from\
https://drive.google.com/file/d/1HYTuCuveIHwgs84hiy8R4_qBacnkBBP0/.

## 2. Preliminaries to the proof

We note that we work with a slightly generalized form $\Lambda_{1}$ rather than $\Lambda_{0}$.

We begin by noting that we may assume that $b_{2}>0$. Moreover, we may assume that $\alpha$ has positive imaginary part by changing $\alpha$ into $\overline{\alpha}$ if necessary.

For now, we limit ourselves that $\log\alpha$ takes its principal value. Taking the assumption made above, we have $0<\Imrm\log\alpha<\pi$. We see that $b_{1},b_{2}>0$ since if $b_{1}$ and $b_{2}$ have opposite signs, then $\left\lvert\Lambda_{1}\right\rvert\geq\pi/2$ and Theorem 1.2 immediately follows. Moreover, we limit ourselves in the case $\Rerm\alpha>0$ and therefore we have $0<\Imrm\log\alpha<\pi/2$ and $b_{1},b_{2}$ are positive integers. Indeed, it is easy to prove Theorem 1.2 in the general case once we prove Theorem 1.2 for $\Rerm\alpha>0$ and $0<\Imrm\log\alpha<\pi/2$ as we shall see later.

If $d=\gcd(b_{1},b_{2})>1$, then we divide $b_{i}$’s by $d$ to have another logarithmic form $\Lambda_{1}/d=(b_{2}/d)\log\alpha-(b_{1}/d)\pi i/2$. If Theorem 1.2 holds for $\left\lvert\Lambda_{1}/d\right\rvert$, then this would give the desired lower bound for $\left\lvert\Lambda_{1}\right\rvert$. Thus we may assume that $\gcd(b_{1},b_{2})=1$.

Moreover, we may assume that ${b^{\prime}}>5.52h^{2}$. Indeed, if ${b^{\prime}}\leq 5.52h^{2}$, then, after observing that $ah>153.85\pi>480$ and $D\log 2<h\log 2<0.002ah^{2}$, Liouville’s inequality in the form of Exercise 3.6.b in p. 109 of [W] gives

$$\log\left\lvert\Lambda_{1}\right\rvert\geq-{b^{\prime}}D{\mathrm{h}}(\alpha)-D\log 2>-2.76ah^{2}-D\log 2>-2.762ah^{2}. \tag{2.1}$$

We set

$$\begin{split}\mu=~&0.59,\quad\rho=18,\quad\alpha_{1}=i,\quad\alpha_{2}=\alpha,\\
a_{1}=~&\frac{\rho\pi}{2},\quad a_{2}=\frac{\rho\pi}{2}+2D{\mathrm{h}}(\alpha)=a\geq a_{1}.\end{split} \tag{2.2}$$

We see that $\alpha_{i}$’s and $a_{i}$’s satisfy the condition (1.8) in Theorem 1.1 since we have assumed that $\log\alpha=\kappa i$ with $0<\kappa<\pi/2$.

According to p.336, (8) and succeeding formulae of [L2], we put

$$\begin{split}\sigma&=\frac{1+2\mu-\mu^{2}}{2}=0.91595,\quad\lambda=\sigma\log\rho=2.647436\cdots,\\
H&=\frac{h}{\lambda}+\frac{1}{\sigma},\quad L_{0}=H+\sqrt{H^{2}+\frac{1}{4}},\quad L=\left\lfloor L_{0}+\frac{1}{2}\right\rfloor,\end{split} \tag{2.3}$$

and $k=(v_{1}(L)+\sqrt{v_{1}(L)^{2}+4v_{0}(L)v_{2}(L)})^{2}/(2v_{2}(L))^{2}$ to be the positive real number such that $\sqrt{k}$ satisfies the quadratic equation $v_{2}(L)k-v_{1}(L)\sqrt{k}-v_{0}(L)=0$, where

$$v_{0}(x)=\frac{1}{4a_{1}}+\frac{4}{3a_{2}}+\frac{x}{12a_{1}},\quad v_{1}(x)=\frac{x}{3},\quad v_{2}(x)=\lambda(x-H). \tag{2.4}$$

We note that $v_{0}(x),v_{1}(x),v_{2}(x)$ correspond to $W,V,U$ in p. 336, l.5 of [L2] respectively. Moreover, as in (7.1) of [LMN] and p.336, l.10-11 of [L2], we set

$$\begin{split}K=~&1+\left\lfloor kLa_{1}a_{2}\right\rfloor,\quad R_{1}=4,\quad S_{1}=\left\lfloor\frac{L+3}{4}\right\rfloor,\\
R_{2}=~&1+\left\lfloor\sqrt{(K-1)La_{2}/a_{1}}\right\rfloor,\quad S_{2}=1+\left\lfloor\sqrt{(K-1)La_{1}/a_{2}}\right\rfloor.\end{split} \tag{2.5}$$

We see that $L^{\pm}=L_{0}\pm 1/2$ satisfies the quadratic equation $(L^{\pm})^{2}-2L_{0}(L^{\pm}-H)=0$ and therefore $(L^{\pm})^{2}/(L^{\pm}-H)=2L_{0}$. Moreover, we can easily see that $L^{-}<2H<L^{+}$ and the function $x^{2}/(x-H)$ takes its minimum at $x=2H$ and is monotone below and above $x=2H$. Hence, we obtain

$$\frac{L^{2}}{L-H}\leq\frac{(L^{\pm})^{2}}{L^{\pm}-H}=2L_{0} \tag{2.6}$$

and

$$\sqrt{k}>\frac{v_{1}(L)}{v_{2}(L)}=\frac{L}{3\lambda(L-H)}>\frac{L^{+}}{3\lambda(L^{+}-H)}>0.2437. \tag{2.7}$$

Since both $v_{0}(x)/v_{2}(x)$ and $v_{1}(x)/v_{2}(x)$ are clearly decreasing for $x>H$, we have

$$\sqrt{k}<\frac{v_{1}(L^{-})}{2v_{2}(L^{-})}+\sqrt{\left(\frac{v_{1}(L^{-})}{2v_{2}(L^{-})}\right)^{2}+\frac{v_{0}(L^{-})}{v_{2}(L^{-})}}<0.2795. \tag{2.8}$$

Moreover, we have

$$H>7.5,15\leq L\leq L_{0}+\frac{1}{2}<0.92h,K>kLa_{1}a_{2}>712. \tag{2.9}$$

Indeed, since $h\geq 17$, (2.3) immediately gives $H>7.5$, $L_{0}>15$, and $L\geq 15$. We observe that $(L_{0}+1/2)/h$ is monotonically decreasing for $h\geq 17$. Hence, $(L_{0}+1/2)/h<0.92$ for $h\geq 17$. Combining the fact that $L\geq 15$ with (2.2) and (2.7), we have $kLa_{1}a_{2}>15(0.2437\times 9\pi)^{2}>712$.

We see that

$$\sqrt{k}L=\frac{L^{2}}{6U}+\frac{1}{2}\sqrt{\left(\frac{L^{2}}{3U}\right)^{2}+\frac{L^{3}}{3a_{1}U}+\left(\frac{1}{a_{1}}+\frac{16}{3a_{2}}\right)\frac{L^{2}}{U}}, \tag{2.10}$$

where $U=\lambda(L-H)$. Using (2.6) and then recalling from (2.2) that $a_{2}\geq a_{1}$, we have

$$\sqrt{k}L\leq\frac{L_{0}}{3\lambda}+\sqrt{\left(\frac{L_{0}}{3\lambda}\right)^{2}+\frac{2L_{0}}{\lambda}\left(\frac{19+L^{+}}{12a_{1}}\right)}<0.239537h. \tag{2.11}$$

## 3. Confirmation of the conditions of Theorem 1.1

In this section, we shall confirm the conditions of Theorem 1.1.

In order to obtain an upper bound for $gL(Ra_{1}+Sa_{2})$, we follow the proof of Lemme 9 of [LMN]. We begin by quoting the upper bound

$$gL(Ra_{1}+Sa_{2})\leq\frac{L}{4}(R_{1}a_{1}+S_{1}a_{2})+\frac{L^{3/2}\sqrt{(K-1)a_{1}a_{2}}}{2}-\frac{KL^{2}}{12}\left(\frac{a_{1}}{S}+\frac{a_{2}}{R}\right) \tag{3.1}$$

from (5.19) of [LMN].

As in [LMN], using the identity $\frac{1}{x+y}=\frac{1}{x}-\frac{y}{x^{2}}+\frac{y^{2}}{x^{2}(x+y)}$, we obtain

$$\begin{split}\frac{1}{R}>\frac{1}{R_{1}+\sqrt{(K-1)La_{2}/a_{1}}}=&~\frac{1}{\sqrt{(K-1)La_{2}/a_{1}}}-\frac{R_{1}}{(K-1)La_{2}/a_{1}}\\
&+\frac{a_{1}R_{1}^{2}}{(K-1)La_{2}(R_{1}+\sqrt{(K-1)La_{2}/a_{1}})}\end{split} \tag{3.2}$$

and

$$\begin{split}\frac{1}{S}>\frac{1}{S_{1}+\sqrt{(K-1)La_{1}/a_{2}}}=&~\frac{1}{\sqrt{(K-1)La_{1}/a_{2}}}-\frac{S_{1}}{(K-1)La_{1}/a_{2}}\\
&+\frac{a_{2}S_{1}^{2}}{(K-1)La_{1}(S_{1}+\sqrt{(K-1)La_{1}/a_{2}})}.\end{split} \tag{3.3}$$

These lower bounds yield that

$$\begin{split}&KL^{2}\left(\frac{a_{1}}{S}+\frac{a_{2}}{R}\right)>(K-1)L^{2}\left(\frac{a_{1}}{S}+\frac{a_{2}}{R}\right)\\
&>2L^{3/2}\sqrt{(K-1)a_{1}a_{2}}-L(R_{1}a_{1}+S_{1}a_{2})+\frac{a_{2}LS_{1}^{2}}{S_{1}+\sqrt{(K-1)La_{1}/a_{2}}}\\
&\qquad+\frac{a_{1}LR_{1}^{2}}{R_{1}+\sqrt{(K-1)La_{2}/a_{1}}}.\end{split} \tag{3.4}$$

Now, (3.1) gives

$$\begin{split}gL(Ra_{1}+Sa_{2})<&~\frac{L}{3}(R_{1}a_{1}+S_{1}a_{2})+\frac{L^{3/2}\sqrt{(K-1)a_{1}a_{2}}}{3}\\
&-\frac{a_{2}LS_{1}^{2}}{12(S_{1}+\sqrt{(K-1)La_{1}/a_{2}})}\\
&-\frac{a_{1}LR_{1}^{2}}{12(R_{1}+\sqrt{(K-1)La_{2}/a_{1}})}.\end{split} \tag{3.5}$$

Recalling that $R_{1}=4,S_{1}=\left\lfloor(L+3)/4\right\rfloor\geq L/4$ and $K-1<kLa_{1}a_{2}$, we have

$$\begin{split}gL(Ra_{1}+Sa_{2})<&~\frac{L}{3}\left(4a_{1}+\frac{a_{2}(L+3)}{4}\right)+\frac{\sqrt{k}L^{2}a_{1}a_{2}}{3}\\
&-\frac{a_{2}L^{2}}{48+192a_{1}\sqrt{k}}-\frac{4a_{1}L}{12+3a_{2}L\sqrt{k}}\\
<&~\left(\frac{\sqrt{k}}{3}+\frac{1}{12a_{1}}\right)a_{1}a_{2}L^{2}+\left(\frac{4}{3}a_{1}+\frac{a_{2}}{4}\right)L.\end{split} \tag{3.6}$$

Now we follow the proof of Lemme 10 of [LMN]. We put $\delta_{1}=0.044$. From (2.7) and (2.9), we see that

$$\frac{R_{1}-1}{R_{2}-1}<\frac{3}{\sqrt{(K-1)La_{2}/a_{1}}-1}<0.03<\delta_{1} \tag{3.7}$$

and

$$\frac{S_{1}-1}{S_{2}-1}<\frac{S_{1}}{S_{2}}<\frac{1+3/L}{4a_{1}\sqrt{k}}\sqrt{\frac{K}{K-1}}<0.044=\delta_{1}. \tag{3.8}$$

Hence, we have

$$\log b<\log{b^{\prime}}+\frac{3}{2}+\log\left(\frac{1+\delta_{1}}{2\sqrt{k}}\right)+f_{1}(K)-\frac{\log(2\pi K/\sqrt{e})}{K-1}, \tag{3.9}$$

where

$$f_{1}(x)=\frac{1}{2}\log\left(\frac{x}{x-1}\right)+\frac{\log x}{6x(x-1)}+\frac{\log(x/(x-1))}{x-1}. \tag{3.10}$$

(2.9) implies that $f_{1}(K)<f_{1}(712)<0.00072$. Moreover, it follows from (2.7) that $f_{2}(K):=f_{1}(K)+3/2+\log((1+\delta_{1})/2\sqrt{k})<2.96$ and therefore

$$\log b<\frac{h-\delta_{2}}{D}-\frac{\log(2\pi K/\sqrt{e})}{K-1}, \tag{3.11}$$

where we put $\delta_{2}=0.01$.

From (3.5) and (3.11), we see that the left of (1.10) is at least

$$\begin{split}&KL\lambda-K\log\rho-(D+1)\log(KL)-(K-1)(h-\delta_{2})+D\log(2\pi K/\sqrt{e})\\
&~-\left(\frac{\sqrt{k}}{3}+\frac{1}{12a_{1}}\right)a_{1}a_{2}L^{2}+\left(\frac{4}{3}a_{1}+\frac{a_{2}}{4}\right)L\\
&>\left(L\left(k\lambda-\frac{\sqrt{k}}{3}-\frac{1}{12a_{1}}\right)-k\lambda H-\frac{1}{4a_{1}}-\frac{4}{3a_{2}}\right)La_{1}a_{2}\\
&~+\delta_{2}(K-1)+h+D\log(2\pi K/\sqrt{e})-(D+1)\log(KL)\\
&=\Phi La_{1}a_{2}+\Theta,\end{split} \tag{3.12}$$

say. We can easily see that $\Phi=v_{2}(L)k-v_{1}(L)\sqrt{k}-v_{0}(L)=0$ and therefore

$$K(\sigma L-1)\log\rho-(D+1)\log N-D(K-1)\log b-gL(Ra_{1}+Sa_{2})>\Theta. \tag{3.13}$$

Now we would like to show that $\Theta>\epsilon(N)$. Our argument is similar to the argument in Section 3.2.2 of [L2]. Observing that $h-\delta_{2}>D(f_{2}(K)+\log b^{\prime})$, we have $\Theta\geq(D-1)\Theta_{0}+\Theta_{1}$, where

$$\begin{split}\Theta_{0}=~&\log{b^{\prime}}+f_{2}(K)-\log L+\log(2\pi/\sqrt{e}),\\
\Theta_{1}=~&\delta_{2}K-\log K-2\log L+\log{b^{\prime}}+f_{2}(K)+\log(2\pi/\sqrt{e}).\end{split} \tag{3.14}$$

We recall the assumption that ${b^{\prime}}>5.52h^{2}$ and we see that $L\leq L^{+}<h$ from (2.9). Thus we obtain

$$\Theta_{0}>\log(5.52h)+f_{2}(K)+\log(2\pi/\sqrt{e})>0 \tag{3.15}$$

and

$$\Theta_{1}>\log 4+\delta_{2}K-\log K+f_{2}(K)+\log(2\pi/\sqrt{e})>\delta_{2}K-\log K>0.004. \tag{3.16}$$

On the other hand, (2.9) gives that $N=KL>10000$ and, using Stirling’s formula in the form given in Section II.9 of [F] or [R] we have $\epsilon(N)<\epsilon(10000)<0.003$. This implies that our values for $k,L,R_{1},S_{1},R_{2},S_{2}$ satisfy (1.10).

Now we shall confirm (1.9). Since $\alpha_{2}=\alpha$ is not a root of unity, $\alpha_{1}^{r}\alpha_{2}^{s}$ $(0\leq r\leq 3,0\leq s\leq S_{1}-1)$ take $4S_{1}\geq L$ different values and therefore the former part of (1.9) holds.

It follows from (2.11) that $R_{2}-1<\sqrt{(K-1)La_{2}/a_{1}}<\sqrt{k}La_{2}<a_{2}h/4<2a_{2}h^{2}$ and, similarly, $S_{2}-1<a_{1}h/4<2a_{1}h^{2}$. Since we have assumed that ${b^{\prime}}>5.52h^{2}$, $b_{1}>2a_{2}h^{2}>R_{2}-1$ or $b_{2}>2a_{1}h^{2}>S_{2}-1$.

Thus we can see that $R_{2}-1<b_{1}$ or $S_{2}-1<b_{2}$. If we have $r_{1}b_{2}-s_{1}b_{1}=r_{2}b_{2}-s_{2}b_{1}$ for some integers $r_{1},r_{2},s_{1},s_{2}$ with $0\leq r_{1},r_{2}\leq R_{2}-1,0\leq s_{1},s_{2}\leq S_{2}-1$, then $(r_{1}-r_{2})b_{2}=(s_{1}-s_{2})b_{1}$ and $\left\lvert r_{1}-r_{2}\right\rvert\leq R_{2}-1,\left\lvert s_{1}-s_{2}\right\rvert\leq S_{2}-1$. Since we have assumed that $\gcd(b_{1},b_{2})=1$, $r_{1}\equiv r_{2}\pmod{b_{1}}$ and $s_{1}\equiv s_{2}\pmod{b_{2}}$. If $R_{2}-1<b_{1}$, then $r_{1}=r_{2}$. If $S_{2}-1<b_{2}$, then $s_{1}=s_{2}$. Hence, we must have $r_{1}=r_{2}$ and $s_{1}=s_{2}$. This yields that $rb_{2}-sb_{1}$ $(0\leq r\leq R_{2}-1,0\leq s\leq S_{2}-1)$ take $R_{2}S_{2}>(K-1)L$ different values. Hence, the latter part of (1.9) also holds.

Thus we have confirmed that Theorem 1.1 holds with our choice of parameters.

## 4. Computation of the constants

Now we apply Theorem 1.1 to obtain $\log\left\lvert\Lambda_{1}^{\prime}\right\rvert>-\mu KL\log\rho$, where

$$\Lambda_{1}^{\prime}=\Lambda_{1}\max\left\{\frac{LSe^{LS\left\lvert\Lambda_{1}\right\rvert/(2b_{2})}}{2b_{2}},\frac{LRe^{LR\left\lvert\Lambda_{1}\right\rvert/(2b_{1})}}{2b_{1}}\right\}. \tag{4.1}$$

By (2.7) and (2.11), we have

$$KL<L(1+kLa_{1}a_{2})<kL^{2}\left(a_{1}a_{2}+\frac{1}{kL}\right)<0.057378(a_{1}a_{2}+1.12253)h^{2}. \tag{4.2}$$

Thus, recalling that $a_{1}=\rho\pi/2$ and $a_{2}=a$ from (2.2), we obtain $KL<(1.62233a+0.064409)h^{2}$. Combined with the values of $\mu$ and $\rho$ in (2.2) again, we obtain $\mu KL\log\rho<(2.7666a+1.0984)h^{2}$. Now Theorem 1.1 gives

$$\log\left\lvert\Lambda_{1}^{\prime}\right\rvert>-(2.7666a+1.0984)h^{2}>-2.7705ah^{2}. \tag{4.3}$$

We may assume that $\log\left\lvert\Lambda_{1}\right\rvert<-(2.7666a+1.0984)h^{2}$. We see that

$$R<\frac{L+3}{4}+\sqrt{k}La_{2}<0.75+0.23h+0.239537ha<0.25ah \tag{4.4}$$

and $S<4+\sqrt{k}La_{1}<4+0.239537ha_{1}<0.248ah$. Thus, we obtain $LR,LS<0.23ah^{2}$.

We observe that $\log(x)/x$ is monotonically decreasing for $x>e$ and

$$\log(ah^{2})=\log a+\log(h^{2})<(0.00041a+0.01961)h^{2}<0.00111ah^{2}. \tag{4.5}$$

Hence, we see that $\log\max\{LR,LS\}+\log\left\lvert\Lambda_{1}\right\rvert<-2.76939h^{2}$ and

$$\begin{split}\max\{LR\left\lvert\Lambda_{1}\right\rvert+\log(LR),LS\left\lvert\Lambda_{1}\right\rvert+\log(LS)\}<&~e^{-2.76939h^{2}}+\log(0.23ah^{2})\\
<&~(0.00041a+0.01961)h^{2}.\end{split} \tag{4.6}$$

This immediately gives that

$$\log\left\lvert\Lambda_{1}\right\rvert>\log\left\lvert\Lambda_{1}^{\prime}\right\rvert-(0.00041a+0.01961)ah^{2}>-(2.76701a+0.12945)h^{2}. \tag{4.7}$$

This proves (1.14) provided that $\Rerm\alpha>0$.

We can prove (1.15) in a quite similar way. We take $\rho=22.5$ and $\mu=0.62$. From (2.3) with $h$ replaced by $h^{\prime}\geq 1000$, we see that $H>347.251$, $L_{0}>694.5$, $L\geq\left\lfloor L_{0}+1/2\right\rfloor\geq 695$, and $\sqrt{k}>0.2306$. Hence, we obtain

$$K>46164,(R_{1}-1)/(R_{2}-1)<0.001,(S_{1}-1)/(S_{2}-1)<0.031 \tag{4.8}$$

and we can confirm the condition of Theorem 1.1. We immediately have $1/(kL)<0.02706$ and, using the fact that $\sqrt{k}L<0.1651804h^{\prime}$ instead of (2.11), (4.2) becomes $KL<0.1651804^{2}(a_{1}a_{2}+0.02706)h^{2}$ and (4.3) becomes $\log\left\lvert\Lambda_{1}^{\prime}\right\rvert>-(1.8615a+0.00143)h^{\prime\,2}$ now. Observing that $\log(ah^{\prime\,2})<0.00001ah^{\prime\,2}$ in place of (4.5), we have (1.15) for $\alpha$ with a positive real part.

We must prove Theorem 1.2 also for $\alpha$ with a negative real part. Like above, we may assume that $\alpha$ has a positive imaginary part and $b_{1},b_{2}>0$. Hence, we have $\pi/2<\arg\alpha<\pi$. Then, we can apply Theorem 1.2 to

$$-\Lambda_{1}=-b_{2}\log\alpha+\frac{b_{1}\pi i}{2}=b_{2}\log(-\alpha)-\frac{(2b_{2}-b_{1})\pi i}{2} \tag{4.9}$$

and obtain (1.14) and (1.15) with $b_{1}$ replaced by $2b_{2}-b_{1}$.

Thus we see that if $b_{2}\leq b_{1}$, then $\left\lvert 2b_{2}-b_{1}\right\rvert\leq b_{1}$ and (1.14) and (1.15) hold. If $b_{1}<b_{2}$, then we must have $b_{2}\geq b_{1}+1$. However, since $\pi/2<\arg\alpha<\pi$, we have

$$\left\lvert\Lambda_{1}\right\rvert=\left\lvert b_{2}\arg\alpha-\frac{b_{1}\pi}{2}\right\rvert>\frac{(b_{2}-b_{1})\pi}{2}\geq\frac{\pi}{2} \tag{4.10}$$

and (1.14) and (1.15) clearly hold.

Finally, we must settle the case $\log\alpha$ can take principal value. Writing $\log\alpha=2\pi ki+\Log\alpha$ for some integer $k$, where $\Log\alpha$ denotes the principal value of $\log\alpha$, we have

$$\Lambda_{1}=b_{2}\log\alpha-\frac{b_{1}\pi i}{2}=b_{2}\Log\alpha-\frac{(b_{1}-4k)\pi i}{2}=b_{2}\Log\alpha-\frac{b_{1}^{\prime}\pi i}{2} \tag{4.11}$$

by taking $b_{1}^{\prime}=b_{1}-4k$. We are reminded of the assumption that $\Imrm\alpha>0$ to see that $0<\Imrm\Log\alpha<\pi$. Moreover, we may assume that $b_{1}^{\prime}\geq 0$ since otherwise $\left\lvert\Lambda_{1}\right\rvert=\Imrm\Lambda_{1}\geq\pi/2$ recalling that $b_{2}>0$.

If $k\geq 0$, then $\Imrm\log\alpha>0$ and therefore $b_{1}$ and $b_{2}$ must have the same sign. Hence, we have $0\leq b_{1}^{\prime}=b_{1}-4k\leq b_{1}$. Now the theorem follows from the principal case.

If $k<0$, then $\Imrm\log\alpha\leq\Imrm\Log\alpha-2\pi<-\pi$. Hence, $b_{1}$ and $b_{2}$ must have opposite signs and $b_{1}<0$, recalling that $b_{2}>0$ again. On the other hand, we see that $b_{1}^{\prime}\geq 0$ If $b_{1}^{\prime}>\left\lvert b_{1}\right\rvert$, then, observing that $\left\lvert\log\alpha\right\rvert>\pi>\Log\alpha$, we have

$$b_{2}\Log\alpha<\left\lvert b_{2}\log\alpha\right\rvert\leq\frac{\left\lvert b_{1}\right\rvert\pi}{2}+\left\lvert\Lambda_{1}\right\rvert\leq\frac{(b_{1}^{\prime}-1)\pi}{2}+\left\lvert\Lambda_{1}\right\rvert \tag{4.12}$$

and $\left\lvert\Lambda_{1}\right\rvert\geq\pi/2$. If $0\leq b_{1}^{\prime}\leq\left\lvert b_{1}\right\rvert$, then the theorem immediately follows from the principal case. This completes the proof of Theorem 1.2.

## 5. Acknowledgements

We would like to thank the anonymous referee for very careful reading and many useful comments.

## References

- [B1]  A. Baker, Linear forms in the logarithms of algebraic numbers, Mathamatika 13 (1966), 204–216.
- [B2]  A. Baker, Linear forms in the logarithms of algebraic numbers, IV, Mathamatika 15 (1968), 204–216.
- [F]  W. Feller, An Introduction to Probability Theory and Its Applications, Vol. I, Wiley, New York, 1950.
- [G]  A. O. Gel’fond, On the approximation of transcendental numbers by algebraic numbers (in Russian), Dokl. Akad. Nauk SSSR 2 (1935), 177–182.
- [L1] Michel Laurent, Linear forms in two logarithms and interpolation determinants, Acta Arith. 66 (1994), 181–199.
- [L2] Michel Laurent, Linear forms in two logarithms and interpolation determinants II, Acta Arith. 133 (2008), 325–348.
- [LMN] Michel Laurent, Maurice Mignotte and Yuri Nesterenko, Formes linéaires en deux logarithmes et déterminants d’interpolation, J. Number Theory 55 (1995), 285–321.
- [M]  E. M. Matveev, An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180, Eng. trans., Izv. Math. 64 (2000), 127–169.
- [PARI] The PARI Group, PARI/GP version 2.15.5, Univ. Bordeaux, 2023, http://pari.math.u-bordeaux.fr/.
- [R] Herbert Robbins, A remark on Stirling’s formula, Amer. Math. Monthly 62 (1955), 26–29.
- [W] Michel Waldschmidt, *Diophantine Approximation on Linear Algebraic Groups - Transcendence Properties of the Exponential Function in Several Variables*, Grundelehren Math. Wiss. 326, Springer-Verlag, Berlin, 2000.
- [Y] Tomohiro Yamada, Three-term Machin-type formulae, https://arxiv.org/abs/1811.09273.
