# On a problem of Pillai with Fibonacci numbers and powers of $2$

Mahadi Ddamulira, Florian Luca and Mihaja Rakotomalala

## Abstract.

In this paper, we find all all integers $c$ having at least two representations as a difference between a Fibonacci number and a power of $2$.

## 1. Introduction

Let $\{F_{n}\}_{n\geq 0}$ be the sequence of Fibonacci numbers given by $F_{0}=0$, $F_{1}=1$ and

$$F_{n+2}=F_{n+1}+F_{n}\quad{\text{\rm for all}}\quad n\geq 0.$$

Its first few terms are

$$1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597,2584,4181,\ldots$$

In 1936 (see [6, 7]), Pillai showed that if $a$ and $b$ are coprime then there exists $c_{0}(a,b)$ such that if $c>c_{0}(a,b)$ is an integer, then the equation $c=a^{x}-b^{y}$ has at most one positive integer solution $(x,y)$. In the special case $(a,b)=(3,2)$ which was studied before Pillai by Herschfeld [3, 4], Pillai conjectured that the only integers $c$ admitting two representations of the form $3^{x}-2^{y}$ are given by

$$1=3-2=3^{2}-2^{3},\qquad-5=3-2^{3}=3^{3}-2^{5},\qquad-13=3-2^{4}=3^{5}-2^{8}.$$

This was confirmed by R. J. Stroeker and Tijdeman in 1982 (see [8]). Here we study a related problem and find all positive integers $c$ admitting two representations of the form $F_{n}-2^{m}$ for some positive integers $n$ and $m$. We assume that representations with $n\in\{1,2\}$ (for which $F_{1}=F_{2}$) count as one representation just to avoid trivial “parametric families” such as $1-2^{m}=F_{1}-2^{m}=F_{2}-2^{m}$, and so we always assume that $n\geq 2$. Notice the solutions

$$\begin{align*}1&=&5-4=3-2(=F_{5}-2^{2}=F_{4}-2^{1}),\\ -1&=&3-4=1-2(=F_{4}-2^{2}=F_{2}-2^{1}),\\ -3&=&5-8=1-4=13-16(=F_{5}-2^{3}=F_{2}-2^{2}=F_{7}-2^{4}),\\ 5&=&21-16=13-8(=F_{8}-2^{4}=F_{7}-2^{3}),\\ 0&=&8-8=2-2(=F_{6}-2^{3}=F_{3}-2^{1}), \tag{1}\\ -11&=&21-32=5-16(=F_{8}-2^{5}=F_{5}-2^{4}),\\ -30&=&34-64=2-32(=F_{9}-2^{6}=F_{3}-2^{5})\\ 85&=&4181-4096=89-4(=F_{19}-2^{12}=F_{11}-2^{2}).\end{align*}$$

We prove the following theorem.

**Theorem 1.** The only integers $c$ having at least two representations of the form $F_{n}-2^{m}$ are $c\in\{0,1,-1,-3,5,-11,-30,85\}$. Furthermore, for each $c$ in the above set, all its representations of the form $F_{n}-2^{m}$ with integers $n\geq 2$ and $m\geq 1$ appear in the list (1).

## 2. A lower bound for a linear forms in logarithms of algebraic numbers

In this section, we state a result concerning lower bounds for linear forms in logarithms of algebraic numbers, which will be used in the proof of our theorem.

Let $\eta$ be an algebraic number of degree $d$, whose minimal polynomial over the integers is

$$g(x)=a_{0}\prod_{i=1}^{d}(x-\eta^{(i)}).$$

The logarithmic height of $\eta$ is defined as

$$h(\eta)=\frac{1}{d}\left(\log|a_{0}|+\sum_{i=1}^{d}\log\max\{|\eta^{(i)}|,1\}\right).$$

Let ${\mathbb{L}}$ be an algebraic number field and $d_{{\mathbb{L}}}$ be the degree of the field ${\mathbb{L}}$. Let $\eta_{1},\eta_{2},\ldots,\eta_{l}\in{\mathbb{L}}$ not $0$ or $1$ and $d_{1},\ldots,d_{l}$ be nonzero integers. We put

$$D=\max\{|d_{1}|,\ldots,|d_{l}|,3\},$$

and put

$$\Lambda=\prod_{i=1}^{l}\eta_{i}^{d_{i}}-1.$$

Let $A_{1},\ldots,A_{l}$ be positive integers such that

$$A_{j}\geq h^{\prime}(\eta_{j}):=\max\{d_{{\mathbb{L}}}h(\eta_{j}),|\log\eta_{j}|,0.16\}\quad{\text{\rm for}}\quad j=1,\ldots,l.$$

The following result is due to Matveev [5].

**Theorem 2.** If $\Lambda\neq 0$ and ${\mathbb{L}}\subset{{\rm I\!R}}$, then

$$\log|\Lambda|>-1.4\cdot 30^{l+3}l^{4.5}d_{{\mathbb{L}}}^{2}(1+\log d_{{\mathbb{L}}})(1+\log D)A_{1}A_{2}\cdots A_{l}.$$

## 3. Proof of Theorem 1

Assume that $(n,m)\neq(n_{1},m_{1})$ are such that

$$F_{n}-2^{m}=F_{n_{1}}-2^{m_{1}}.$$

If $m=m_{1}$, then $F_{n}=F_{n_{1}}$ and since $\min\{n,n_{1}\}\geq 2$, we get that $n=n_{1}=2$, so $(n,m)=(n_{1},m_{1})$, which is not the case. Thus, $m\neq m_{1}$, and we may assume that $m>m_{1}$. Since

$$F_{n}-F_{n_{1}}=2^{m}-2^{m_{1}}, \tag{2}$$

and the right–hand side is positive, we get that the left–hand side is also positive and so $n>n_{1}$. Thus, $n\geq 3$ and $n_{1}\geq 2$. We use the Binet formula

$$F_{k}=\frac{\alpha^{k}-\beta^{k}}{\alpha-\beta}\qquad{\text{\rm for~all}}\qquad k\geq 0,$$

where $(\alpha,\beta)=((1+{\sqrt{5}})/2,(1-{\sqrt{5}})/2)$ are the roots of the characteristic equation $x^{2}-x-1=0$ of the Fibonacci sequence. It is well-known that

$$\alpha^{k-2}\leq F_{k}\leq\alpha^{k-1}\qquad{\text{\rm for~all}}\qquad k\geq 1.$$

In (2) we have

$$\begin{align*}\alpha^{n-4}&\leq&F_{n-2}\leq F_{n}-F_{n_{1}}=2^{m}-2^{m_{1}}<2^{m}, \tag{3}\\ \alpha^{n-1}&\geq&F_{n}>F_{n}-F_{n_{1}}=2^{m}-2^{m_{1}}\geq 2^{m-1},\end{align*}$$

therefore

$$n-4<c_{1}m\quad{\text{\rm and}}\quad n-1>c_{1}(m-1),\quad{\text{\rm where}}\quad c_{1}=\log 2/\log\alpha=1.4402\ldots. \tag{4}$$

If $n<400$, then $m<300$. We ran a computer program for $2\leq n_{1}<n\leq 400$ and $1\leq m_{1}<m<300$ and found only the solutions from list (1). From now, on, $n\geq 400$. By the above inequality (4), we get that $n>m$. Thus, we get

$$\begin{aligned}\left|\frac{\alpha^{n}}{\sqrt{5}}-2^{m}\right|&=&\left|\frac{\beta^{n}}{\sqrt{5}}+\frac{\alpha^{n_{1}}-\beta^{n_{1}}}{\sqrt{5}}-2^{m_{1}}\right|\leq\frac{\alpha^{n_{1}}+2}{\sqrt{5}}+2^{m_{1}}\\ &\leq&\frac{2\alpha^{n_{1}}}{\sqrt{5}}+2^{m_{1}}<2\max\{\alpha^{n_{1}},2^{m_{1}}\}.\end{aligned}$$

Dividing by $2^{m}$ we get

$$\left|{\sqrt{5}}^{-1}\alpha^{n}2^{-m}-1\right|<2\max\left\{\frac{\alpha^{n_{1}}}{2^{m}},2^{m_{1}-m}\right\}<\max\{\alpha^{n_{1}-n+6},2^{m_{1}-m+1}\}, \tag{5}$$

where for the last right–most inequality above we used (3) and the fact that $2<\alpha^{2}$. For the left–hand side above, we use Theorem 2 with the data

$$l=3,~\eta_{1}={\sqrt{5}},~\eta_{2}=\alpha,~\eta_{3}=2,~d_{1}=-1,~d_{2}=n,~d_{3}=-m.$$

We take ${\mathbb{L}}={\mathbb{Q}}({\sqrt{5}})$ for which $d_{\mathbb{L}}=2$. Then we can take $A_{1}=2h(\eta_{1})=\log 5,$ $A_{2}=2h(\eta_{2})=\log\alpha,~A_{3}=2h(\eta_{3})=2\log 2$. We take $D=n$. We have

$$\Lambda={\sqrt{5}}^{-1}\alpha^{n}2^{-m}-1.$$

Clearly, $\Lambda\neq 0$, for if $\Lambda=0$, then $\alpha^{2n}\in{\mathbb{Q}}$, which is false. The left–hand side of (6) is bounded, by Theorem 2, as

$$\log|\Lambda|>-1.4\times 30^{6}\times 3^{4.5}\times 2^{2}(1+\log 2)(1+\log n)(\log 5)(2\log\alpha)(2\log 2).$$

Comparing with (5), we get

$$\min\{(n-n_{1}-6)\log\alpha,(m-m_{1}-1)\log 2\}<1.1\times 10^{12}(1+\log n),$$

which gives

$$\min\{(n-n_{1})\log\alpha,(m-m_{1})\log 2\}<1.2\times 10^{12}(1+\log n).$$

Now the argument splits into two cases.

Case 1. $\min\{(n-n_{1})\log\alpha,(m-m_{1})\log 2\}=(n-n_{1})\log\alpha$.

In this case, we rewrite (2) as

$$\left|\frac{(\alpha^{n-n_{1}}-1)}{\sqrt{5}}\alpha^{n_{1}}-2^{m}\right|=\left|\frac{\beta^{n}-\beta^{n_{1}}}{\sqrt{5}}-2^{m_{1}}\right|<2^{m_{1}}+1\leq 2^{m_{1}+1},$$

so

$$\left|\left(\frac{\alpha^{n-n_{1}}-1}{\sqrt{5}}\right)\alpha^{n_{1}}2^{-m}-1\right|<2^{m_{1}-m-1}. \tag{6}$$

Case 2. $\min\{(n-n_{1})\log\alpha,(m-m_{1})\log 2\}=(m-m_{1})\log 2$.

In this case, we rewrite (2) as

$$\left|\frac{\alpha^{n}}{\sqrt{5}}-2^{m_{1}}(2^{m-m_{1}}-1)\right|=\left|\frac{\beta^{n}+\alpha^{n_{1}}-\beta^{n_{1}}}{\sqrt{5}}\right|<\frac{\alpha^{n_{1}}+2}{\sqrt{5}}<\alpha^{n_{1}},$$

so

$$\left|({\sqrt{5}}(2^{m-m_{1}}-1))^{-1}\alpha^{n}2^{-m_{1}}-1\right|<\frac{\alpha^{n_{1}}}{2^{m}-2^{m_{1}}}\leq\frac{2\alpha^{n_{1}}}{2^{m}}\leq 2\alpha^{n_{1}-n+4}<\alpha^{n_{1}-n+6}. \tag{7}$$

Inequalities (6) and (7) suggest studying lower bounds for the absolute values of

$$\Lambda_{1}=\left(\frac{\alpha^{n-n_{1}}-1}{\sqrt{5}}\right)\alpha^{n_{1}}2^{-m}-1\quad{\text{\rm and}}\quad\Lambda_{2}=({\sqrt{5}}(2^{m-m_{1}}-1))^{-1}\alpha^{n}2^{-m_{1}}-1.$$

We apply again Theorem 2. We take in both cases $l=3,~Ê\eta_{2}=\alpha,~\eta_{3}=2$. For $\Lambda_{1}$, we have $d_{2}=n_{1},~d_{3}=-m$, while for $\Lambda_{2}$ we have $d_{2}=n,~d_{3}=-m_{1}$. In both cases we take $D=n$. We take

$$\eta_{1}=\frac{\alpha^{n-n_{1}}-1}{\sqrt{5}},\quad{\text{\rm or}}\quad\eta_{1}={\sqrt{5}}(2^{m-m_{1}}-1),$$

according to whether we work with $\Lambda_{1}$ or $\Lambda_{2}$, respectively. For $\Lambda_{1}$ we have $d_{1}=1$ and for $\Lambda_{2}$ we have $d_{1}=-1$. In both cases ${\mathbb{L}}={\mathbb{Q}}({\sqrt{5}})$ for which $d_{\mathbb{L}}=2$. The minimal polynomial of $\eta_{1}$ divides

$$5X^{2}-5F_{n-n_{1}}X-((-1)^{n-n_{1}}+1-L_{n-n_{1}})\quad{\text{\rm or}}\quad X^{2}-5(2^{m-m_{1}}-1)^{2},$$

respectively, where $\{L_{k}\}_{k\geq 0}$ is the Lucas companion sequence of the Fibonacci sequence given by $L_{0}=2,~L_{1}=1$, $L_{k+2}=L_{k+1}+L_{k}$ for $k\geq 0$ for which its Binet formula of the general term is

$$L_{k}=\alpha^{k}+\beta^{k}\qquad{\text{\rm for ~all}}\qquad k\geq 0.$$

Thus,

$$h(\eta_{1})\leq\frac{1}{2}\left(\log 5+\log\left(\frac{\alpha^{n-n_{1}}+1}{\sqrt{5}}\right)\right)\quad{\text{\rm or}}\quad\log({\sqrt{5}}(2^{m-m_{1}}-1), \tag{8}$$

respectively. In the first case,

$$h(\eta_{1})<\frac{1}{2}\log(2{\sqrt{5}}\alpha^{n-n_{1}})<\frac{1}{2}(n-n_{1}+4)\log\alpha<7\times 10^{11}(1+\log n), \tag{9}$$

and in the second case

$$h(\eta_{1})<\log(8\times 2^{m-m_{1}})=(m-m_{1}+3)\log 2<1.3\times 10^{12}(1+\log n).$$

So, in both cases, we can take $A_{1}=2.6\times 10^{12}(1+\log n).$ We have to justify that $\Lambda_{i}\neq 0$ for $i=1,2$. But $\Lambda_{1}=0$ means

$$(\alpha^{n-n_{1}}-1)\alpha^{n_{1}}={\sqrt{5}}\times 2^{m}.$$

Conjugating this relation in ${\mathbb{Q}}$, we get that

$$(\alpha^{n-n_{1}}-1)\alpha^{n_{1}}=-(\beta^{n-n_{1}}-1)\beta^{n_{1}}. \tag{10}$$

The absolute value of the left-hand side is at least $\alpha^{n}-\alpha^{n_{1}}\geq\alpha^{n-2}\geq\alpha^{398}$, while the absolute value of the right–hand side is at most $(|\beta|^{n-n_{1}}+1)|\beta|^{n_{1}}<2$, which is a contradiction. As for $\Lambda_{2}$, note that $\Lambda_{2}=0$ implies $\alpha^{2n}\in{\mathbb{Q}}$, which is not possible. We then get that

$$\log|\Lambda_{i}|>-1.4\times 30^{6}\times 3^{4.5}\times 2^{2}(1+\log 2)(1+\log n)(2.6\times 10^{12}(1+\log n))2(\log 2)\log\alpha,$$

for $i=1,2$. Thus,

$$\log|\Lambda_{i}|>-1.7\times 10^{24}(1+\log n)^{2}\quad{\text{\rm for}}\quad i=1,2.$$

Comparing these with (6) and (7), we get that

$$(m-m_{1}-1)\log 2<1.7\times 10^{24}(1+\log n)^{2},\quad(n-n_{1}-6)\log\alpha<1.7\times 10^{24}(1+\log n)^{2},$$

according to whether we are in Case 1 or in Case 2. Thus, in both Case 1 and Case 2, we have

$$\begin{align*}\min\{(n-n_{1})\log\alpha,(m-m_{1})\log 2\}&<&1.2\times 10^{12}(1+\log n)\\ \max\{(n-n_{1})\log\alpha,(m-m_{1})\log 2\}&<&1.8\times 10^{24}(1+\log n)^{2}. \tag{11}\end{align*}$$

We now finally rewrite equation (2) as

$$\left|\frac{(\alpha^{n-n_{1}}-1)}{\sqrt{5}}\alpha^{n_{1}}-2^{m_{1}}(2^{m-m_{1}}-1)\right|=\left|\frac{\beta^{n}-\beta^{n_{1}}}{\sqrt{5}}\right|<|\beta|^{n_{1}}=\frac{1}{\alpha^{n_{1}}}.$$

We divide both sides above by $2^{m}-2^{m_{1}}$ getting

$$\begin{align*}\left|\left(\frac{\alpha^{n-n_{1}}-1}{{\sqrt{5}}(2^{m-m_{1}}-1)}\right)\alpha^{n_{1}}2^{-m_{1}}-1\right|&<&\frac{1}{\alpha^{n_{1}}(2^{m}-2^{m_{1}})}\leq\frac{2}{\alpha^{n_{1}}2^{m}} \tag{12}\\ &\leq&2\alpha^{4-n-n_{1}}\leq\alpha^{4-n},\end{align*}$$

because $\alpha^{n_{1}}\geq\alpha^{2}>2$. To find a lower-bound on the left–hand side above, we use again Theorem 2 with the data

$$l=3,~\eta_{1}=\frac{\alpha^{n-n_{1}}-1}{{\sqrt{5}}(2^{m-m_{1}}-1)},~\eta_{2}=\alpha,~\eta_{3}=2,~d_{1}=1,~d_{2}=n_{1},~d_{3}=-m_{1},~D=n.$$

We have ${\mathbb{L}}={\mathbb{Q}}({\sqrt{5}})$ with $d_{\mathbb{L}}=2$. Using that $h(x/y)\leq h(x)+h(y)$ for any two nonzero algebraic numbers $x$ and $y$, we have

$$\begin{aligned}h(\eta_{1})&\leq&h\left(\frac{\alpha^{n-n_{1}}-1}{\sqrt{5}}\right)+h(2^{m-m_{1}}+1)<\log(2{\sqrt{5}}\alpha^{n-n_{1}})+\log(2^{m-m_{1}}+1)\\ &\leq&(n-n_{1})\log\alpha+(m-m_{1})\log 2+\log(2{\sqrt{5}})+1<2\times 10^{24}(1+\log n)^{2},\end{aligned}$$

where in the above chain of inequalities we used the arguments from (8) and (9) as well as the bound (11). So, we can take $A_{1}=4\times 10^{24}(1+\log n)^{2}$ and certainly $A_{2}=\log\alpha$ and $A_{3}=2\log 2$. We need to show that if we put

$$\Lambda_{3}=\frac{(\alpha^{n-n_{1}}-1)}{\sqrt{5}}\alpha^{n_{1}}-2^{m_{1}}(2^{m-m_{1}}-1),$$

then $\Lambda_{3}\neq 0$. But $\Lambda_{3}=0$ leads to

$$(\alpha^{n-n_{1}}-1)\alpha^{n_{1}}={\sqrt{5}}(2^{m}-2^{m_{1}}),$$

which upon conjugation in ${\mathbb{L}}$ leads to (10), which we have seen that it is impossible. Thus, $\Lambda_{3}\neq 0$. Theorem 2 gives

$$\log|\Lambda_{3}|>-1.4\times 30^{6}\times 3^{4.5}\times 2^{2}(1+\log 2)(1+\log n)(4\times 10^{24}(1+\log n)^{2})2(\log 2)\log\alpha,$$

which together with (12) gives

$$(n-3)\log\alpha<3\times 10^{36}(1+\log n)^{3},$$

leading to $n<7\times 10^{42}$.

Now we need to reduce the bound. To do so, we make use several times of the following result, which is a slight variation of a result due to Dujella and Pethő which itself is a generalization of a result of Baker and Davenport [1]. For a real number $x$, we put $||x||=\min\{|x-n|\,:\,n\in{{\mathchoice{\hbox{$\sf\textstyle Z\kern-3.99994ptZ$}}{\hbox{$\sf\textstyle Z\kern-3.99994ptZ$}}{\hbox{$\sf\scriptstyle Z\kern-2.10002ptZ$}}{\hbox{$\sf\scriptscriptstyle Z\kern-0.99998ptZ$}}}}\}$ for the distance from $x$ to the nearest integer.

**Lemma 3.** Let $M$ be a positive integer, let $p/q$ be a convergent of the continued fraction of the irrational $\tau$ such that $q>6M$, and let $A,B,\mu$ be some real numbers with $A>0$ and $B>1$. Let $\varepsilon:=||\mu q||-M||\tau q||$. If $\varepsilon>0$, then there is no solution to the inequality

$$0<m\tau-n+\mu<AB^{-k},$$

in positive integers $m,n$ and $k$ with

$$m\leq M\qquad{\text{and}}\qquad k\geq\dfrac{\log(Aq/\varepsilon)}{\log B}.$$

We return first to (5) and put

$$\Gamma=n\log\alpha-m\log 2-\log{\sqrt{5}}.$$

Assume that $\min\{n-n_{1},m-m_{1}\}\geq 20$ and we go to (5). This is not a very restrictive assumption since, as we shall see immediately, if this condition fails then we do the following:

- if $n-n_{1}<20$ but $m-m_{1}\geq 20$, we go to (6);

- if $n-n_{1}\geq 20$ but $m-m_{1}<20$, we go to (7);

- if both $n-n_{1}<20$ and $m-m_{1}<20$, we go to (12).

In (5), since $|e^{\Gamma}-1|=|\Lambda|<1/4$, we get that $|\Gamma|<1/2$. Since $|x|<2|e^{x}-1|$ holds for all $x\in(-1/2,1/2)$, we get that

$$|\Gamma|<2\max\{\alpha^{n_{1}-n+6},2^{m-m_{1}+1}\}\leq\max\{\alpha^{n_{1}-n+8},2^{m_{1}-m+2}\}.$$

Assume $\Gamma>0$. Then

$$0<n\left(\frac{\log\alpha}{\log 2}\right)-m+\frac{\log(1/{\sqrt{5}})}{\log 2}<\max\left\{\frac{\alpha^{8}}{(\log 2)\alpha^{n-n_{1}}},\frac{4}{(\log 2)2^{m-m_{1}}}\right\}.$$

We apply Lemma 3 with

$$\tau=\frac{\log\alpha}{\log 2},\quad\mu=\frac{\log(1/{\sqrt{5}})}{\log 2},\quad(A,B)=(68,\alpha)\quad{\text{\rm or}}\quad(6,2).$$

We let $\tau=[a_{0},a_{1},a_{2},\ldots]=[0,1,2,3,1,2,3,2,4,\ldots]$ be the continued fraction of $\tau$. We take $M=7\times 10^{42}$. We take

$$\frac{p}{q}=\frac{p_{149}}{q_{149}}={\frac{\scriptstyle 75583009274523299909961213530369339183941874844471761873846700783141852920}{\scriptstyle 108871285052861946543251595260369738218462010383323482629611084407107090003}}$$

where $q>10^{74}>6M$. We have $\varepsilon>0.09$, therefore either

$$n-n_{1}\leq\frac{\log(68q/0.09)}{\log\alpha}<369\quad{\text{\rm or}}\quad m-m_{1}\frac{\log(6q/0.09)}{\log 2}<253.$$

Thus we have that either $n-n_{1}\leq 368$ or $m-m_{1}\leq 252$. A similar conclusion is obtained when $\Gamma<0$.

In case $n-n_{1}\leq 368$, we go to (6). There, we assume that $m-m_{1}\geq 20$. We put

$$\Gamma_{1}=n_{1}\log\alpha-m\log 2+\log\left(\frac{\alpha^{n-n_{1}}-1}{\sqrt{5}}\right).$$

Then (6) implies that

$$|\Gamma_{1}|<\frac{4}{2^{m-m_{1}}}.$$

Assume $\Gamma_{1}>0$. Then

$$0<n_{1}\left(\frac{\log\alpha}{\log 2}\right)-m+\frac{\log((\alpha^{n-n_{1}}-1)/{\sqrt{5}})}{\log 2}<\frac{4}{(\log 2)2^{m-m_{1}}}<\frac{6}{2^{m-m_{1}}}.$$

We keep the same $\tau,~M,~q$, $(A,B)=(6,2)$ and put

$$\mu_{k}=\frac{\log((\alpha^{k}-1)/{\sqrt{5}})}{\log 2},\qquad k=1,2,\ldots,368.$$

We have problems at $k\in\{4,12\}$. We discard these values and we will treat them later. For the remaining values of $k$, we get $\varepsilon>0.001$. Hence, by Lemma 3, we get

$$m-m_{1}<\frac{\log(6q/0.001)}{\log 2}<259.$$

Thus, $n-n_{1}\leq 368$ implies $m-m_{1}\leq 258$, unless $n-n_{1}\in\{4,12\}$. A similar conclusion is reached if $\Gamma_{1}<0$ with the same two exceptions for $n-n_{1}\in\{4,12\}$. The reason we have a problem at $k\in\{4,8\}$ is because

$$\frac{\alpha^{4}-1}{\sqrt{5}}=\alpha^{2}\quad{\text{\rm and}}\quad\frac{\alpha^{12}-1}{\sqrt{5}}=2^{3}\alpha^{6}.$$

So,

$$\Gamma_{1}=(n_{1}+2)\tau-m,\quad{\text{\rm or}}\quad(n_{1}+6)\tau-(m-3)\quad{\text{\rm when}}\quad k=4,12,\quad{\text{\rm respectively}}.$$

Thus we get that

$$\left|\tau-\frac{m}{n_{1}+2}\right|<\frac{4}{2^{m-m_{1}}(n_{1}+2)}\quad{\text{\rm or}}\quad\left|\tau-\frac{m-3}{n_{1}+6}\right|<\frac{4}{2^{m-m_{1}}(n_{1}+6)}.$$

Assume $m-m_{1}>150$. Then $2^{m-m_{1}}>8\times(8\times 10^{42})>8\times(n_{1}+6)$, therefore

$$\frac{4}{2^{m-m_{1}}(n_{1}+2)}<\frac{1}{2(n_{1}+2)^{2}}\quad{\text{\rm and}}\quad\frac{4}{2^{m-m_{1}}(n_{1}+6)}<\frac{1}{2(n_{1}+6)^{2}}.$$

By a criterion of Legendre, it follows that $m/(n_{1}+2)$ or $(m+3)/(n_{1}+6)$ are convergents of $\tau$, respectively. So, say one of $m/(n_{1}+2)$ or $m/(n_{1}+6)$ is of the form $p_{k}/q_{k}$ for some $k=0,1,2,\ldots,99$. Here we use that $q_{99}>8\times 10^{42}>n_{1}+6$. Then

$$\frac{1}{(a_{k}+2)q_{k}^{2}}<\left|\tau-\frac{p_{k}}{q_{k}}\right|.$$

Since $\max\{a_{k}:k=0,\ldots,99\}=134$, we get that

$$\frac{1}{136q_{k}^{2}}<\frac{4}{2^{m-m_{1}}q_{k}}\quad{\text{\rm and}}\quad q_{k}\quad{\text{\rm divides~one~of}}\quad\{n_{1}+2,~n_{1}+6\}.$$

Thus

$$2^{m-m_{1}}\leq 4\times 136(n_{1}+6)<4\times 136\times 8\times 10^{42}$$

giving $m-m_{1}\leq 151$. Hence, even in the case $n-n_{1}\in\{4,12\}$, we still keep the conclusion that $m-m_{1}\leq 258$.

Now let us assume that $m-m_{1}\leq 252$. Then we go to (7). We write

$$\Gamma_{2}=n\log\alpha-m_{1}\log 2+\log(1/({\sqrt{5}}(2^{m-m_{1}}-1))).$$

We assume that $n-n_{1}\geq 20$. Then

$$|\Gamma_{2}|<\frac{2\alpha^{6}}{\alpha^{n-n_{1}}}.$$

Assuming $\Gamma_{2}>0$, we get

$$0<n\left(\frac{\log\alpha}{\log 2}\right)-m_{1}+\frac{\log(1/({\sqrt{5}}(2^{m-m_{1}}-1)))}{\log 2}<\frac{2\alpha^{6}}{(\log 2)\alpha^{n-n_{1}}}<\frac{52}{\alpha^{n-n_{1}}}.$$

We apply again Lemma 3 with the same $\tau,~q,~M$, $(A,B)=(52,\alpha)$ and

$$\mu_{k}=\frac{\log(1/({\sqrt{5}}(2^{k}-1))}{\log 2}\quad{\text{\rm for}}\quad k=1,2,\ldots,252.$$

We get $\varepsilon>0.0005$, therefore

$$n-n_{1}<\frac{\log(52q/0.0005)}{\log\alpha}<379.$$

A similar conclusion is reached when $\Gamma_{2}<0$. To conclude, we first got that either $n-n_{1}\leq 368$ or $m-m_{1}\leq 252$. If $n-n_{1}\leq 368$, then $m-m_{1}\leq 258$, and if $m-m_{1}\leq 252$, then $n-n_{1}\leq 378$. In conclusion, we always have $n-n_{1}<380$ and $m-m_{1}<260$.

Finally we go to (12). We put

$$\Gamma_{3}=n_{1}\log\alpha-m_{1}\log 2+\log\left(\frac{\alpha^{n-n_{1}}-1}{{\sqrt{5}}(2^{m-m_{1}}-1)}\right).$$

Since $n\geq 400$, (12) tells us that

$$|\Gamma|<\frac{2}{\alpha^{n-3}}=\frac{2\alpha^{3}}{\alpha^{n}}.$$

Assume that $\Gamma_{3}>0$. Then

$$0<n_{1}\left(\frac{\log\alpha}{\log 2}\right)-m_{1}+\frac{\log((\alpha^{k}-1)/{\sqrt{5}}(2^{\ell}-1))}{\log 2}<\frac{2\alpha^{3}}{(\log 2)\alpha^{n}}<\frac{13}{\alpha^{n}}$$

where $(k,l):=(n-n_{1},m-m_{1})$. We apply again Lemma 3 with the same $\tau,~M,~q$, $(A,B)=(13,\alpha)$ and

$$\mu_{k,l}=\frac{\log((\alpha^{k}-1)/{\sqrt{5}}(2^{\ell}-1))}{\log 2}\quad{\text{\rm for}}\quad 1\leq k\leq 379,~1\leq l\leq 259.$$

We have a problem at $(k,l)=(4,1),~(12,1)$ (as for the case of (6)) and additionally for $(k,l)=(8,2)$ since

$$\frac{\alpha^{8}-1}{{\sqrt{5}}(2^{2}-1)}=\alpha^{4}.$$

We discard the cases $(k,l)=(4,1),~(12,1),(8,2)$ for the time being. For the remaining ones, we get $\varepsilon>7\times 10^{-6}$, so we get

$$n\leq\frac{\log(13q/(7\times 10^{-6}))}{\log\alpha}<385.$$

A similar conclusion is reached when $\Gamma_{3}<0$. Hence $n<400$. Now we look at the cases $(k,l)=(4,1),~(12,1),~(8,2)$. The cases $(k,l)=(4,1),~(12,1)$ can be treated as we did before when we showed that $n-n_{1}\leq 368$ implies $m-m_{1}\leq 258$. The case when $(k,l)=(8,2)$ can be dealt with similarly as well. Namely, it gives

$$|(n_{1}+4)\tau-m_{1}|<\frac{13}{\alpha^{n}}.$$

Hence

$$\left|\tau-\frac{m_{1}}{n_{1}+4}\right|<\frac{13}{(n_{1}+4)\alpha^{n}}. \tag{13}$$

Since $n\geq 400$, then $\alpha^{n}>2\times 13\times(8\times 10^{42})>2\times 13(n_{1}+4)$, which shows that the right–hand side of inequality (13) is at most $2/(n_{1}+4)^{2}$. By Legendre’s criterion, $m/(n_{1}+4)=p_{k}/q_{k}$ for some $k=0,1,\ldots,99$. We then get by an argument similar to a previous one that

$$\alpha^{n}\leq 13\times 136\times(8\times 10^{42})$$

giving $n\leq 220$. So, the conclusion is that $n<400$ holds also in the case of the pair $(k,l)=(8,2)$. However, this contradicts our working assumption that $n\geq 400$.

Theorem 1 is therefore proved.   $\sqcap$$\sqcup$

## Acknowledgements

We thank the referee for comments which improved the quality of this paper. We also thank J. J. Bravo for spotting a computational oversight in a previous version of this paper.

## References

- [1]  A. Baker and H. Davenport,“The equations $3x^{2}-2=y^{2}$ and $8x^{2}-7=z^{2}$”, Quart.J of Math. Ser.(2) 20 (1969), 129–137.
- [2] A. Dujella and A. Pethő, “A generalization of a theorem of Baker and Davenport”, Quart. J. Math. Oxford Ser. (2) 49 (1998), 291–306.
- [3]  A. Herschfeld, “The equation $2^{x}-3^{y}=d$”, Bull. Amer. Math. Soc. 41 (1935), 631.
- [4]  A. Herschfeld, “The equation $2^{x}-3^{y}=d$”, Bull. Amer. Math. Soc. 42 (1936), 231–234.
- [5] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers II”, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180; translation in Izv. Math. 64 (2000), 1217–1269.
- [6]  S. S. Pillai, “ On $a^{x}-b^{y}=c$”, J. Indian math. Soc. (N.S.) 2 (1936), 119–122.
- [7]  S. S. Pillai, “A correction to the paper ÒOn $a^{x}-b^{y}=c$Ó”, J. Indian math. Soc. 2 (1937), 215.
- [8]  R. J. Stroeker and R. Tijdeman, “Diophantine equations”, in Computational methods in number theory, Part II, vol. 155 of Math. Centre Tracts, Math. Centrum, Amsterdam, 1982, 321Ð369.
