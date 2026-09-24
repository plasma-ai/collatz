## 1. Introduction

In 1919, L. Tschakaloff introduced the series \[10\]

$$T_{q}(z)=\sum_{n=0}^{\infty}z^{n}q^{-n(n-1)/2}, \tag{1}$$

convergent in the whole complex $z$-plane whenever $|q|>1$, and proved the irrationality and linear independence of its values at rational non-zero points $z$ and $q$ (under certain assumptions on $q$). His method generalized that by O. Szász \[9\] for a special case of 1, namely, the function $\Theta_{q}(z)=\sum_{n=0}^{\infty}z^{n}q^{-n^{2}}=T_{q^{2}}(z/q)$; at about the same time F. Bernstein and O. Szász \[1\] used a continued fraction for $\Theta_{q}(z)$ due to Eisenstein to provide another irrationality proof for its values at certain rational $q$ and $z$. These seem to be the very first results on the arithmetic nature of values of $q$-series.

The aim of this note is to give an elementary proof of Tschakaloff’s theorem \[10\] and also its quantitative form given by P. Bundschuh in \[3, Satz~2\].

**Theorem** Let $q=q_{1}/q_{2}$ and $z$ be non-zero rational numbers, where $|q|>1$ and $q_{1},q_{2}\in\mathbb{Z}$. Suppose that the non-negative number

$$\gamma=\frac{\log|q_{2}|}{\log|q_{1}|}$$

satisfies $\gamma<\gamma_{0}=(3-\sqrt{5})/2$. Then the value $T_{q}(z)$ is irrational. Moreover, for any $\varepsilon>0$ there exists a positive constant $b_{0}(\varepsilon)$ such that

$$\biggl|T_{q}(z)-\frac{a}{b}\biggr|>|b|^{-1-\frac{\scriptstyle\sqrt{5}-1}{\scriptstyle 2(\gamma_{0}-\gamma)}-\varepsilon} \tag{2}$$

for all integers $a$ and $b$ with $|b|\geq b_{0}(\varepsilon)$.

The rational approximations to the Tschakaloff function 1 that we construct in the next section are actually the same as those in \[10\] and \[3\]. Our contribution here is to provide an elementary explanation of why these approximations are good enough to obtain the irrationality of $T_{q}(z)$. Our proof is inspired by the ideas of L. Gutnik and Yu. Nesterenko \[7, Section~1\] in their proof that $\zeta(3)\notin\mathbb{Q}$. This is the famous theorem due to R. Apéry; elementary proofs and interrelations with irrationality results for other mathematical constants may be found in \[4\] and \[8\].

## 2. Proof

For the first paragraph, we shall think of $q$ as a variable. Let $n$ be a positive integer and define the polynomial

$$R(T;q)=R_{n}(T;q)=(1-qT)(1-q^{2}T)\dotsb(1-q^{n}T).$$

Multiplication gives

$$R(T;q)=\sum_{k=0}^{n}C_{k}(q)T^{k}, \tag{3}$$

where, for $k=0,1,\dots,n$,

$$C_{k}(q)=C_{k,n}(q)\in\mathbb{Z}[q] \tag{4}$$

is a polynomial in $q$ with

$$\operatorname{degree}C_{k}(q)\leq\frac{n(n+1)}{2}. \tag{5}$$

Conditions 4 and 5 imply that, if $q=q_{1}/q_{2}$, then

$$q_{2}^{n(n+1)/2}C_{k}\biggl(\frac{q_{1}}{q_{2}}\biggr)\in\mathbb{Z} \tag{6}$$

for $k=0,1,\dots,n$ and arbitrary non-zero integers $q_{1}$ and $q_{2}$.

Let $m=\lfloor\beta n\rfloor$ (here $\lfloor\,\cdot\,\rfloor$ denotes the integer part of a number), where $\beta=(\sqrt{5}-1)/2$ is the positive root of the polynomial $x^{2}+x-1$, and introduce the series

$$I_{n}=I_{n}(z;q)=\sum_{t=1}^{\infty}R_{n}(q^{-t};q)z^{t+m}q^{-(t+m)(t+m-1)/2}, \tag{7}$$

which converges if $|q|>1$. Using 3 we obtain

$$\begin{align*}I_{n}&=\sum_{t=1}^{\infty}z^{t+m}\sum_{k=0}^{n}C_{k}(q)q^{-kt-(t+m)(t+m-1)/2} \tag{8}\\ &=\sum_{k=0}^{n}z^{-k}C_{k}(q)q^{k(k-1)/2+km}\sum_{t=1}^{\infty}z^{k+t+m}q^{-(k+t+m)(k+t+m-1)/2}&=\sum_{k=0}^{n}z^{-k}C_{k}(q)q^{k(k-1)/2+km}\sum_{l=k+m+1}^{\infty}z^{l}q^{-l(l-1)/2}&=\sum_{k=0}^{n}z^{-k}C_{k}(q)q^{k(k-1)/2+km}\biggl(\sum_{l=0}^{\infty}z^{l}q^{-l(l-1)/2}-\sum_{l=0}^{k+m}z^{l}q^{-l(l-1)/2}\biggr)\\ &=\sum_{k=0}^{n}z^{-k}C_{k}(q)q^{k(k-1)/2+km}\cdot T_{q}(z)-\sum_{k=0}^{n}C_{k}(q)\sum_{l=0}^{k+m}z^{-(k-l)}q^{k(k-1)/2+km-l(l-1)/2}.\end{align*}$$

If $q=q_{1}/q_{2}$ and $z=z_{1}/z_{2}$, where $q_{1},q_{2},z_{1},z_{2}\in\mathbb{Z}\setminus\{0\}$, then from 6 and 8 we see that the quantity $\widetilde{I}_{n}=\widetilde{I}_{n}(z;q)$ defined by

$$\widetilde{I}_{n}=z_{1}^{n}z_{2}^{m}q_{1}^{m(m-1)/2}q_{2}^{n(n+1)/2+n(n-1)/2+nm}I_{n} \tag{9}$$

is of the form

$$\widetilde{I}_{n}=B_{n}\cdot T_{q}(z)-A_{n}, \tag{10}$$

where $A_{n}$ and $B_{n}$ are integers, determined by 8 and 9. In addition, since equality in 5 is achieved only when $k=n$, we see that the coefficient of $T_{q}(z)$ in 8 has the following asymptotics as $n\to\infty$ (where $f(n)\sim g(n)$ means that $f(n)/g(n)\to 1$):

$$\begin{align*}\biggl|\sum_{k=0}^{n}z^{-k}C_{k}(q)q^{k(k-1)/2+km}\biggr|&\sim|z|^{-n}|C_{n}(q)|\,|q|^{n(n-1)/2+nm} \tag{11}\\ &=|z|^{-n}|q|^{n(n+m)}.\end{align*}$$

In order to evaluate the asymptotic behavior of the sum of the series 7, notice that $R_{n}(q^{-t};q)=0$ for $t=1,2,\dots,n$. Therefore (using $f(n)=O(g(n))$ as $n\to\infty$ to mean that $|f(n)|\leq C|g(n)|$ for some constant $C>0$ and all $n$ sufficiently large),

$$\begin{align*}I_{n}&=\sum_{t=n+1}^{\infty}R_{n}(q^{-t};q)z^{t+m}q^{-(t+m)(t+m-1)/2} \tag{12}\\ &=R_{n}(q^{-(n+1)};q)z^{n+m+1}q^{-(n+m)(n+m+1)/2}+O(q^{-(n+m+1)(n+m+2)/2})\\ &=z^{n+m+1}q^{-(n+m)(n+m+1)/2}(1-q^{-1})(1-q^{-2})\dotsb(1-q^{-n})\\ &+O(q^{-(n+m+1)(n+m+2)/2})\\ &\sim z^{n+m+1}q^{-(n+m)(n+m+1)/2}\qquad\text{as}\quad n\to\infty.\end{align*}$$

In particular, $I_{n}\neq 0$ for all $n$ sufficiently large.

Finally, since $|q_{1}/q_{2}|=|q|>1$ implies that $|q_{1}|>1$, we may define $\gamma$ by the relation $\log|q_{2}|=\gamma\log|q_{1}|$, so that $\gamma\geq 0$. Assume that $\gamma<\gamma_{0}=(3-\sqrt{5})/2$. Then, from 9, 11, 12, and the relation $m=\lfloor\beta n\rfloor$, for the quantities $B_{n}$ and $\widetilde{I}_{n}$ in 10 we have

$$\lim_{n\to\infty}\frac{\log|B_{n}|}{n^{2}\log|q_{1}|}=(1-\gamma)(1+\beta)+\gamma(1+\beta)+\frac{\beta^{2}}{2}=\frac{\sqrt{5}(\sqrt{5}+1)}{4} \tag{13}$$

and

$$\lim_{n\to\infty}\frac{\log|\widetilde{I}_{n}|}{n^{2}\log|q_{1}|}=-(1-\gamma)\frac{(1+\beta)^{2}}{2}+\gamma(1+\beta)+\frac{\beta^{2}}{2}=-\frac{\sqrt{5}(\sqrt{5}+1)(\gamma_{0}-\gamma)}{2(\sqrt{5}-1)}<0. \tag{14}$$

Now let us show that $T_{q}(z)$ cannot be rational. Suppose, on contrary, that $T_{q}(z)=a/b$ for some integers $a$ and $b\neq 0$. Then from 10

$$b\widetilde{I}_{n}=B_{n}a-A_{n}b\in\mathbb{Z}\qquad(n=1,2,\dots).$$

Recalling that 12 yields $I_{n}\neq 0$ for $n$ large, we conclude that $|b\widetilde{I}_{n}|\geq 1$. But, by 14, we have $|b\widetilde{I}_{n}|\to 0$ as $n\to\infty$. The contradiction implies that $T_{q}(z)\notin\mathbb{Q}$.

We leave to the reader the derivation of estimate 2 from 10, 13, and 14 by letting $a_{n}=A_{n}$ and $b_{n}=B_{n}$ in the following standard lemma (compare \[2, Section~11.3, Exercise~3\]).

**Lemma** Let $\alpha$ be an irrational real number. Suppose that we have a sequence of rational approximations $a_{n}/b_{n}$ to $\alpha$ (where $a_{n},b_{n}\in\mathbb{Z}$ for $n=1,2,\dots$) such that the sequence $|b_{n}|$ tends to infinity with $n$,

$$\lim_{n\to\infty}\frac{\log|b_{n+1}|}{\log|b_{n}|}=1,$$

and with some constant $c>0$

$$\biggl|\alpha-\frac{a_{n}}{b_{n}}\biggr|<\frac{1}{|b_{n}|^{1+c}}$$

for all $n$ sufficiently large. Then for any $\varepsilon>0$ there exists a positive constant $b_{0}(\varepsilon)$ such that

$$\biggl|\alpha-\frac{a}{b}\biggr|>\frac{1}{b^{1+1/c+\varepsilon}}$$

for all integers $a$ and $b$ with $b\geq b_{0}(\varepsilon)$.

## 3. Related results

Although we are able to prove the irrationality of $T_{q}(z)$ only under the hypothesis $\gamma<\gamma_{0}=0.381966\dots$, it is expected that this hypothesis can be dropped, i.e., that $T_{q}(z)$ is irrational for all $z\in\mathbb{Q}\setminus\{0\}$ and $q\in\mathbb{Q}$ with $|q|>1$. This remains an open problem. The earlier method in \[9\] requires the condition $\gamma<1/3$ (which is worse, since $1/3<\gamma_{0}$) corresponding to the simpler choice $\beta=0$ in our notation. The choice $\beta=(\sqrt{5}-1)/2$ ensures the optimal value of $\gamma_{0}$ in terms of the construction presented here.

The Tschakaloff function 1 might be viewed as “half” of the theta series $\sum_{n\in\mathbb{Z}}z^{n-1/2}q^{-(n-1/2)^{2}}$. This viewpoint and Nesterenko’s theorem \[6\] on the transcendence of certain theta series imply the transcendence of $T_{q}(z)$ for $q$ algebraic, $|q|>1$, and $z=q^{k}$ with some $k\in\mathbb{Z}$, solving this case of the open problem. On the other hand, when $z$ and $q$ are multiplicatively independent, no transcendence results are known. This is part of a general problem posed by K. Mahler in \[5\] for analytic functions which satisfy functional equations (such as $T_{q}(z)=1+zT_{q}(z/q)$ for the function 1), but to which his method from \[5\] cannot be applied.

The constants $\beta=(\sqrt{5}-1)/2$ and $\gamma_{0}=1-\beta$, involved in the proof of the Theorem, are related to the golden mean (or golden section), the positive root of the polynomial $x^{2}-x-1$. It is quite curious that the golden mean and its generalizations (the so-called metallic means) also occur in other irrationality proofs related to Apéry’s theorem \[4\].

Finally, we mention that a special case of the $q$-binomial theorem implies the following explicit formula for the polynomial 4:

$$C_{k}(q)=(-1)^{k}\left[\frac{\thickness}{0}\right]{n}{k}_{q}q^{k(k+1)/2}$$

involving the $q$-binomial coefficients

$$\left[\frac{\thickness}{0}\right]{n}{k}_{q}=\frac{[n]_{q}!}{[k]_{q}!\,[n-k]_{q}!}\in\mathbb{Z}[q],$$

where $[0]_{q}!=1$ and, for $k=1,2,\dots$,

$$[k]_{q}!=\frac{(q-1)(q^{2}-1)(q^{3}-1)\dotsb(q^{k}-1)}{(q-1)^{k}}.$$

## Acknowledgments

It is a pleasure for me to thank Jonathan Sondow, who conceptually influenced the note by several very useful suggestions.

## References

- 1 F. Bernstein and O. Szász, Über Irrationalität unendlicher Kettenbrüche mit einer Anwendung auf die Reihe $\ldots$, Math. Ann. 76 (1915), 295–300.
- 2 J. M. Borwein and P. B. Borwein, Pi and the AGM: A study in analytic number theory and computational complexity, Canad. Math. Soc. Ser. Monogr. Adv. Texts, Wiley, 1987.
- 3 P. Bundschuh, Verschärfung eines arithmetischen Satzes von Tschakaloff, Portugal. Math. 33 (1974), no.˜1, 1–17.
- 4 D. Huylebrouck, Similarities in irrationality proofs for $\pi$, $\ln 2$, $\zeta(2)$ and $\zeta(3)$, Amer. Math. Monthly 108 (2001), no.˜3 (March), 222–231.
- 5 K. Mahler, Remarks on a paper by W. Schwarz, J. Number Theory 1 (1969), 512–521.
- 6 Yu. Nesterenko, Modular functions and transcendence problems, C. R. Acad. Sci. Paris Sér. I 322 (1996), no.˜10, 909–914.
- 7 Yu. V. Nesterenko, A few remarks on $\zeta(3)$, Math. Notes 59 (1996), no.˜6, 625–636.
- 8 A. van der Poorten, A proof that Euler missed… Apéry’s proof of the irrationality of $\zeta(3)$, An informal report, Math. Intelligencer 1 (1978/79), no.˜4, 195–203.
- 9 O. Szász, Über Irrationalität gewisser unendlicher Reihen, Math. Ann. 76 (1915), 485–487.
- 10 L. Tschakaloff, Arithmetische Eigenschaften der unendlichen Reihe $\ldots$, Math. Ann. 80 (1919), 62–74.
