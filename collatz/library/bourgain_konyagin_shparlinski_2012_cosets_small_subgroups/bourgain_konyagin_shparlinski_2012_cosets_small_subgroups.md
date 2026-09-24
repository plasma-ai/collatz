# Distribution of Elements of Cosets of Small Subgroups and Applications

Jean Bourgain, Sergei Konyagin and Igor Shparlinski

## Abstract.

We obtain a series of estimates on the number of small integers and small order Farey fractions which belong to a given coset of a subgroup of order $t$ of the group of units of the residue ring modulo a prime $p$, in the case when $t$ is small compared to $p$. We give two applications of these results: to the simultaneous distribution of two high degree monomials $x^{k_{1}}$ and $x^{k_{2}}$ modulo $p$ and to a question of J. Holden and P. Moree on fixed points of the discrete logarithm.

*Key words and phrases:* congruence, multiplicative group of residues, smooth number, discrete logarithm

*2000 Mathematics Subject Classification* Primary 11A15; Secondary 11L07, 11N25

## 1. Introduction

### 1.1. Estimates for the number of elements of small height in a coset of a small subgroup

We fix a prime number $p>2$. By ${\mathbb{F}_{p}}$ we denote the field of residues modulo $p$. For any element $x\in{\mathbb{F}_{p}}$ we define its integer height

$$|x|=\min\{|a|~:~a\in{\mathbb{Z}},\ a\equiv x\pmod{p}\}$$

and its rational height

$$\|x\|=\min\{\max(|a|,b)~:~a\in{\mathbb{Z}},b\in{\mathbb{N}},a\equiv bx\pmod{p}\}.$$

Note that by pigeonhole principle,

$$|x|\leq p/2,\quad\|x\|\leq\sqrt{p}.$$

Moreover, if $\|x\|\leq\sqrt{p/2}$ then the numbers $a\in{\mathbb{Z}}$, $b\in{\mathbb{N}}$ with $|a|\leq\|x\|,b\leq\|x\|$, $a\equiv bx\pmod{p}$ are uniquely defined. Also, the rational height is defined for a rational number $x$ as

$$\|x\|=\min\{\max(|a|,b)~:~a\in{\mathbb{Z}},b\in{\mathbb{N}},x=a/b\}.$$

As usual, we use $\mathbb{F}_{p}^{*}=\mathbb{F}_{p}\setminus\{0\}$ to denote the multiplicative group of $\mathbb{F}_{p}$.

If $t\mid p-1$ then there is a unique multiplicative subgroup $G\subseteq\mathbb{F}_{p}^{*}$. For $a\in\mathbb{F}_{p}$ we denote

$$aG=\{ag~:~g\in G\}.$$

Our aim is to estimate the cardinality of the sets

$$U(k,t,a)=\{x~:~x\in aG,|x|\leq k\},$$

$$V(k,t,a)=\{x~:~x\in aG,\|x\|\leq k\}.$$

These quantities are important for estimates of exponential sums in ${\mathbb{F}_{p}}$ and for analysis of distribution of cosets of $G$ in ${\mathbb{F}_{p}}$. Estimates for $\#U(k,t,a)$ and for $\#V(k,t,a)$ have been obtained in [17] and [5] where the case of “large” $t$ and $k$, that is, for $\log k\asymp\log t\asymp\log p$ (where $A\asymp B$ means that $A=O(B)$ and $B=O(A)$) has been studied. In this paper our main interest is related to the case of small $G$ ($\log t=o(\log p)$; in particular, $\log t\asymp\log\log p$). It is proved in [3] that in a very general situation with rather small $t$ and rather large $k$ we have $\#U(k,t,a)=o(t)$. For smaller $k$ (say, $k\leq p^{0.1}$) the problem is easier. In this paper we prove some explicit estimates of $\#U(k,t,a)$ and for $\#V(k,t,a)$ for such $k$ and small $G$ and apply these results to the problem of simultaneous distribution of two powers in ${\mathbb{F}_{p}}$ (see [1]). If both parameters $t$ and $k$ are very small we establish some upper bounds for $\#U(k,t,a)$ and for $\#V(k,t,a)$, usually much better than the trivial estimates

$$\#U(k,t,a)\leq\min\{2k,t\}\qquad\mbox{and}\qquad\#V(k,t,a)\leq\min\{2k^{2},t\}.$$

These results are applied to estimation of fixed points of the discrete logarithms.

We also noted that in the case when $k$ and $t$ are of about the same size one can estimate $\#U(k,t,a)$ by using the results and techniques of [7], based on [4, Theorem 1.1] that gives an explicit version of the sum-product theorem and of [8] which is based on estimates of [9] on the number of divisors in a short interval of an integer $n$

To formulate our results, we need some notation.

Let $x,y>0$. A positive integer $n$ is called $y$-smooth if it is composed of prime numbers up to $y$. The $\Psi(x,y)$ function is defined as the number of $y$-smooth positive integers that are up to $x$.

As usual, we use $(a,b)$ to denote the greatest common divisor of integers $a$ and $b$ (with $a^{2}+b^{2}>0$).

Finally, we also use $p_{k}$ to denote the $k$th prime.

We fix a prime number $p>2$. For any positive integer $1<k<p/2$ we define the quantity

$$r_{0}(k)=\left\lfloor\frac{\log(p/2)}{\log k}\right\rfloor \tag{1.1}$$

Furthermore, let $t\in{\mathbb{N}}$ be another parameter, then we define

$$s_{0}(k,t)=\max\left\{s~:~\binom{r_{0}(k)+s}{s}\leq t\right\}. \tag{1.2}$$

We observe that $r_{0}(k)$ decreases and $s_{0}(k,t)$ increases as $k$ and $t$ increase.

**Theorem 1.** For any $a\in\mathbb{F}_{p}^{*}$ we have

$$\#\{|x|~:~x\in U(k,t,a)\}\leq\Psi(k,p_{s+1})$$

where $s=s_{0}(k,t)$.

**Theorem 2.** Let $a\in\mathbb{F}_{p}^{*}$ and $x_{0}\in U(k,t,a)$

$$\#\{|x|~:~x\in U(k,t,a),\ (x,x_{0})=1\}\leq\Psi(k,p_{s})$$

where $s=s_{0}(k,t)$.

If the coset is $G$ itself then we can take $x_{0}=1$. Thus, we have the following estimate for the number of small elements in a subgroup.

**Corollary 3.** We have

$$\#\{|x|~:~x\in U(k,t,1)\}\leq\Psi(k,p_{s})$$

where $s=s_{0}(k,t)$.

**Remark 1.** If we are interested in counting the number of $x$ such that $x\in U(k,t,a)$ and $1\leq x\leq k$ then sometimes it is possible to estimate this number slightly better than in Theorem 1 by replacing $r_{0}(k)$ in the definition of $s_{0}(k,t)$ with

$$\widetilde{r_{0}}(k)=\left\lfloor\frac{\log p}{\log k}\right\rfloor.$$

A similar improvement can be made for Theorem 2 as well.

To study elements of small rational height in cosets of subgroups, we also define

$$r_{1}(k)=\left\lfloor r_{0}(k)/2\right\rfloor=\left\lfloor\frac{\log(p/2)}{2\log k}\right\rfloor.$$

If $r_{1}(k)\geq 1$ (that is, $k\leq(p/2)^{1/2}$) we also define

$$s_{1}(k,t)=\max\left\{s~:~\binom{r_{1}(k)+s}{s}\leq t\right\}.$$

Next, we denote for $s\in{\mathbb{N}}$

$${\tilde{\Phi}}(k,s)=\sum_{i=0}^{s}\binom{s}{i}\Psi(k,p_{i})\Psi(k,p_{s-i}).$$

Also, we consider that ${\tilde{\Phi}}(k,0)=1$.

**Theorem 4.** For any $a\in\mathbb{F}_{p}^{*}$ we have

$$\#\{|x|~:~x\in V(k,t,a)\}\leq{\tilde{\Phi}}(k,s+1)$$

where $s=s_{1}(k,t)$.

**Theorem 5.** We have

$$\#\{|x|~:~x\in V(k,t,1)\}\leq{\tilde{\Phi}}(k,s)$$

where $s=s_{1}(k,t)$.

Theorems 1–5 can be useful only for very small $k$. For example, if $k\gg p^{\delta}$ with a fixed $\delta>0$ then the estimates given by these theorems are trivial. However, using ideas of their proofs we can estimate $\#V(k,t,a)$ non-trivially for very small subgroups $G$ and and not too small $k$. In particular, if $\delta\in(0,1/10)$ is fixed and $k\asymp p^{\delta}$ then the following theorem is nontrivial for a certain range of $t$. Denote

$$r_{2}(k)=\left\lfloor\frac{\log(p/2)}{8\log k}-\frac{1}{4}\right\rfloor.$$

**Theorem 6.** Let $s\in{\mathbb{N}}$. For any $a\in\mathbb{F}_{p}^{*}$ we have

$$\#V(k,t,a)\leq\max\left(2{\tilde{\Phi}}(k^{2},s-1),\binom{r+s}{s}^{-1}t\right)$$

where $r=r_{2}(k)$.

We also have:

**Theorem 7.** Let $s\in{\mathbb{N}}$. We have

$$\#V(k,t,1)\leq\max\left(2{\tilde{\Phi}}(k,s-1),\binom{r+s}{s}^{-1}t\right)$$

where $r=r_{2}(k)$.

We do not prove analogs of Theorem 6 and 7 for integer heights. However, notice that some estimates for $\#U(k,t,a)$ can be deduced using the trivial inequality $\#U(k,t,a)\leq\#V(k,t,a)$.

### 1.2. On solutions of systems of congruences

A general problem is to estimate , for given $r$, $a_{i}$, $k_{i}$, $l_{i}$ $(i=1,\ldots,r)$, the number of solutions of a system of congruences

$$a_{i}x^{k_{i}}\equiv l_{i}+y_{i}\pmod{p} \tag{1.3}$$

in the box

$$(x,y_{1},\ldots,y_{r})\in{\mathbb{F}_{p}}^{*}\times\prod_{i=1}^{r}[1,N_{i}]. \tag{1.4}$$

For integers $1\leq k_{1}<\ldots<k_{r}<p-1$ which satisfy the conditions

$$(k_{i},p-1)<p^{1-\varepsilon},\qquad 1\leq i\leq r, \tag{1.5}$$

and

$$(k_{i}-k_{j},p-1)<p^{1-\varepsilon},\qquad 1\leq j<i\leq r, \tag{1.6}$$

J. Bourgain [2] has established the following result.

**Lemma 8.** Given $r\in{\mathbb{N}}$ and $\varepsilon>0$, there is $\delta>0$ depending only on $r$ and $\varepsilon$, such that for a sufficiently large prime $p$ and $1\leq k_{1}<\ldots<k_{r}<p-1$ satisfying (1.5) and (1.6), for $(a_{1},\ldots,a_{r})\in{\mathbb{F}_{p}}^{r}\setminus\{\mathbf{0}\}$ the bound holds

$$\max_{(a_{1},\ldots,a_{r})\in{\mathbb{F}_{p}}^{r}\setminus\{\mathbf{0}\}}\left|\sum_{x\in\mathbb{F}_{p}}\exp\left(\frac{2\pi i}{p}\left(a_{1}x^{k_{1}}+\ldots+a_{r}x^{k_{r}}\right)\right)\right|<p^{1-\delta}.$$

**Remark 2.** The condition (1.6) is essential, as for instance the example $x-x^{(p+1)/2}$ shows.

Using standard arguments, one can deduce from Lemma 8 the following.

**Corollary 9.** Given $r\in{\mathbb{N}}$ and $\varepsilon>0$, there are $\delta>0$ and $C$, depending only on $r$ and $\varepsilon$, with the following property. If $p>C$ is a prime and $1\leq k_{1}<\ldots<k_{r}<p-1$ satisfy (1.5) and (1.6) then for $(a_{1},\ldots,a_{r})\in{\mathbb{F}_{p}}^{r}\setminus\{\mathbf{0}\}$, $l_{1},\ldots,l_{r}\in{\mathbb{F}_{p}}$, and $N_{1},\ldots,N_{r}\in{\mathbb{N}}$, $N_{1},\ldots,N_{r}\leq p$, the number $N$ of solutions of the system of congruences (1.3) satisfies the inequalities

$$|N-N_{1}\cdots N_{r}/p^{r-1}|<p^{1-\delta}.$$

In particular, we have nontrivial solutions if

$$N_{1}\ldots N_{r}>p^{r-\delta}.$$

In [1, Theorem 17] the existence of solutions is proved under weaker restrictions on differences $k_{i}-k_{j}$, namely

$$(k_{i}-k_{j},p-1)<\frac{p}{B}\qquad(1\leq j<i\leq r)$$

instead of (1.6), where $B$ depends only on $r$ and $\varepsilon$, which however are not enough for getting an upper estimate on the number of solutions of the same order $N_{1}\cdots N_{r}/p^{r-1}$.

Furthermore, the estimates for the number of solutions of two congruences are given in [1, Theorem 19] in a more precise form under the conditions

$$(k_{i},p-1)<p^{1-\varepsilon}\quad(i=1,2)\qquad\mbox{and}\qquad(k_{1}-k_{2},p-1)<\frac{p-1}{2}. \tag{1.7}$$

More precisely, for

$$a_{1},a_{2}\in\mathbb{F}_{p}^{*},\quad l_{1},l_{2}\in{\mathbb{F}_{p}},\quad N_{1},N_{2}\in{\mathbb{N}}, \tag{1.8}$$

we define

$$I=\left\{\begin{matrix}x\in\mathbb{F}_{p}^{*}~:~&\kern-40.0pt\exists(n_{1},n_{2})\in[1,N_{1}]\times[1,N_{2}],\\
&a_{j}x^{k_{j}}\equiv l_{j}+n_{j}\pmod{p}\,(j=1,2)\end{matrix}\right\}.$$

Then by [1, Theorem 19], for every $\varepsilon>0$ there is $\eta>0$, such that the following holds. If $k_{1}$, $k_{2}$ satisfy (1.7) then for $1\leq N_{1},N_{2}\leq p$ and any $\delta\in(0,\eta)$ we have

$$\#I\geq\left(\frac{N_{1}N_{2}}{p}-Cp^{1-\delta}\right)\left(1-\max\left(\frac{2(k_{1}-k_{2},p-1)}{p-1},5\delta\right)\right), \tag{1.9}$$

where $C>0$ is an absolute constant.

**Remark 3.** The estimate is nontrivial if $\delta<1/5$ and $N_{1}N_{2}>Cp^{2-\delta}$.

Thus, the bound (1.9) gives a nontrivial estimate for the number of solutions under very weak assumptions on $k_{1}-k_{2}$. If $(k_{1}-k_{2},p-1)$ is essentially smaller than $p$ then we can get a better lower estimate.

**Theorem 10.** There exists an absolute constant $C>0$, and for every $\varepsilon>0$ there is $\eta>0$, such that the following holds. If $\Delta\in{\mathbb{N}}$, $k_{1}$, $k_{2}$, $\eta$, satisfy (1.7) as well as

$$1\leq N_{1},N_{2}\leq p,\quad\Delta\leq p^{\eta},$$

then

$$\#I\geq\left(\frac{N_{1}N_{2}}{p}-Cp\Delta^{-1}\right)\left(1-t^{-1}\max_{a\in{\mathbb{F}_{p}}^{*}}\#V(\Delta,t,a)\right), \tag{1.10}$$

where

$$t=\frac{p-1}{(k_{1}-k_{2},p-1)},$$

Using Theorem 10 and Theorem 6 one can estimate the number of solutions of a system of two congruences from below. We give some related examples.

### 1.3. Fixed points of the discrete logarithms

We consider some exponential congruences which are related to studying fixed points of the discrete logarithms in finite fields, see [6, 10, 14, 15, 16, 21]. For a prime $p$ we denote by $F(p)$ the number of solutions of the congruence

$$g^{h}\equiv h\pmod{p},\quad 1\leq g,h\leq p-1, \tag{1.11}$$

with arbitrary integers $g$ and $h$. J. Holden and P. Moree [16] have conjectured that

$$F(p)=(1+o(1))p. \tag{1.12}$$

It has been shown in [5] that $F(p)=p+O(p^{4/5+\varepsilon})$ for a set of primes of relative density $1$.

It is noted in [5, Bound (33)] that

$$F(p)\leq(p-1)\tau(p-1),$$

where $\tau(n)$ is the number of divisors of $n\in{\mathbb{N}}$. Therefore

$$F(p)\leq p\exp\left(\frac{(\log 2+o(1))\log p}{\log\log p}\right). \tag{1.13}$$

We note that in (1.13) and everywhere else in the paper, the argument of iterated logarithms is always assumed to be large enough so that the function is well-defined.

Towards the conjecture (1.12), here we prove the following upper estimate for $F(p)$.

**Theorem 11.** We have

$$F(p)=O(p).$$

We remark that though obtaining an asymptotic formula for $F(p)$ seems to be difficult, rather elementary arguments imply the lower bound

$$F(p)\geq p+O(p^{3/4+o(1)}). \tag{1.14}$$

It is likely that the arguments of [5] can be used to get a better remainder term in (1.14); we do not try to optimise it in this paper.

### 1.4. Notation

We recall that $U=O(V)$, $U\ll V$ and $V\gg U$ are all equivalent to the statement that the inequality $|U|\leq c\,V$ holds with some constant $c>0$. Sometimes we write $U=O_{\lambda}(V)$, $U\ll_{\lambda}V$ and $V\gg_{\lambda}U$ to emphasise that the implied constant may depend on a certain parameter $\lambda$. We also write $U\asymp V$ if $U\ll V\ll U$.

## 2. Distribution of Elements of Cosets of Small Subgroups

### 2.1. Proof of Theorem 1

Take a maximal possible set

$$\{x_{0},x_{1},\ldots,x_{\ell}\}\subseteq{\mathbb{Z}}$$

of multiplicatively independent elements of $U(k,t,a)$. We claim that

$$\ell\leq s. \tag{2.1}$$

Indeed, let

$$Y=\left\{x_{0}^{u_{0}}x_{1}^{u_{1}}\ldots x_{\ell}^{u_{\ell}}\in{\mathbb{Z}}~:~u_{0},\ldots,u_{\ell}\geq 0,\ u_{0}+\ldots+u_{\ell}=r\right\}$$

where $r=r_{0}(k)$.

For any $y\in Y$ the exponents $u_{0},\ldots,u_{\ell}$ are uniquely defined due to multiplicative independence of $x_{0},\ldots,x_{\ell}$. Therefore,

$$\#Y=\binom{r+\ell}{\ell}. \tag{2.2}$$

Next, for any $y\in Y$ we have $|y|\leq k^{r}<p/2$. Thus, different elements of $y\in{\mathbb{Z}}$ are different as elements of ${\mathbb{F}_{p}}$ as well. Finally, $Y\subseteq a^{\ell+1}G$. Hence, $\#Y\leq t$. Comparing this inequality with (2.2) and recalling the definition (1.2) of $s_{0}(k,t)$ we get (2.1).

Take the largest possible $n$ so that $p_{n}\leq k$ and define the matrix

$$A=\left(\alpha_{i,j}\right)_{0\leq i\leq\ell}^{1\leq j\leq n}$$

of exponents in the prime number factoizations

$$|x_{i}|=\prod_{j=1}^{n}p_{j}^{\alpha_{i,j}},\quad 0\leq i\leq\ell.$$

By the choice of $x_{0},\ldots,x_{s}$, the matrix $A$ is of full rank $\ell+1$ and for any element

$$x=\pm\prod_{j=1}^{n}p_{j}^{\alpha_{j}}\in U(k,t,a)$$

the vector $(\alpha_{1},\ldots,\alpha_{n})$ is a linear combination of rows of the matrix $A$ with rational coefficients. We take a non-singular $(\ell+1)\times(\ell+1)$ submatrix $B$ of $A$. Let the columns of $B$ correspond to prime numbers $q_{1}<\ldots<q_{\ell+1}$.

For any $x\in U(k,t,a)$ we define ${\mathbf{b}}(x)=(\beta_{1},\ldots,\beta_{\ell+1})$ by

$$q_{j}^{\beta_{j}}\mid x\qquad\mbox{and}\qquad q_{j}^{\beta_{j}+1}\nmid x,\qquad 1\leq j\leq\ell+1.$$

We denote the rows of $B$ by

$${\mathbf{b}}_{i}=(\beta_{i,1},\ldots,\beta_{i,\ell+1}),\qquad 0\leq i\leq\ell.$$

So,

$$B=(\beta_{i,j})_{0\leq i\leq\ell}^{1\leq j\leq\ell+1}.$$

We see that ${\mathbf{b}}_{i}={\mathbf{b}}(x_{i})$.

We claim that different elements $|x|$ with $x\in U(k,t,a)$ define different vectors ${\mathbf{b}}(x)$. Indeed, the vector ${\mathbf{b}}(x)$ determines rational numbers $u_{0},\ldots,u_{\ell}$ so that

$${\mathbf{b}}(x)=\sum_{i=0}^{\ell}u_{i}{\mathbf{b}}_{i}.$$

Then

$$|x|=\prod_{i=0}^{\ell}|x_{i}|^{u_{i}}$$

is also uniquely determined by ${\mathbf{b}}(x)$.

It suffices to estimate the number of possible vectors ${\mathbf{b}}(x)$ with $x\in U(k,t,a)$. We note that

$$\prod_{j=1}^{s+1}p_{j}^{\beta_{j}(x)}\leq\prod_{j=1}^{s+1}q_{j}^{\beta_{j}(x)}\leq|x|\leq k$$

We now see that different elements $|x|$ with $x\in U(k,t,a)$ define different $p_{\ell+1}$-smooth numbers, thus

$$\#U(k,t,a)\leq\Psi(k,p_{\ell+1}).$$

Using (2.1) completes the proof.

### 2.2. Proof of Theorem 2

Now we take a maximal possible set

$$\{x_{1},\ldots,x_{\ell}\}\subseteq{\mathbb{Z}}$$

of multiplicatively independent elements of $U(k,t,a)$ with $(x_{0},x_{j})=1$ for $j=1,\ldots,\ell$. The inequality (2.1) can be proved in a similar way. If $y=x_{0}^{u_{0}}x_{1}^{u_{1}}\ldots x_{s}^{u_{s}}$ then the number $|x_{0}|^{u_{0}}$ is determined as the largest power of $|x_{0}|$ dividing $y$. The exponents $u_{1},\ldots,u_{\ell}$ are uniquely defined due to multiplicative independence of $x_{1},\ldots,x_{\ell}$ and the equality

$$x_{1}^{u_{1}}\ldots x_{\ell}^{u_{\ell}}=\pm yx_{0}^{-u_{0}}.$$

The matrix

$$A=(\alpha_{i,j})_{1\leq i\leq\ell}^{1\leq j\leq n}$$

is defined by the equalities

$$|x_{i}|=\prod_{j}p_{j}^{\alpha_{i,j}},\quad 1\leq i\leq\ell.$$

The rest of the proof is the same as in Theorem 1.

### 2.3. Proof of Theorem 4

Similarly to the proof of Theorem 1 we take a maximal possible set

$$\{x_{0},x_{1},\ldots,x_{\ell}\}\in{\mathbb{Q}}$$

of multiplicatively independent elements of $V(k,t,a)$. Now we have to verify that

$$\ell\leq s=s_{1}(k,t). \tag{2.3}$$

To do so, we define

$$Y=\left\{x_{0}^{u_{0}}x_{1}^{u_{1}}\ldots x_{\ell}^{u_{\ell}}\in{\mathbb{Q}}~:~u_{0},\ldots,u_{\ell}\geq 0,\ u_{0}+\ldots+u_{s}=r\right\}$$

where $r=r_{1}(k)$. The proof of (2.3) follows the proof of (2.1). The distinction is that now for any $y\in Y$ we have $\|y\|\leq k^{r}<\sqrt{p/2}$, and thus different rational values of $y$ with this condition get reduced to different elements of ${\mathbb{F}_{p}}$.

We also choose prime numbers $q_{1}<\ldots<q_{\ell+1}$ as in the proof of Theorem 1. Now we have to estimate the number of rational numbers of the form

$$m=\prod_{j=1}^{s+1}q_{j}^{\beta_{j}}\in{\mathbb{Q}}~:~\|m\|\leq k.$$

Denote

$$J_{+}=\{j~:~\beta_{j}\geq 0\},\quad m_{+}=\prod_{j\in J_{+}}q_{j}^{\beta_{j}}\in{\mathbb{N}},$$

$$J_{-}=\{j~:~\beta_{j}<0\},\quad m_{-}=\prod_{j\in J_{+}}q_{j}^{-\beta_{j}}\in{\mathbb{N}}.$$

So, $m=m_{+}/m_{-}$, $m_{+}\leq k$, $m_{-}\leq k$. For a fixed $i=\#J_{+}$ there are $\binom{\ell+1}{i}$ ways to select $J_{+}\subseteq{1,\ldots,\ell+1}$. As $J_{+}$ and $J_{-}$ have been chosen, there are at most $\Psi(k,p_{i})$ possible values for $m_{+}$ and at most $\Psi(k,p_{\ell-i+1})$ possible values for $m_{-}$. Combining these estimates we complete the proof.

### 2.4. Proof of Theorem 5

We follow the proof of Theorem 4. Now we take a maximal possible set $\{x_{1},\ldots,x_{s}\}$ of multiplicatively independent elements of $V(k,t,1)$ and define

$$Y=\left\{x_{1}^{u_{1}}\ldots x_{\ell}^{u_{\ell}}\in{\mathbb{Q}}~:~u_{1},\ldots,u_{\ell}\geq 0,\ u_{1}+\ldots+u_{\ell}\leq r\right\}.$$

### 2.5. Proof of Theorems 6 and 7

We prove Theorems 6 and 7 simultaneously.

We take a maximal possible set $\{x_{1},\ldots,x_{\ell}\}$ of multiplicatively independent elements of $V(k,t,1)$. We consider separately two cases.

#### Case of $\ell<s$.

Assume that $V(k,t,a)\neq\emptyset$ and fix $y_{0}\in V(k,t,a)$. Then for any $y\in V(k,t,a)$ we have $y=xy_{0}$ for some $x\in V(k^{2},t,1)$. By the arguments from the proof of Theorem 6 the number of elements $x$ satisfying these conditions is at most $2{\tilde{\Phi}}(k^{2},\ell)\leq 2{\tilde{\Phi}}(k^{2},s-1)$ as desired for Theorem 6. If $a=1$ we take $y_{0}=1$ and we have $x=y\in V(k,t,1)$. This gives the bound $\#V(k,t,1)\leq 2{\tilde{\Phi}}(k,s-1)$ as desired for Theorem 7.

#### Case of $\ell\geq s$.

Take the largest possible $n$ so that $p_{n}\leq k$. Define the matrix

$$A=(\alpha_{i,j})_{1\leq i\leq\ell}^{1\leq j\leq n}$$

by equalities

$$|x_{i}|=\prod_{j=1}^{n}p_{j}^{\alpha_{i,j}},\quad 1\leq i\leq\ell.$$

By the choice of $x_{1},\ldots,x_{s}$, the matrix $A$ has rank $\ell$ and for any element

$$x=\pm\prod_{j=1}^{n}p_{j}^{\alpha_{j}}\in V(k,t,1)$$

the vector ${\mathbf{a}}(x)=(\alpha_{1},\ldots,\alpha_{n})$ is a rational linear combination of rows of the matrix $A$. Equivalently, the vector $(\alpha_{1},\ldots,\alpha_{n})$ belongs to the linear subspace $Y$ over ${\mathbb{Q}}$ generated by ${\mathbf{a}}(x_{j})$, $j=1,\ldots,\ell$. We now assume that the elements $x_{1},\ldots,x_{n}$ are chosen so that the parallelepiped $\curly{P}(x_{1},\ldots,x_{\ell})$ with edges ${\mathbf{a}}(x_{j})$, $j=1,\ldots,\ell$ has a maximal volume.

We claim that for any integer vector $(u_{1},\ldots,u_{\ell})\neq 0$ we have

$$\|x\|>k^{1/2},\quad x=\prod_{j=1}^{\ell}x_{j}^{u_{j}}\in{\mathbb{Q}}. \tag{2.4}$$

Indeed, assume that (2.4) does not hold. Without loss of generality, we can assume that $|u_{1}|\neq 0$. We consider a new system of multiplicatively independent elements of $V(k,t,1)$ obtained by replacing a number $x_{1}$ in the system $(x_{1},\ldots,x_{\ell})$ by $x^{2}$. Then the volume of $\curly{P}(x^{2},x_{2},\ldots,x_{\ell})$ is the volume of $\curly P(x_{1},\ldots,x_{\ell})$ multiplied by $2|u_{1}|>1$. This does not agree with the choice of $(x_{1},\ldots,x_{\ell})$. So, (2.4) holds.

Now we consider the set

$$\begin{split}Y=\Biggl\{\prod_{j=1}^{\ell}x_{j}^{4u_{j}}y~:~u_{0},&\ldots,u_{\ell}\geq 0,\\
&u_{0}+\ldots+u_{\ell}\leq r,\ y\in V(k,t,1)\Biggr\}\subseteq{\mathbb{Q}},\end{split}$$

where $r=r_{2}(k)$. Using (2.4) and the inequality $\|y_{1}/y_{2}\|\leq k^{2}$ for $y_{1},y_{2}\in V(k,t,1)$, we deduce that different vectors $(u_{1},\ldots,u_{\ell},y)$ define different elements of $y$. Therefore,

$$\#Y=\binom{r_{2}+\ell}{\ell}\#V(k,t,1). \tag{2.5}$$

Next, for any $y\in Y$ we have $\|y\|\leq k^{4r_{0}+1}<\sqrt{p/2}$. Thus, different rational values of $y$ with this condition get reduced to different elements of ${\mathbb{F}_{p}}$. Finally, $Y\subseteq aG$. Hence, $\#Y\leq t$. Comparing this inequality with (2.5) we get

$$t\geq\binom{r_{2}+\ell}{\ell}\#V(k,t,1)\geq\binom{r_{2}+s}{s}\#V(k,t,1).$$

This completes the proof.

## 3. Estimates for sets of smooth numbers

We need several estimates for $\Psi(x,y)$.

If $y$ is small, we use the following result, see [13, Theorem 1.4]:

**Lemma 12.** Uniformly for $x\geq y\geq 2$, we have

$$\log\Psi(x,y)=Z\left(1+O\left(\frac{1}{\log y}+\frac{1}{\log\log x}\right)\right),$$

where

$$Z=\frac{\log x}{\log y}\log\left(1+\frac{y}{\log x}\right)+\frac{y}{\log y}\log\left(1+\frac{\log x}{y}\right).$$

In particular, we have, see [13, Equation (1.14)]:

**Corollary 13.** For any $\alpha>1$ we have

$$\Psi(x,(\log x)^{\alpha})=x^{1-1/\alpha+o(1)}\quad(x\to\infty).$$

Moreover, for very small $y$ the asymptotic formula for $\Psi(x,y)$ is known, see [13, Theorem 1.5]:

**Lemma 14.** Uniformly for $2\leq y\leq(\log x)^{1/2}$, we have

$$\Psi(x,y)=\frac{1}{\pi(y)!}\prod_{p_{j}\leq y}\frac{\log x}{\log p_{j}}\left(1+O\left(\frac{y^{2}}{(\log x)\log y}\right)\right).$$

Therefore:

**Corollary 15.** For any $s\in{\mathbb{N}}$ and $x\geq\exp(p_{s}^{2})$ we have

$$\Psi(x,p_{s})\ll(\log x)^{s}.$$

For large $y$ we know the following estimate for $\Psi(x,y)$, see [13, Corollary 1.3]:

**Lemma 16.** Let $x\geq y\geq 2$ and $u=(\log x)/\log y$. For any fixed $\varepsilon>0$ we have

$$\Psi(x,y)=xu^{-(1+o(1))u},$$

as $y$ and $u$ tend to infinity, uniformly in the range $y\geq(\log x)^{1+\varepsilon}$.

Moreover, in a smaller range an asymptotic formula for $\Psi(x,y)$ is known, see [13, Theorem 1.1 and Corollary 2.3].

**Lemma 17.** Let $x\geq y\geq 2$ and $u=(\log x)/\log y$. For any fixed $\varepsilon>0$ we have

$$\Psi(x,y)=x\rho(u)\left(1+O\left(\frac{\log(1+u)}{\log y}\right)\right),$$

uniformly in the range

$$y\geq\exp\left((\log\log x)^{(5/3)+\varepsilon}\right),$$

where

$$\rho(u)=\exp(-u(\log u+\log\log(u+2))+O(1)).$$

is the Dickman function.

## 4. On solutions of systems of congruences

### 4.1. Discrepancy and exponential sums

We recall the notion of discrepancy which for a sequence of $H$ points

$$\Gamma=\left(\gamma_{1,x},\ldots\,,\gamma_{m,x}\right)_{x=1}^{H} \tag{4.1}$$

in the $m$-dimensional unit cube, is defined as

$$\Delta_{\Gamma}=\sup_{B\subseteq[0,1)^{m}}\left|\frac{T_{\Gamma}(B)}{H}-|B|\right|,$$

where $T_{\Gamma}(B)$ is the number of points of the sequence $\Gamma$ in the box

$$B=[\alpha_{1},\beta_{1})\times\ldots\times[\alpha_{m},\beta_{m})\subseteq[0,1)^{m}$$

of volume $|B|$ and the supremum is taken over all such boxes.

A link between the discrepancy and exponential sums has been established independently by Koksma [18] and Szüsz [20], see also [11, Theorem 1.21].

**Lemma 18.** For any integer $L>1$ and sequence $\Gamma$ of $H$ points (4.1) the following bound holds

$$\Delta_{\Gamma}\ll_{m}\frac{1}{L}+\frac{1}{H}\sum_{\begin{subarray}{c}\lambda_{1},\ldots\lambda_{m}\in{\mathbb{Z}}\\
0<|\lambda_{1}|+\ldots+|\lambda_{m}|\leq L\end{subarray}}\prod_{j=1}^{m}\frac{1}{|\lambda_{j}|+1}\left|\sum_{x=1}^{H}\exp\left(2\pi i\sum_{j=1}^{m}\lambda_{j}\gamma_{j,x}\right)\right|.$$

### 4.2. The proof of Theorem 10

Let

$$d=(k_{1}-k_{2},p-1)\qquad\mbox{and}\qquad t=(p-1)/d.$$

If $(k_{1}-k_{2},p-1)<p^{1-\varepsilon/2}$ then the result follows from Corollary 9. So we assume that

$$d\geq p^{1-\varepsilon/2}.$$

Write $x=y^{t}z$. For any $z\in\mathbb{F}_{p}^{*}$ we denote

$$I_{z}=\{y\in\mathbb{F}_{p}^{*}:y^{t}z\in I\}.$$

Then

$$\#I=\frac{1}{p-1}\sum_{z\in\mathbb{F}_{p}^{*}}\#I_{z}. \tag{4.2}$$

Fix $z$. Since $y^{k_{1}t}\equiv y^{k_{2}t}\pmod{p}$, the condition $x\in I$ can be written as

$$a_{j}y^{k_{1}t}z^{k_{j}}\equiv l_{j}+n_{j}\pmod{p},\,n_{j}\in[1,N_{j}],\,j=1,2. \tag{4.3}$$

Now we denote

$${\mathcal{Z}}=\{z\in{\mathbb{F}_{p}}^{*}~:~\|a_{2}z^{k_{2}-k_{1}}/a_{1}\|>\Delta\}.$$

To get a lower estimate for $\#I$ we take a sum over only $z\in Z$.

First we estimate $\#{\mathcal{Z}}$. The multiset $\{z^{k_{1}-k_{2}}\}$ is the subgroup $G$ of ${\mathbb{F}_{p}}^{*}$ of order $t$, and each element of $G$ has multiplicity $d$. Therefore,

$$\#{\mathcal{Z}}=\left(1-t^{-1}|V(\Delta,t,a_{2}/a_{1})|\right)(p-1). \tag{4.4}$$

Next, we estimate $\#I_{z}$ for $z\in{\mathcal{Z}}$. We note that the condition $z\in Z$ implies that

$$\lambda_{1}a_{1}+\lambda_{2}a_{2}z^{k_{2}-k_{1}}\not\equiv 0\pmod{p}$$

for $0<\max(|\lambda_{1}|,|\lambda_{2}|)\leq\Delta$. By Lemma 8 we have

$$\left|\sum_{y\in{\mathbb{F}_{p}}^{*}}\exp\left(\frac{2\pi i}{p}(y^{k_{1}t}z^{k_{1}}(\lambda_{1}a_{1}+\lambda_{2}a_{2}z^{k_{2}-k_{1}})\right)\right|\leq p^{1-\delta}$$

for some $\delta>0$ that depends only on $\varepsilon$. Thus by Lemma 18, applied with $m=2$ and $L=\Delta$, we obtain

$$\#I_{z}=\frac{N_{1}N_{2}}{p}+O\left(p/\Delta+p^{1-\delta}\left(\log\Delta\right)^{2}\right).$$

We observe that for $\eta\leq\delta/2$ and $\Delta\leq p^{\eta}$ we have

$$p^{1-\delta}\left(\log\Delta\right)^{2}\ll p/\Delta.$$

Recalling (4.2) and the bound (4.4) we complete the proof.

### 4.3. Applications of Theorem 10: some examples

We consider the cases when $N_{1}$, $N_{2}$ are comparable to $p$. In our examples we use notation from the statement of Theorem 10 .

**Corollary 19.** For any $A_{1}>0$, $A_{2}>0$ there exists some $B$ such that if

$$N_{1}\geq A_{1}p,\qquad N_{2}\geq A_{1}p,\qquad t\leq\frac{A_{2}\log p}{\log\log p}$$

then

$$\#I\geq\frac{N_{1}N_{2}}{p}\left(1-\frac{B}{t}\right).$$

Indeed, we assume that $p$ is large enough. We take $\Delta=[(\log p)^{2}]$. To estimate $\#V(\Delta,t,a)$ we apply Theorem 6 with $s=1$.

**Corollary 20.** For any $l\in{\mathbb{N}}$, $A_{1}>0$, $A_{2}>0$ there exists some $B$ such that if

$$N_{1}\geq A_{1}p,\qquad N_{2}\geq A_{1}p,\qquad t\geq\frac{A_{2}(\log p)^{l}}{\log\log p}$$

then

$$\#I\geq\frac{N_{1}N_{2}}{p}\left(1-\frac{B(\log\log p)^{l}}{(\log p)^{l}}\right).$$

Indeed, we assume that $p$ is large enough. We take $\Delta=[(\log p)^{l+1}]$. To estimate $\#V(\Delta,t,a)$ we apply Theorem 6 with $s=l$ observing that, due to Corollary 15, we have ${\tilde{\Phi}}(x,s-1)\ll_{s}(\log x)^{s-1}$ for $x\geq 2$.

If $t$ is large one can use the following estimate.

**Corollary 21.** For any $\eta\in(0,1/2]$, $\varepsilon>0$, $A_{1}>0$, $A_{2}>0$ there exists some $B$ such that if $t\leq p^{\eta}$ and

$$N_{1}\geq A_{1}p,\quad N_{2}\geq A_{1}p$$

then

$$\#I\geq\frac{N_{1}N_{2}}{p}\left(1-B\frac{\log p+t^{(1+\varepsilon)/l}}{t}\right)$$

where $l=\left\lfloor 1/(2\eta)\right\rfloor$.

*Proof.* Again, we assume that $p$ is large enough. We take $\Delta=[t/2]$ and denote

$$\begin{split}\curly A=\{(u/v)~:~u\in{\mathbb{Z}},\ v\in{\mathbb{N}},\ &|u|\leq\Delta,\,v\leq\Delta,\\
&\exists x\in aG\ vx\equiv u\pmod{p}\}.\end{split}$$

By the definition of $V(\Delta,t,a)$, we can associate with any element $x\in V(\Delta,t,a)$ a rational number $u/v\in\curly A$ such that $vx\equiv u\pmod{p}$. Thus,

$$\#\curly A\leq\#V(\Delta,t,a). \tag{4.5}$$

Actually, the equality in (4.5) holds since $\Delta\leq\sqrt{p/2}$.

Now consider the set

$$\curly A^{(l)}=\{a_{1}\ldots a_{l}~:~a_{1}\ldots,a_{l}\in\curly A\}.$$

By [5, Corollary 3] we have

$$\#\curly A^{(l)}\gg\#\curly A^{l-\varepsilon} \tag{4.6}$$

where the implied constant in $\gg$ depends on $l$ and $\varepsilon$. On the other hand, any element of $\curly A^{(l)}$ has the form $u/v$, $u\in{\mathbb{Z}}$, $v\in{\mathbb{N}}$, $|u|\leq\Delta^{l}$, $v\leq\Delta^{l}$. Since $\Delta^{l}\leq\sqrt{p/2}$, distinct element of $\curly A^{(l)}$ are distinct as elements of ${\mathbb{F}_{p}}$ as well. Considering $\curly A^{(l)}$ as a subset of ${\mathbb{F}_{p}}$ we see that $\curly A^{(l)}\subseteq a^{l}G$. Therefore,

$$\#\curly A^{(l)}\leq t. \tag{4.7}$$

Inequalities (4.5), (4.6) and (4.7) imply

$$\#V(\Delta,t,a)\ll t^{(1+\varepsilon)/l}.$$

The corollary follows from this estimate and Theorem 10. ∎

## 5. Fixed points of the discrete logarithms

### 5.1. Preparations

For any divisor $d$ of $p-1$ and $k=(p-1)/d$ we define the sets

$$X^{*}(k,p)=\left\{x~:~1\leq x\leq k,\ (x,k)=1,\,x^{k}\equiv(-k)^{k}\pmod{p}\right\},$$

$$X(k,p)=\left\{x~:~1\leq x\leq k,\ x^{k}\equiv(-k)^{k}\pmod{p}\right\},$$

Let

$$T(d,p)=\#X^{*}(k,p).$$

It is known that

$$F(p)=\sum_{d\mid p-1}dT(d,p), \tag{5.1}$$

see [16, Equation (5)].

**Lemma 22.** We have

$$\sum_{h\mid k}T((p-1)/h,p)\leq\#X(k,p).$$

*Proof.* For $h\mid k$ we define the set

$$X(k,h,p)=\frac{k}{h}X^{*}(h,p).$$

Clearly,

$$\#X(k,h,p)=\#X^{*}(h,p)=T((p-1)/h,p). \tag{5.2}$$

For $x\in X^{*}(h,p)$ we have

$$\left(\frac{kx}{h}\right)^{k}=\left(\frac{k}{h}\right)^{k}\left(x^{h}\right)^{k/h}\equiv\left(\frac{k}{h}\right)^{k}\left((-h)^{h}\right)^{k/h}=(-k)^{k}\pmod{p}.$$

Therefore, the sets $X(k,h,p)$ are subsets of $X(k,p)$. Moreover, these sets are disjoint since for $x\in X(k,h,p)$ we have $(x,k)=h/k$. Applying (5.2) we complete the proof. ∎

We use the following estimate for $T(d,p)$, see [5, Bound (39)] with $\nu=3$.

**Lemma 23.** We have

$$T(d,p)\leq\left(d^{-4/3}p+(p/d)^{1/3}\right)(p/d)^{o(1)}.$$

Following [5] we denote

$$D=p\exp\left(-4\frac{\log p}{\log\log p}\right)$$

(we always assume that $p$ is large enough). Then we have

$$\sum_{\begin{subarray}{c}d\mid p-1,\\
d\leq D\end{subarray}}dT(d,p)=p+o(p), \tag{5.3}$$

as $p\to\infty$, see [5, Section 5]. It is convenient for us to take a sum over $k$. The identity (5.1) can be rewritten as

$$F(p)=(p-1)\sum_{k\mid p-1}\frac{T((p-1)/k,p)}{k}. \tag{5.4}$$

We now define the sums

$$S_{p}(K,L)=\sum_{\begin{subarray}{c}k\mid p-1,\\
K\geq k>L\end{subarray}}\frac{T((p-1)/k,p)}{k}.$$

and denote

$$\begin{aligned}K_{1}&=\exp\left(4\frac{\log p}{\log\log p}\right),\\ K_{2}&=\exp\left(\log p)^{0.4}\right),\\ K_{3}&=\exp\left((\log\log p)^{7}\right)\end{aligned}$$

So we see from (5.4) that

$$\begin{split}F(p)=(p-1)(S_{p}(p-1,K_{1})+&S_{p}(K_{1},K_{2})\\
&+S_{p}(K_{2},K_{3})+S_{p}(K_{3},0)).\end{split} \tag{5.5}$$

Inequality (5.3) immediately implies

$$S_{p}(p-1,K_{1})=1+o(1), \tag{5.6}$$

as $p\to\infty$. So, to prove Theorem 11 we have to estimate the sums $S_{p}(K_{1},K_{2})$, $S_{p}(K_{2},K_{3})$ and $S_{p}(K_{3},0)$.

Our main tools are Theorem 2 and estimates for sets of smooth numbers. Besides, for the sum $S_{p}(K_{3},0)$ we use some arguments which stem from functional analysis.

### 5.2. Preliminary estimates

We recall the definitions (1.1) and (1.2) of the functions $r_{0}(k)$ and $s_{0}(k,t)$. By Lemma 22, Theorem 2 in this case can be rewritten as follows:

**Corollary 24.** We have

$$\sum_{h\mid k}T((p-1)/h,p)\leq\#X(k,p)\leq\Psi(k,p_{s})$$

where $s=s_{0}(k,k)$.

By the prime number theorem we have

$$\frac{p_{j}}{\log p_{j}}=j+O\left(\frac{j}{\log j}\right). \tag{5.7}$$

It is easy to estimate the number of small divisors of a positive integer in terms of the $\Psi(x,y)$ function. Moreover, we need to estimate the number of products of a small divisor of a fixed number by a small smooth number. For $m\in{\mathbb{N}}$, $m\geq 2$, $y>0$, and $z>0$ by $\tau(m,y,z)$ we denote the number of numbers $dl\leq z$ where $d$ is a divisor of $m$ and $l$ is an $y$-smooth number. Several estimates on $\tau(m,1,z)$ have recently been given in [12]. In particular our next estimate for $y=1$ is essentially [12, Bound (7)].

**Lemma 25.** We have $\tau(m,y,z)\leq\Psi(z,q)$ where $q$ is the largest prime number with

$$\prod_{\begin{subarray}{c}y<\ell\leq q\\
\ell~\mathrm{prime}\end{subarray}}\ell\leq m.$$

*Proof.* Let $D$ be the set of divisors $d$ of $m$ such that all prime divisors of $d$ are greater than $y$. Thus, we have to estimate the number of numbers $dl\leq z$ where $d\in D$ and $l$ is an $y$-smooth number. Let $q_{1}<q_{2}<\dots<q_{J}$ be the prime divisors of $m$ that are greater than $y$, and let $\tilde{p}_{1}<\tilde{p}_{2}<\dots$ be the primes greater than $y$. We associate with any number $dl$ where $l$ is $y$-smooth, $d\in D$ and

$$d=\prod_{j=1}^{J}q_{j}^{\alpha_{j}}$$

the number

$$l\prod_{j=1}^{J}\tilde{p}_{j}^{\alpha_{j}}\leq dl,$$

which is clearly $q$-smooth. Since this map is injection, the result now follows. ∎

**Corollary 26.** We have $\tau(m,1,z)\leq\Psi(z,q)$ where $q$ is the largest prime number with

$$\prod_{\begin{subarray}{c}\ell\leq q\\
\ell~\mathrm{prime}\end{subarray}}\ell\leq m.$$

### 5.3. Some tools from functional analysis

Finally, we also need the following statement which is essentially based on linear algebra. Let ${\mathcal{X}}$ be a linear space of real sequences $\mathbf{x}=(x_{q})_{q\in{\mathcal{P}}}$, finitely supported on the set of primes ${\mathcal{P}}$.

Define

$${\mathcal{H}}(\mathbf{x})=\sum_{q\in{\mathcal{P}}}|x_{q}|\log q.$$

Also for a set ${\mathcal{Q}}\subseteq{\mathcal{P}}$ we use $\pi_{\mathcal{Q}}$ to denote the coordinate restriction on the sequences of ${\mathcal{X}}$, that is for $\mathbf{x}=(x_{q})_{q\in{\mathcal{P}}}\in{\mathcal{X}}$ we have

$$\pi_{\mathcal{Q}}(\mathbf{x})=(x_{q})_{q\in{\mathcal{Q}}}.$$

We have the following:

**Lemma 27.** Let ${\mathcal{F}}\subseteq{\mathcal{X}}$ be a finite whose elements have integer coordinates. Let a positive integers $s$, $L$, $M$ be such that $L\geq M$;

1.  all elements of ${\mathcal{F}}$ generate a linear subspace $\langle{\mathcal{F}}\rangle$ of ${\mathcal{X}}$ of dimension $\dim\langle{\mathcal{F}}\rangle\leq s$;

2.  ${\mathcal{H}}(\mathbf{x})<L$ for $\mathbf{x}\in{\mathcal{F}}$;

3.  for any subset ${\mathcal{Q}}\subseteq{\mathcal{P}}$ with

    $$\sum_{q\in{\mathcal{Q}}}\log q<M \tag{5.8}$$

    the sequences $\pi_{{\mathcal{P}}\setminus{\mathcal{Q}}}$ is one-to-one on ${\mathcal{F}}$.

Then

$$\#{\mathcal{F}}<(cL/M)^{s}$$

for some absolute constant $c$.

*Proof.* We take a sufficiently large prime $q_{0}$ and let ${\mathcal{X}}_{0}$ be (a finitely dimensional) space of all real sequences $\mathbf{x}=(x_{q})_{q\in{\mathcal{P}}_{0}}$ where ${\mathcal{P}}_{0}=\{q\in{\mathcal{P}},q\leq q_{0}\}$. We require that $q_{0}$ is so large that all elements of ${\mathcal{F}}$ are supported on ${\mathcal{P}}_{0}$. Thus, we can consider ${\mathcal{F}}$ as a subset of ${\mathcal{X}}_{0}$. Reduction the lemma to a finite dimensional subspace is caused by the using of the Hahn-Banach separation theorem which has a simpler form in the finite dimensional case.

Denote

$${\mathfrak{B}}=\{{\mathcal{B}}\subseteq{\mathcal{P}}_{0}~:~\#{\mathcal{B}}\leq s,\ \pi_{{\mathcal{B}}}\ \text{is one-to-one on}\ {\mathcal{F}}\}$$

We see from the condition (i) that ${\mathfrak{B}}\neq\emptyset$. Moreover if ${\mathcal{Q}}\subseteq{\mathcal{P}}$ satisfies (5.8) then there exists ${\mathcal{B}}\in{\mathfrak{B}}$ with ${\mathcal{B}}\cap{\mathcal{Q}}=\emptyset$. Indeed, by (iii), $\pi_{{\mathcal{P}}\setminus{\mathcal{Q}}}$ is one-to-one map from ${\mathcal{F}}$ to ${\mathcal{G}}=\pi_{{\mathcal{P}}\setminus{\mathcal{Q}}}({\mathcal{F}})$. Since by (i) the linear subspace $\langle{\mathcal{G}}\rangle=\pi_{{\mathcal{P}}\setminus{\mathcal{Q}}}(\langle{\mathcal{F}}\rangle)$ of ${\mathcal{X}}_{0}$ is of dimension at most $s$, there is ${\mathcal{B}}\subseteq{\mathcal{P}}\setminus{\mathcal{Q}}$ with $\#{\mathcal{B}}\leq s$ and such that $\pi_{\mathcal{B}}$ is one-to-one on $\langle{\mathcal{G}}\rangle$. Hence $\pi_{\mathcal{B}}$ is one-to-one on ${\mathcal{G}}$ and ${\mathcal{F}}$.

Let $\text{conv}\,{\mathfrak{B}}$ be the convex hull in ${\mathcal{X}}_{0}$ of characteristic functions of all possible sets treated as elements of ${\mathcal{B}}\in{\mathfrak{B}}$.

We claim that there exists an element $\beta=(\beta_{q})_{q\in{\mathcal{P}}}\in\text{conv}\,{\mathfrak{B}}$ such that

$$0\leq\beta_{q}<2\frac{s}{M}\log q,\quad q\in{\mathcal{P}}. \tag{5.9}$$

Indeed, assume that it is false. Define another convex subset of ${\mathcal{X}}_{0}$:

$${\mathcal{A}}=\{(x_{q})_{q\in{\mathcal{P}},q\leq q_{0}}~:~x_{q}<2\frac{s}{M}\log q\}.$$

By our assumption, the convex sets ${\mathcal{A}}$ and $\text{conv}\,{\mathfrak{B}}$ are disjoint; also, ${\mathcal{A}}$ is an open set. Therefore, we can apply the Hahn-Banach separation theorem, see [19], and conclude the existence of a nonzero sequence $(\mu_{q})_{q\in{\mathcal{P}}}$ such that

$$S=\sup_{(x_{q})\in{\mathcal{A}}}\sum_{q\in{\mathcal{P}}}\mu_{q}x_{q}$$

satisfies

$$\sup_{(x_{q})\in{\mathcal{A}}}\sum_{q\in{\mathcal{P}}}\mu_{q}x_{q}\leq\inf_{(x_{q})\in\text{conv}\,{\mathfrak{B}}}\sum_{q\in{\mathcal{P}}}\mu_{q}x_{q}.$$

and in particular is finite. Furthermore, since $S$ is finite we also see that $\mu_{q}\geq 0$ for all $q$. Hence

$$S=2\frac{s}{M}\sum_{q\in{\mathcal{P}}}\mu_{q}\log q>0.$$

Now we define a nonnegative sequence

$$\left(\lambda_{q}\right)=\left(\mu_{q}/S\right)_{q\in{\mathcal{P}}}.$$

Then we have

$$\sum_{q\in{\mathcal{P}}}\lambda_{q}\log q\leq\frac{M}{2s} \tag{5.10}$$

and

$$\min_{{\mathcal{B}}\in{\mathfrak{B}}}\sum_{q\in{\mathcal{B}}}\lambda_{q}\geq 1. \tag{5.11}$$

We now take

$${\mathcal{Q}}=\left\{q\in{\mathcal{P}}~:~|\lambda_{q}|>\frac{1}{2s}\right\}$$

for which by (5.10) we have (5.8). Thus there exists ${\mathcal{B}}\in{\mathfrak{B}}$ with ${\mathcal{B}}\cap{\mathcal{Q}}=\emptyset$. We have

$$\sum_{q\in{\mathcal{B}}}|\lambda_{q}|\leq\frac{1}{2s}\#{\mathcal{B}}\leq\frac{1}{2}$$

contradicting (5.11). This proves the existence of $\beta=(\beta_{q})_{q\in{\mathcal{P}}}\in\text{conv}\,{\mathfrak{B}}$ satisfying (5.9).

It follows from the condition (ii) and the inequality (5.9) that

$$\sum_{q\in{\mathcal{P}}}|x_{q}|\beta_{q}<2\frac{s}{M}\sum_{q\in{\mathcal{P}}}|x_{q}|\log q\leq 2\frac{sL}{M}.$$

Therefore

$$\sum_{\mathbf{x}\in{\mathcal{F}}}\sum_{q\in{\mathcal{P}}}|x_{q}|\beta_{q}<2\frac{sL}{M}\#{\mathcal{F}}.$$

Since $\beta\in\text{conv}\,{\mathfrak{B}}$, by the convexity there is ${\mathcal{B}}\in{\mathfrak{B}}$ with

$$\sum_{\mathbf{x}\in{\mathcal{F}}}\sum_{q\in{\mathcal{B}}}|x_{q}|<2\frac{sL}{M}\#{\mathcal{F}}.$$

Hence there is a set ${\mathcal{F}}_{0}\subseteq{\mathcal{F}}$ such that

$$\#{\mathcal{F}}_{0}\geq\frac{1}{2}\#{\mathcal{F}} \tag{5.12}$$

and for every $\mathbf{x}\in{\mathcal{F}}_{0}$ we have

$$\sum_{q\in{\mathcal{P}}}|x_{q}|\leq\frac{4SL}{M}. \tag{5.13}$$

Since ${\mathcal{B}}\in{\mathfrak{B}}$, the map $\pi_{\mathcal{B}}$ is one-to-one on ${\mathcal{F}}_{0}$. Moreover, $x_{q}\in{\mathbb{Z}}$ for $\mathbf{x}\in{\mathcal{F}}$. Therefore, from (5.12) and (5.13) we derive

$$\#{\mathcal{F}}\leq 2\#{\mathcal{F}}_{0}=2\pi_{\mathcal{B}}({\mathcal{F}}_{0})<2\binom{\left\lceil 4sL/M\right\rceil+s}{s}$$

and the result follows. ∎

### 5.4. Estimating $S_{p}(K_{1},K_{2})$

**Lemma 28.** We have

$$S_{p}(K_{1},K_{2})=o(1),$$

as $p\to\infty$

*Proof.* By Lemma 23, we have

$$\begin{split}\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}&\frac{T((p-1)/k,p)}{k}\\
&\leq\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}k^{1/3+o(1)}p^{-1/3}+\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}k^{-2/3+o(1)}.\end{split} \tag{5.14}$$

The first sum can be estimated trivially:

$$\begin{split}\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}k^{1/3+o(1)}p^{-1/3}&\leq\sum_{K_{2}<k\leq K_{1}}k^{1/3+o(1)}p^{-1/3}\\
&\leq K_{1}^{(4/3)+o(1)}p^{-1/3}=o(1).\end{split} \tag{5.15}$$

Next,

$$\begin{split}\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}k^{-2/3+o(1)}&\ll\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}k^{-0.65}\\
&=\sum_{K_{2}<k\leq K_{1}}k^{-0.65}(\tau(p-1,k)-\tau(p-1,k-1)).\end{split}$$

By partial summation,

$$\begin{split}\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}&k^{-2/3+o(1)}\\
&\ll\sum_{K_{2}<k\leq K_{1}}k^{-1.65}\tau(p-1,k)+K_{1}^{-0.65}\tau(p-1,K_{1}).\end{split} \tag{5.16}$$

Define $q$ as the largest prime $q$ so that

$$\prod_{\begin{subarray}{c}\ell\leq q\\
\ell~\mathrm{prime}\end{subarray}}\ell\leq p-1. \tag{5.17}$$

By (5.7) we have

$$q=\log p+o(\log p). \tag{5.18}$$

Therefore, $q\leq(\log k)^{2.6}$ for $k>K_{2}$. Using Lemma 26 and Corollary 13 we get

$$\tau(p-1,k)\ll k^{0.62}\quad(k>K_{2}).$$

Plugging in this estimate to (5.16) we conclude that

$$\sum_{\begin{subarray}{c}k\mid p-1,\\
K_{2}<k\leq K_{1}\end{subarray}}k^{-2/3+o(1)}=o(1). \tag{5.19}$$

Now the result follows from (5.14), (5.15) and (5.19). ∎

### 5.5. Estimating $S_{p}(K_{2},K_{3})$

**Lemma 29.** We have

$$S_{p}(K_{2},K_{3})=o(1),$$

as $p\to\infty$

*Proof.* For any integer $K\in(K_{3},K_{2}]$ we estimate

$$S(K)=\sum_{\begin{subarray}{c}k\mid p-1,\\
K/e<k\leq K\end{subarray}}\frac{T((p-1)/k,p)}{k}. \tag{5.20}$$

By Corollaries 24 and 26, we have

$$S(K)\leq 2\Psi(K,p_{s})\Psi(K,q)/K. \tag{5.21}$$

where $r=r_{0}(K)$, $s=s_{0}(K,K)$ and the prime $q$ is defined by (5.17). To estimate $s$ we use a simple inequality

$$\binom{r+s}{s}\geq(r/s)^{s}. \tag{5.22}$$

For $K\leq K_{2}$ we have $r\gg(\log p)^{0.6}$. Take $s_{0}=\left\lfloor(\log p)^{0.4}\right\rfloor$. Then we have, by (5.22),

$$\binom{r+s_{0}}{s_{0}}\geq(\log p)^{{0.2+o(1)}(\log p)^{0.4}}>K.$$

Consequently, $s\leq s_{0}=o(r)$ and

$$\binom{r+s}{s}=(r/s)^{s+o(s)}\quad\text{and}\quad\binom{r+s+1}{s+1}=(r/s)^{s+o(s)} \tag{5.23}$$

Since $r/s_{0}\leq r_{0}/s\leq r$ we have

$$\log(r/s)\asymp\log r\asymp\log((\log p)/\log K),$$

and thus we get the order for $s$

$$s\asymp\frac{\log K}{\log((\log p)/\log K)}$$

Thus, for $K\leq K_{2}$ we have

$$\log(r/s)=\log r-\log s=(1+o(1))\left(\log\log p-2\log\log K\right).$$

Hence, from (5.23) and the inequalities

$$\binom{r+s}{s}\leq K<\binom{r+s+1}{s+1}$$

we obtain an asymptotic formula for $s$:

$$s=\frac{\log K}{\log\log p-2\log\log K}(1+o(1))+O(1)\quad\text{as}\quad K\leq K_{2}. \tag{5.24}$$

(Note the term $O(1)$ is included to have a uniform estimate for $2\leq K\leq K_{2}$, rather than only in the range $K_{3}<K\leq K_{2}$).

Using that $\log(1+\alpha)\leq\alpha$ for any $\alpha>0$, and that $s\to\infty$ for $K\geq K_{3}$, we now conclude from Lemma 12 that

$$\log\Psi(K,p_{s})\leq(1+o(1))\frac{p_{s}}{\log p_{s}}\left(1+\log\left(1+\frac{\log K}{p_{s}}\right)\right).$$

Next, by (5.24),

$$\frac{\log K}{p_{s}}\leq\frac{\log K}{s}\leq(1+o(1))\log\log\log p$$

thus, by the prime number theorem,

$$\frac{p_{s}}{\log p_{s}}=s+o(s).$$

Using (5.24) again, we deduce

$$\begin{split}\log\Psi(K,p_{s})\leq(1+o(1))\frac{\log K}{\log\log p-2\log\log K}\log\log\log p\\
\leq(1+o(1))\frac{5\log K}{\log\log p}\log\log\log p.\end{split} \tag{5.25}$$

Using Lemma 16 and (5.18) we get

$$\log\Psi(K,q)\leq\log K-(1+o(1))\frac{\log K}{\log\log p}\log\frac{\log K}{\log\log p}.$$

Thus, for $K\geq K_{3}$ we have the inequality

$$\log\Psi(K,q)\leq\log K-(1+o(1))\frac{6\log K}{\log\log p}\log\log\log p. \tag{5.26}$$

Combining (5.25) and (5.26) gives

$$\begin{split}\ \log\Psi(K,p_{s})+\log\Psi&(K,q)\leq\log K-(1+o(1))\frac{\log K}{\log\log p}\log\log\log p\\
&\leq\log K-(1+o(1))\frac{\log K_{3}}{\log\log p}\log\log\log p\\
&\leq\log K-(1+o(1))(\log\log p)^{6}\log\log\log p.\end{split}$$

Therefore, by (5.21), $S(K)\ll(\log p)^{-2}$. Observing that the sum $S_{p}(K_{2},K_{3})$ does not exceed the sum of $O(\log p)$ of sums $S_{p}(K)$ with $K_{3}<K\leq K_{2}$, we complete the proof. ∎

### 5.6. Estimating $S_{p}(K_{3},0)$

**Lemma 30.** We have

$$S_{p}(K_{3},0)=O(1).$$

*Proof.* Since $X(k,p)=\emptyset$ for $k^{k}<p/2$ we can always assume that $k$ is large enough.

For $K\leq K_{3}$ we estimate the following sums similar to ones given by (5.20):

$$S(K)=\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\end{subarray}}\frac{T((p-1)/k,p)}{k}, \tag{5.27}$$

where

$$V=(\log p)^{0.01}. \tag{5.28}$$

As before, we put $s=s_{0}(K,K)$.

By (5.24), we have $\log s\leq\log\log K-1$. Also, $\log r\geq\log\log p-\log\log K-2$. Therefore,

$$\begin{split}s&\leq\frac{\log K}{\log\log p-2\log\log K}\\
&\leq{\tilde{u}}\left(1+O\left(\frac{\log\log\log p}{\log\log p}\right)\right)+O(1),\end{split} \tag{5.29}$$

where

$${\tilde{u}}=\frac{\log K}{\log\log p}. \tag{5.30}$$

Identify an integer $x$ given by its prime number factorisation

$$x=\prod_{q\in{\mathcal{P}}}q^{\sigma_{q}}$$

with the sequence $(\sigma_{q})_{q\in{\mathcal{P}}}$. Then the set $X(k,p)$ becomes a subset ${\mathcal{F}}$ of ${\mathcal{X}}$ of Section 5.3. As can be seen from the proof of Theorem 1 (see (2.1)) it satisfies the condition (i) of Lemma 27. Clearly, it also satisfies the condition (ii) of Lemma 27 with $L=\log K$.

We now fix some $M$ with $1<M<\log K$ (to be chosen later). Let ${\mathcal{K}}_{g}$ be the set of “good” $k\leq K$ for which the condition (iii) of Lemma 27 also holds for $X(k,p)$.

Then the bound of Lemma 27 yields that for $k\in{\mathcal{K}}_{g}$ we have

$$\#X(k,p)\leq\left(c\frac{\log K}{M}\right)^{s} \tag{5.31}$$

for some absolute constant $c>0$.

Let ${\mathcal{K}}_{b}$ be the set of the remaining “bad” $k\leq K$ for which the condition (iii) of Lemma 27 fails.

Now we define a list (a multiset) ${\mathcal{L}}$ of integers $m\in(K/V,K]$. For any $k\in(K/V,K]$ and for any $l\leq K/k$ we write $kl$ as many as $T((p-1)/k,p)$ times. Thus, we have

$$\#{\mathcal{L}}=\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\end{subarray}}T((p-1)/k,p)\left\lfloor\frac{K}{k}\right\rfloor.$$

Hence,

$$\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\end{subarray}}\frac{T((p-1)/k,p)}{k}\leq 2K^{-1}\#{\mathcal{L}}. \tag{5.32}$$

For any $m\leq K$ the number of occurrences of $m$ in ${\mathcal{L}}$ is, by Lemma 22,

$$\sum_{\begin{subarray}{c}k\mid(p-1,m),\\
K/V<k\leq K\end{subarray}}T((p-1)/k,p)\leq\#X\left((p-1,m),p\right).$$

We say that $m$ is “good” if $(p-1,m)$ is “good”, and $m$ is “bad” if $(p-1,m)$ is “bad”. We split ${\mathcal{L}}$ into the sublists ${\mathcal{L}}_{g}$ and ${\mathcal{L}}_{b}$ formed by “good” and “bad” elements, respectively.

We have

$$\#{\mathcal{L}}_{b}=\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K,\\
k\in{\mathcal{K}}_{b}\end{subarray}}\#X(k,p)\left\lfloor\frac{K}{k}\right\rfloor.$$

Therefore,

$$\#{\mathcal{L}}_{b}\leq K\Sigma_{b}(K), \tag{5.33}$$

where

$$\Sigma_{b}(K)=\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\\
k\in{\mathcal{K}}_{b}\end{subarray}}\frac{\#X(k,p)}{k}.$$

We now estimate $\Sigma_{b}(K)$.

We assume that $k\in{\mathcal{K}}_{b}$. Then for some set ${\mathcal{Q}}\subseteq{\mathcal{P}}$ satisfying (5.8) and distinct integers $x_{1},x_{2}\in X(k,p)$ for the rational number $\gamma=x_{1}/x_{2}$ we have

$$\gamma=\prod_{q\in{\mathcal{Q}}}q^{\sigma_{q}},\qquad\sigma_{q}\in{\mathbb{Z}}. \tag{5.34}$$

Since $x_{1},x_{2}\in[1,k]\subseteq[1,K]$, we have

$$\sum_{q\in{\mathcal{Q}}}|\sigma_{q}|\log q\leq 2\log K. \tag{5.35}$$

Fix an arbitrary set ${\mathcal{Q}}$ satisfying (5.8) and estimate the number $N$ of rational numbers $\gamma$ satisfying (5.34) and (5.35).

For some real parameter $\tau>0$ we partition ${\mathcal{Q}}$ as ${\mathcal{Q}}={\mathcal{Q}}_{1}\cup{\mathcal{Q}}_{2}$ where ${\mathcal{Q}}_{1}={\mathcal{Q}}\cap[1,e^{\tau}]$. A crude estimate gives the bound

$$N\leq N_{1}N_{2}$$

where

$$\begin{aligned}N_{1}&=&\#\left\{(\sigma_{q})_{q\in{\mathcal{Q}}_{1}}\ :\ \sum_{q\in{\mathcal{Q}}_{1}}|\sigma_{q}|\leq 2\log K\right\};\\ N_{2}&=&\#\left\{(\sigma_{q})_{q\in{\mathcal{Q}}_{2}}\ :\ \sum_{q\in{\mathcal{Q}}_{2}}|\sigma_{q}|\leq\frac{2\log K}{\tau}\right\}.\end{aligned}$$

Since, trivially, $\#{\mathcal{Q}}_{1}\leq e^{\tau}$ and by (5.8) we also have $\#{\mathcal{Q}}_{2}<M/\tau$, we derive

$$N\leq(4\log K+1)^{e^{\tau}}\left(4\frac{\log K}{\tau}+1\right)^{M/\tau}.$$

Taking $\tau=0.6\log M$ we obtain

$$N<(\log K)^{2M/\log M},$$

provided that $K$ is large enough.

Clearly, there are at most $e^{M}$ possible sets ${\mathcal{Q}}$ satsifying (5.8). Therefore, we see that there is a finite set ${\mathcal{U}}\subseteq{\mathbb{Q}}$ (independent of $k\leq K$) of cardinality

$$\#{\mathcal{U}}\leq e^{M}(\log K)^{2M/\log M}$$

such that if $k\in{\mathcal{K}}_{b}$ then there are two distinct integers $x_{1},x_{2}\in X(k,p)$ with $x_{1}/x_{2}\in{\mathcal{U}}$.

Let $r$ be the multiplicative order of $x_{1}/x_{2}$ modulo $p$. Since $p\mid x_{1}^{r}-x_{2}^{r}$ and $1\leq x_{1},x_{2}\leq k$ we derive $p\leq k^{r}$. Hence for $k\leq K\leq K_{3}$ we have

$$r\geq\frac{\log p}{\log k}>(\log p)^{1/2}.$$

Let ${\mathcal{R}}$ be the subset of all multiplicative orders modulo $p$ that are greater than $(\log p)^{1/2}$ of all rational number $\gamma\in{\mathcal{U}}$. Clearly

$$\#{\mathcal{R}}\leq\#{\mathcal{U}}\leq e^{M}(\log K)^{2M/\log M}. \tag{5.36}$$

From the definition of $X(k,p)$ we see that $x_{1}^{k}\equiv x_{2}^{k}\pmod{p}$. So if $r$ is the multiplicative order of $x_{1}/x_{2}$ then $r\mid k$.

Thus if $k\in{\mathcal{K}}_{b}$ then $k\equiv 0\pmod{r}$ for some $r\in{\mathcal{R}}$. Thus, the contribution $\Sigma_{b}(K)$ to $S(K)$ from “bad” $k$ is

$$\Sigma_{b}(K)=\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\\
k\in{\mathcal{K}}_{b}\end{subarray}}\frac{\#X(k,p)}{k}\leq\sum_{r\in{\mathcal{R}}}\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\\
r\mid k\end{subarray}}\frac{\#X(k,p)}{k}.$$

Applying Corollary 24 and then Corollary 26, we derive

$$\begin{split}\Sigma_{b}(K)&\leq\frac{V\Psi(K,p_{s})}{K}\sum_{\begin{subarray}{c}r\in{\mathcal{R}}\\
r\mid p-1\end{subarray}}\tau((p-1)/r,K/r)\\
&\leq\frac{V\Psi(K,p_{s})}{K}\sum_{\begin{subarray}{c}r\in{\mathcal{R}}\\
r\mid p-1\end{subarray}}\Psi(K/r,q)\end{split} \tag{5.37}$$

where, as before, the prime $q$ is defined by (5.17).

As we have noticed, only the values of $k$ with $k^{k}\geq p/2$ are of interest. So we can always assume that

$$K\geq\frac{\log p}{2\log\log p}.$$

In particular for the parameter ${\tilde{u}}$ given by (5.30) we have ${\tilde{u}}\gg 1$.

We also see from (5.29) that

$$\frac{p_{s}}{\log p_{s}}\leq{\tilde{u}}\left(1+O\left(\frac{1}{\log({\tilde{u}}+1)}\right)\right).$$

So, to estimate $\Psi(K,p_{s})$ we use Lemma 12, where we see that the corresponding values of $Z$ satisfies the inequality

$$Z\leq\frac{p_{s}}{\log p_{s}}\left(1+\log\left(1+\frac{\log K}{p_{s}}\right)\right).$$

We also note that

$$\frac{\log K}{p_{s}}\gg\frac{\log K}{{\tilde{u}}\log({\tilde{u}}+1)}=\frac{\log\log p}{\log({\tilde{u}}+1)}\gg\frac{\log\log p}{\log\log\log p}.$$

Therefore

$$\begin{split}Z&\leq\frac{p_{s}}{\log p_{s}}\left(1+\log\frac{\log K}{p_{s}}+o(1)\right)\\
&={\tilde{u}}\left(1+O\left(\frac{1}{\log({\tilde{u}}+1)}\right)\right)\left(\log\frac{\log K}{{\tilde{u}}\log({\tilde{u}}+1)}+O(1)\right)\\
&={\tilde{u}}\left(1+O\left(\frac{1}{\log({\tilde{u}}+1)}\right)\right)\left(\log\frac{\log\log p}{\log({\tilde{u}}+1)}+O(1)\right).\end{split}$$

We now see from Lemma 12 that

$$\log\Psi(K,p_{s})\leq{\tilde{u}}\left(1+O\left(\frac{1}{\log({\tilde{u}}+1)}\right)\right)\left(\log\frac{\log\log p}{\log({\tilde{u}}+1)}+O(1)\right).$$

from which we derive

$$\log\Psi(K,p_{s})\leq{\tilde{u}}\left(\log\frac{\log\log p}{\log({\tilde{u}}+1)}+O\left(\frac{\log\log\log p}{\log({\tilde{u}}+1)}\right)\right). \tag{5.38}$$

To estimate $\Psi(K/r,q)$ for $r\geq r_{0}$ where $r_{0}=(\log p)^{1/2}$ we write

$$\Psi(K/r,q)\leq\Psi(K/r_{0},q).$$

Then, using (5.18), for

$$u=\frac{\log(K/r_{0})}{\log q},$$

we obtain

$$u={\tilde{u}}-1/2+o(1).$$

Now Lemma 17 yields the estimate

$$\Psi(K/r,q)\leq\Psi(K/r_{0},q)\ll\frac{K}{r_{0}}\rho({\tilde{u}}-1/2+o(1))\ll\frac{K}{r_{0}}{\tilde{u}}^{-{\tilde{u}}}. \tag{5.39}$$

Substituting (5.38) and (5.39) in (5.37), we derive

$$\Sigma_{b}(K)\leq\frac{V\#{\mathcal{R}}}{r_{0}}\exp(\xi)$$

where

$$\begin{aligned}\xi&=&{\tilde{u}}\left(\log\frac{\log\log p}{\log({\tilde{u}}+1)}-\log({\tilde{u}}+1)+O\left(\frac{\log\log\log p}{\log({\tilde{u}}+1)}\right)\right)\ \\ &=&{\tilde{u}}\left(\log\frac{\log\log p}{{\tilde{u}}\log({\tilde{u}}+1)}+O\left(\frac{\log\log\log p}{\log({\tilde{u}}+1)}\right)\right).\end{aligned}$$

Considering the cases ${\tilde{u}}\leq(\log\log p)^{1/3}$ and ${\tilde{u}}>(\log\log p)^{1/3}$ separately, we see that

$${\tilde{u}}\frac{\log\log\log p}{\log({\tilde{u}}+1)}=O\left((\log\log p)^{1/2}+{\tilde{u}}\right).$$

Thus

$$\begin{split}\Sigma_{b}(K)\leq V\#{\mathcal{R}}&(\log p)^{-1/2+o(1)}\\
&\exp\left({\tilde{u}}\left(\log\frac{\log\log p}{{\tilde{u}}\log({\tilde{u}}+1)}+C\right)\right)\end{split} \tag{5.40}$$

for some absolute constant $C>1$. Considering the cases ${\tilde{u}}\leq U_{1}$, $U_{1}<{\tilde{u}}\leq U_{2}$ and ${\tilde{u}}>U_{2}$ separately, where

$$U_{1}=\frac{\log\log p}{(\log\log\log p)^{2}}\qquad\mbox{and}\qquad U_{2}=e^{2C}\frac{\log\log p}{\log\log\log p},$$

we see that

$${\tilde{u}}\left(\log\frac{\log\log p}{{\tilde{u}}\log({\tilde{u}}+1)}+C\right)\ll\frac{\log\log p\log\log\log\log p}{\log\log\log p}=o(\log\log p).$$

So inserting this bound in (5.40) and recalling (5.28) and (5.36) we arrive to the estimate

$$\Sigma_{b}(K)\leq e^{M}(\log K)^{2M/\log M}(\log p)^{-0.49+o(1)}$$

Taking

$$M=10^{-2}\log\log p \tag{5.41}$$

and recallinq (5.33) we finally derive

$$\#{\mathcal{L}}_{b}\ll K(\log p)^{-1/3}. \tag{5.42}$$

To estimate $\#{\mathcal{L}}_{g}$ we observe that for any “good” $m$ the number of occurencies of $m$ in ${\mathcal{L}}$ is estimated by the bound (5.31) which with $M$ given by (5.41) becomes

$$\#X\left((p-1,m),p\right)\leq(c_{0}{\tilde{u}})^{s}$$

where $c_{0}=100c$.

The multiset ${\mathcal{L}}$ contains only elements from the set

$${\mathfrak{L}}=\{dl\leq K~:~d\mid p-1,\ l\leq V\}.$$

Hence,

$$\#{\mathcal{L}}_{g}\leq(c_{0}{\tilde{u}})^{s}\#{\mathfrak{L}}. \tag{5.43}$$

We can estimate $\#{\mathfrak{L}}$ by Lemma 25 as

$$\#{\mathfrak{L}}\leq\Psi(K,q*), \tag{5.44}$$

where $q*$ is the largest prime number with

$$\prod_{\begin{subarray}{c}V<\ell\leq q*\\
\ell~\mathrm{prime}\end{subarray}}\ell\leq p-1.$$

By the prime number theorem,

$$\prod_{\begin{subarray}{c}\ell\leq q*\\
\ell~\mathrm{prime}\end{subarray}}\ell\leq pe^{O(V)}.$$

Using the pirme number theorem again and (5.28) we get

$$q*\leq\left(1+o(1)\right)\log\left(pe^{O(V)}\right)=\left(1+o(1)\right)\log p.$$

By Lemma 17 we have

$$\begin{aligned}\Psi(K,q*)&\ll&K\rho(w)\\ &=&K\exp\left(-w(\log(w+1)+\log\log(w+2)+O(1))\right),\end{aligned}$$

where

$$w={\tilde{u}}=\frac{\log K}{\log q*}={\tilde{u}}(1+o(1/\log\log p))={\tilde{u}}(1+o({\tilde{u}}^{-1/6})).$$

Therefore,

$$\Psi(K,q*)\ll K\rho(w)=K\exp\left(-{\tilde{u}}(\log({\tilde{u}}+1)+\log\log({\tilde{u}}+2)+O(1))\right).$$

Combining this inequality with (5.43) and (5.44) we get

$$\#{\mathcal{L}}_{g}\ll K\exp\left(-\frac{1}{2}{\tilde{u}}\log\log({\tilde{u}}+2)\right). \tag{5.45}$$

We now see from (5.32), (5.42), and (5.45) that

$$\sum_{\begin{subarray}{c}k\mid p-1,\\
K/V<k\leq K\end{subarray}}\frac{T((p-1)/k,p)}{k}\ll(\log p)^{-1/3}+\exp\left(-\frac{1}{2}{\tilde{u}}\log\log({\tilde{u}}+2)\right).$$

Taking the sum over $K=(\log p)^{\nu/100}$, $100\leq\nu\leq 100(\log\log p)^{6}$ with ${\tilde{u}}=\nu/100$ and for $K=K_{3}$ with ${\tilde{u}}=(\log\log p)^{6}$ we conclude the proof. ∎

### 5.7. Proof of Theorem 11

Theorem 11 follows immediately from the equation (5.5), the asymptotic formula (5.6) and Lemmas 28, 29 and 30.

### 5.8. Lower bound

To prove (1.14) we recall that for any $d\mid p-1$ we have

$$T(d,p)=\frac{1}{d}\varphi\left(\frac{p-1}{d}\right)+O\left(p^{1/2+o(1)}\right),$$

where $\varphi(k)$ is the Euler function, see [16, Proposition 4.3(a)]. Thus for any $D$, we derive from (5.1) that

$$F(p)\geq\sum_{\begin{subarray}{c}d\mid p-1\\
d\leq D\end{subarray}}dT(d,p)=\sum_{\begin{subarray}{c}d\mid p-1\\
d\leq D\end{subarray}}\varphi\left(\frac{p-1}{d}\right)+O\left(Dp^{1/2+o(1)}\right). \tag{5.46}$$

Using the trivial bound $\varphi(k)\leq k$ we now obtain

$$\sum_{\begin{subarray}{c}d\mid p-1\\
d\leq D\end{subarray}}\varphi\left(\frac{p-1}{d}\right)=\sum_{d\mid p-1}\varphi\left(\frac{p-1}{d}\right)+O\left(p^{1+o(1)}D^{-1}\right). \tag{5.47}$$

Also, it is known that

$$\sum_{d\mid p-1}\varphi\left(\frac{p-1}{d}\right)=p-1. \tag{5.48}$$

Taking $D=p^{1/4}$, we see that (5.46), (5.47) and (5.48) imply (1.14).

### 5.9. Estimates for almost all primes

Take an arbitrary increasing function $g:\,{\mathbb{R}}_{+}\to{\mathbb{R}}_{+}$ such that $g(u)\to\infty$ as $u\to\infty$. It is easy to see from the proof of Lemma 30 that

$$S(K_{3},K_{4})=o(1)$$

where

$$K_{4}=(\log p)^{g(p)/3}.$$

Combining this with Lemmas 28 and 29, we get

$$\sum_{\begin{subarray}{c}k\mid p-1,\\
k>K_{4}\end{subarray}}\frac{T((p-1)/k,p)}{k}=1+o(1).$$

Therefore, taking

$$\widetilde{K}_{4}=(\log x)^{g(x)/3}$$

for a sufficiently large $x$, by the arguments from [1, Section 5] we conclude that the conjecture (1.12) of J. Holden and P. Moree [16] holds for all but at most

$$E(x)\leq\sum_{k\leq\widetilde{K}_{4}}\sum_{j\leq k}\sum_{p\mid k^{k}-(-j)^{k}}1\ll\widetilde{K}_{4}^{3}=(\log x)^{g(x)}$$

primes $p\leq x$, which substantially improves the bound

$$E(x)\ll\exp\left(12\frac{\log x}{\log\log x}\right).$$

from [5, Section 5].

## Acknowledgement

The research was carried out while the second author was visiting the Institute for Advanced Study; the hospitality and excellent working conditions of this institution are gratefully appreciated.

The research of S. K. was supported in part by Grant N. 11-01-00329 from the Russian Fund of Basic Researches and that of I. S. by ARC grant DP1092835.

## References

- [1]  E. Bombieri, J. Bourgain and S. V. Konyagin, Roots of polynomials in subgroups of ${\mathbb{F}_{p}}^{*}$ and applications to congruences, Int. Math. Res. Notices, 2009 (2009), Art. ID rnn 802, 1–33.
- [2]  J. Bourgain, Mordell’s exponential sum estimate revisited, J. Amer. Math. Soc. 18 (2005), 477–479.
- [3]  J. Bourgain, On the distribution of the residues of small multiplicative subgroups of ${\mathbb{F}_{p}}$, Israel J. Math. 172 (2009), 61–74.
- [4]  J. Bourgain and M. Z. Garaev, On a variant of sum-product estimates and explicit exponential sum bounds in prime fields, Math. Proc. Cambridge Phil. Soc., 146 (2009), 1–21.
- [5]  J. Bourgain, S. V. Konyagin and I. E. Shparlinski, Product sets of rationals, multiplicative translates of subgroups in residue rings and fixed points of the discrete logarithms, Int. Math. Res. Notices, 2008 (2008), Art. ID rnn 090, 1–29.
- [6]  M. Campbell and C. Pomerance, Explicit estimates on some problems concerning primitive roots, Preprint, 2002.
- [7]  T. H. Chan and I. E. Shparlinski, On the concentration of points on modular hyperbolas and exponential curves, Acta Arith., 142 (2010), 59–66.
- [8]  J. Cilleruelo and M. Z. Garaev, Concentration of points on two and three dimensional modular hyperbolas and applications, Preprint, 2010 (available from http://arxiv.org/abs/1007.1526).
- [9]  J. Cilleruelo and J. Jiménez Urroz, The hyperbola $xy=N$, J. Théorie des Nombres of Bordeaux, 12 (2000), 87–92.
- [10]  C. Cobeli and A. Zaharescu, An exponential congruence with solutions in primitive roots, Rev. Roumaine Math. Pures Appl., 44 (1999), 15–22.
- [11]  M. Drmota and R. Tichy, Sequences, discrepancies and applications, Springer-Verlag, Berlin, 1997.
- [12]  D. Grigoriev and G. Tenenbaum, A low complexity probabilistic test for integer multiplication, J. Complexity, 26 (2010), 263–267.
- [13]  A. Hildebrand and G. Tenenbaum, Integers without large prime factors, J. Théorie des Nombres de Bordeaux, 5 (1993), no. 2, 411–484.
- [14]  J. Holden, Fixed points and two cycles of the discrete logarithm, Lect. Notes in Comp. Sci., Springer–Verlag, Berlin, 2369 (2002), 405–416.
- [15]  J. Holden and P. Moree, New conjectures and results for small cycles of the discrete logarithm, High Primes and Misdemeanours: Lectures in Honour of the 60th Birthday of Hugh Cowie Williams, Fields Institute Communications, 41 (2004), Amer. Math. Soc., 245–254.
- [16]  J. Holden, P. Moree, Some heuristics and results for small cycles of the discrete logarithm, Math. Comp. 75 (2006), 419–449.
- [17] S. V. Konyagin and I. E. Shparlinski, Character sums with exponential functions and their applications, Cambridge Univ. Press, Cambridge, 1999.
- [18]  J. F. Koksma, Some theorems on diophantine inequalities, Math. Centrum Scriptum no. 5, Amsterdam, 1950.
- [19]  W. Rudin, Functional analysis, McGraw-Hill Science/Engineering/Math, 1991.
- [20]  P. Szüsz, On a problem in the theory of uniform distribution, Comptes Rendus Premier Congrès Hongrois, Budapest, 1952, 461–472 (in Hungarian).
- [21]  W. P. Zhang, On a problem of Brizolis, Pure Appl. Math., 11 (1995), suppl., 1–3 (in Chinese).
