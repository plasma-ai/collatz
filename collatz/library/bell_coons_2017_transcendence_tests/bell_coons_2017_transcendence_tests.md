# Transcendence tests for Mahler functions

Jason P. Bell and Michael Coons

## Abstract.

We give two tests for transcendence of Mahler functions. For our first, we introduce the notion of the eigenvalue $\lambda_{F}$ of a Mahler function $F(z)$, and develop a quick test for the transcendence of $F(z)$ over $\mathbb{C}(z)$, which is determined by the value of the eigenvalue $\lambda_{F}$. While our first test is quick and applicable for a large class of functions, our second test, while a bit slower than our first, is universal; it depends on the rank of a certain Hankel matrix determined by the initial coefficients of $F(z)$. We note that these are the first transcendence tests for Mahler functions of arbitrary degree. Several examples and applications are given.

*Key words and phrases:* Transcendence, Mahler functions, radial asymptotics

*2010 Mathematics Subject Classification* Primary 11J91; Secondary 39A06, 30B30

## 1. Introduction

A function $F(z)\in\mathbb{C}[z]$ is called a $k$-Mahler function provided there are integers $k\geqslant 2$ and $d\geqslant 1$ such that

$$a_{0}(z)F(z)+a_{1}(z)F(z^{k})+\cdots+a_{d}(z)F(z^{k^{d}})=0, \tag{1}$$

for some polynomials $a_{0}(z),\ldots,a_{d}(z)\in\mathbb{C}[z]$. The minimal such positive integer $d$ is called the degree of the $k$-Mahler function $F(z)$.

These functions were introduced by Mahler [18, 19, 20], who was interested in the transcendence of several specific Mahler functions and their special values. The classical example is the Fredholm number $\sum_{n\geqslant 0}2^{-2^{n}},$ the transcendence of which follows from the transcendence of the associated function $A(z)=\sum_{n\geqslant 0}z^{2^{n}}$ that satisfies the Mahler functional equation

$$zA(z)-(z+1)A(z^{2})+A(z^{4})=0.$$

The function $A(z)$ is the canonical example of a function that has the unit circle as a natural boundary, and so it is transcendental; indeed, this example is included in Whittaker and Watson’s classic text, A Course of Modern Analysis [24, Section 5\cdot501], which first appeared well-before the work of Mahler.

In a step towards classifying the diffeo-algebraic nature of Mahler functions, Bézivin [4] showed that a Mahler function, which satisfies a homogeneous linear differential equation, is necessarily rational. Since algebraic functions satisfy such differential equations, his result shows that an irrational Mahler function cannot be algebraic. Thus in order to determine the transcendence of a Mahler function, one need only show irrationality.

Until now, only ad hoc methods have been used to prove the transcendence of various Mahler functions. In this short paper, we rectify this situation by providing two tests for transcendence of Mahler functions. Our first test is formulated by associating a characteristic polynomial to a Mahler function. If this characteristic polynomial has distinct nonzero roots (in $\mathbb{C}$), then there is a root $\lambda_{F}$ that is naturally associated to $F(z)$, which we call the eigenvalue of $F(z)$. Our first test is stated in Figure 1.

**Figure 1.** Eigenvalue test for transcendence of Mahler functions.

Eigenvalue test for transcendence of Mahler functions.

Let $k\geqslant 2$ and $d\geqslant 1$ be integers and $F(z)$ be a $k$-Mahler function converging inside the unit disc satisfying

$$a_{0}(z)F(z)+a_{1}(z)F(z^{k})+\cdots+a_{d}(z)F(z^{k^{d}})=0,$$

for polynomials $a_{0}(z),\ldots,a_{d}(z)\in\mathbb{C}[z]$. Set $a_{i}:=a_{i}(1)$ and form the polynomial

$$p_{F}(\lambda):=a_{0}\lambda^{d}+a_{1}\lambda^{d-1}+\cdots+a_{d-1}\lambda+a_{d}.$$

If $a_{0}a_{d}\neq 0$ and $p_{F}(\lambda)$ has distinct roots, then the function $F(z)$ is transcendental over $\mathbb{C}(z)$ provided

- $p(k^{n})\neq 0$ for all $n\in\mathbb{Z}$ or

- the eigenvalue $\lambda_{F}\neq k^{n}$ for any $n\in\mathbb{Z}$.

If $\lambda_{F}=k^{n}$ for some $n\in\mathbb{Z}$, the test is inconclusive.

While our first test can be completed quickly, it applies only to Mahler functions satisfying certain conditions, such as analyticity in the unit disc. Our second test is unconditional; it is stated in Figure 2.

**Figure 2.** Universal test for transcendence of Mahler functions.

Universal test for transcendence of Mahler functions.

Let $k\geqslant 2$ and $d\geqslant 1$ be integers and $F(z)$ be a $k$-Mahler function satisfying

$$a_{0}(z)F(z)+a_{1}(z)F(z^{k})+\cdots+a_{d}(z)F(z^{k^{d}})=0,$$

for polynomials $a_{0}(z),\ldots,a_{d}(z)\in\mathbb{C}[z]$. Set $H:=\max\{\deg a_{i}(z):i=0,\ldots,d\}$ and

$$\kappa:=\lfloor H(k-1)/(k^{d+1}-2k^{d}+1)\rfloor+\lfloor H/k^{d-1}(k-1)\rfloor+1.$$

1.  Compute the coefficient, $f(i)$, of $z^{i}$ of $F(z)$ for

    $$i=0,1,\ldots,\kappa+H+\kappa(k^{d+1}-1)/(k-1).$$

2.  Form the

    $$(1+\kappa)\times(1+H+\kappa(k^{d+1}-1)/(k-1))$$

    matrix ${\bf M}$ whose $(i,j)$-entry if $f(i+j-2)$.

3.  Put this matrix in echelon form and verify whether it has full rank (i.e., rank equal to $1+\kappa$).

4.  If it does, then $F(z)$ is transcendental; otherwise it is rational.

This paper contains three further sections. In Section 2, we prove the validity of our eigenvalue transcendence test via a result on the radial asymptotics of Mahler functions, which itself is of independent interest. In Section 3, we focus on our universal transcendence test. In the last section, we list a few examples and remarks about the our two tests.

**Remark 1.** Our transcendence tests should be compared with two earlier results of Coons, [7, Theorem 2.2] and [8, Theorem 3.1], which established transcendence tests for very specific families of Mahler functions of degree one and two.

## 2. Eigenvalues and transcendence of Mahler functions

Suppose that $F(z)$ is a $k$-Mahler function satisfying (1) that converges inside the unit disc and for $i=0,\ldots,d$ define $a_{i}:=a_{i}(1)$. Then the function $f(x):=F(z^{k^{d}})=F(e^{-k^{d}t})$, where $z=e^{-t}$ and $t=k^{-x}$, satisfies the Poincaré difference equation

$$\left(a_{0}+O(k^{-x})\right)f(x+d)+\cdots+\left(a_{d-1}+O(k^{-x})\right)f(x+1)+\left(a_{d}+O(k^{-x})\right)f(x)=0,$$

which has limiting characteristic polynomial

$$p_{F}(\lambda):=a_{0}\lambda^{d}+a_{1}\lambda^{d-1}+\cdots+a_{d-1}\lambda+a_{d}. \tag{2}$$

If $a_{0}a_{d}\neq 0$ and $\lambda_{1},\ldots,\lambda_{d}$ are distinct, a direct application of a theorem of Evgrafov [14] (see also [13] for background) gives the existence of an eigenvalue $\lambda_{F}\in\{\lambda_{1},\ldots,\lambda_{d}\}$ such that

$$f(x)=\tilde{C}\lambda_{F}^{x}(1+o(1))$$

as $x\to\infty$ along $x\equiv x_{0}(\bmod\ \mathbb{Z})$ for some $\tilde{C}=\tilde{C}(x_{0})\neq 0$. Note that $\tilde{C}(x)$ is a $1$-periodic real-analytic function in an interval $x>\sigma_{0}$ because of the analytic dependence of the solution of the difference equation on the initial data.

This implies that as $t\to 0^{+}$

$$F(e^{-t})=\frac{\hat{C}(t)}{t^{\log_{k}\lambda_{F}}}(1+o(1)),$$

and further

$$F(z)=\frac{C(z)}{(1-z)^{\log_{k}\lambda_{F}}}(1+o(1)),$$

as $z\to 1^{-}$, where $C(z)$ is real-analytic and satisfies $C(z)=C(z^{k})$ for $z\in(0,1)$. Here we have used $\log_{k}$ to denote the principal value of the base-$k$ logarithm.

In the notation of the previous paragraph, we have proved the following theorem.

**Theorem 1.** Let $F(z)$ be a $k$-Mahler function satisfying (1) whose characteristic polynomial $p_{F}(\lambda)$ has distinct roots. Then there is an eigenvalue $\lambda_{F}$ with $p_{F}(\lambda_{F})=0$, such that as $z\to 1^{-}$

$$F(z)=\frac{C(z)}{(1-z)^{\log_{k}\lambda_{F}}}(1+o(1)),$$

where $\log_{k}$ denotes the principal value of the base-$k$ logarithm and $C(z)$ is a real-analytic nonzero oscillatory term, which on the interval $(0,1)$ is bounded away from $0$ and $\infty$, and satisfies $C(z)=C(z^{k})$.

**Remark 2.** Questions about the asymptotic behaviour of Mahler functions are quite classical, and some special cases of Theorem 1 are known. See, e.g., Mahler [21], de Bruijn [9], Dumas [11], Dumas and Flajolet [12], and most recently Brent, Coons, and Zudilin [5].

Our next result proves the validity of our eigenvalue transcendence test; it is a near-immediate corollary of Theorem 1.

**Theorem 2.** Let $F(z)$ be a $k$-Mahler function converging inside the unit disc. If the eigenvalue $\lambda_{F}$ exists and is not an integral power of $k$, then $F(z)$ is transcendental over $\mathbb{C}(z)$.

*Proof.* We use Bézivin’s result (discussed in the Introduction), so that we only need prove the irrationality of $F(z)$.

To this end, suppose that $F(z)$ is a $k$-Mahler function converging inside the unit disc, and that the eigenvalue $\lambda_{F}$ exists and is not an integral power of $k$. Then Theorem 1 implies that

$$0<\liminf_{z\to 1^{-}}\ (1-z)^{\beta}F(z)\leqslant\limsup_{z\to 1^{-}}\ (1-z)^{\beta}F(z)<\infty,$$

where $\beta:=\log_{k}\lambda_{F}$ is not integral. This immediately implies that $F(z)$ is irrational, as a rational function can have only integral order zeros and poles, and cannot exhibit strange oscillatory behaviour. ∎

Theorem 1 asserts the existence of an eigenvalue associated to $F(z)$, which we call $\lambda_{F}$, and Theorem 2 uses the value of $\lambda_{F}$ to give a transcendence result. Our next result of this section gives a way to calculate $\lambda_{F}$, so that one may apply the above results to specific examples.

**Proposition 1.** Let $F(z)$ be a $k$-Mahler function, converging inside the unit disc, for which $\lambda_{F}$ exists. Then

$$\lim_{z\to 1^{-}}\frac{F(z)}{F(z^{k})}=\lambda_{F}.$$

*Proof.* This follows directly from Theorem 1. To see this, note that using the identity

$$1-z^{k}=(1-z)(1+z+\cdots+z^{k-1})=(1-z)k(1+o(1)),$$

valid as $z\to 1^{-}$, applying Theorem 1 to $F(z^{k})$ gives

$$F(z^{k})=\frac{C(z^{k})}{(1-z^{k})^{\log_{k}\lambda_{F}}}(1+o(1))=\frac{1}{k^{\log_{k}\lambda_{F}}}\cdot\frac{C(z)}{(1-z)^{\log_{k}\lambda_{F}}}(1+o(1)).$$

Thus

$$\frac{F(z)}{F(z^{k})}=k^{\log_{k}\lambda_{F}}(1+o(1))=\lambda_{F}(1+o(1)),$$

which is the desired result. ∎

This proposition gives the following corollary.

**Corollary 1.** Let $F(z)\in\mathbb{R}[[z]]$ be a $k$-Mahler function, converging inside the unit disc, for which $\lambda_{F}$ exists. Then $\lambda_{F}\in\mathbb{R}$.

Corollary 1 should be compared to Perron’s Theorem and the Perron-Frobenius Theorem regarding the spectral radius of a real matrix with positive or nonnegative entries; see [15, 16, 17, 22, 23].

## 3. Universal test for transcendence of Mahler functions

As recalled in the Introduction, a result of Bézivin [4] allows one to determine transcendence of a Mahler function by proving only irrationality. So let’s suppose that we have a rational solution to (1). What can we say then? Our first result of this section gives bounds on the degrees of the numerator and the denominator of a rational Mahler function.

**Proposition 2.** Let $F(z)=P(z)/Q(z)$ be a rational $k$-Mahler function satisfying (1) with $\gcd(P(z),Q(z))=1$ and set $H:=\max\{\deg a_{i}(z):i=0,\ldots,d\}.$ Then

$$\deg Q(z)\leqslant\lfloor H(k-1)/(k^{d+1}-2k^{d}+1)\rfloor,$$

and

$$\deg P(z)\leqslant\deg Q(z)+\lfloor H/k^{d-1}(k-1)\rfloor.$$

*Proof.* Write $F(z)=P(z)/Q(z)$ with $\gcd(P(z),Q(z))=1$. Since $F(z)$ is a power series, $Q(0)\neq 0$. Then we have

$$\sum_{i=0}^{d}a_{i}(z)P(z^{k^{i}})/Q(z^{k^{i}})=0.$$

In particular, if we multiply both sides by

$$R(z):=\prod_{j=0}^{d-1}Q(z^{k^{j}}),$$

we see that $Q(z^{k^{d}})$ must divide $a_{d}(z)P(z^{k^{d}})R(z)$. Since $\gcd(P(z),Q(z))=1$, we then have that $Q(z^{k^{d}})$ divides $a_{d}(z)R(z)$. Let $D$ denote the degree of $Q(z)$. Then considering degrees, we have

$$k^{d}D\leqslant\deg a_{d}(z)+\deg R(z)\leqslant H+D+kD+\cdots+k^{d-1}D.$$

In other words, $(k^{d}-k^{d-1}-\cdots-1)D\leqslant H$. Since

$$k^{d}-k^{d-1}-\cdots-1=k^{d}-(k^{d}-1)/(k-1)\geqslant k^{d}(k-2)/(k-1),$$

if $k>2$, we have

$$D\leqslant H(k-1)/k^{d}(k-2).$$

If $k=2$, then all we get is $D\leqslant H$. In any case, setting

$$A(H,k,d):=\lfloor H(k-1)/(k^{d+1}-2k^{d}+1)\rfloor,$$

we have $D=\deg Q(z)\leqslant A(H,k,d)$.

Similarly, we can bound the degree of $P(z)$, but this is slightly more subtle. Suppose that $F(z)=P(z)/Q(z)$ has a pole at $z=\infty$ of order $M>0$ with $Mk^{d-1}+H<Mk^{d}$. Since $F(z)$ satisfies (1), we have

$$F(z^{k^{d}})a_{d}(z)=-\sum_{i=0}^{d-1}a_{i}(z)F(z^{k^{i}}). \tag{3}$$

Now, the right-hand side of (3) has a pole at $z=\infty$ of order at most $k^{d-1}M+H$ and the left-hand side of (3) has a pole at $z=\infty$ of order at least $k^{d}M$. Since the equality (3) must hold, we conclude that $Mk^{d-1}+H\geqslant Mk^{d}$ and so $M\leqslant H/(k^{d}-k^{d-1}).$ In other words,

$$\deg P(z)\leqslant\deg Q(z)+H/k^{d-1}(k-1).\qed$$

While we can bound the degrees of the numerator and the denominator of a rational Mahler function, unfortunately, deciding whether a general power series is a rational function is still not effectively determinable. After all, one can imagine that the function is very close to some rational function and one must go very far out when looking at its coefficients to see that it is irrational. Fortunately, as we now show, deciding whether a Mahler function is a rational function is effective.

**Lemma 1.** Let $F(z)$ be a Mahler function satisfying (1). If $P(z)/Q(z)$ is a rational function with $Q(0)\neq 0$ and the degrees of $P(z)$ and $Q(z)$ are strictly less than some positive integer $\kappa$, then $F(z)-P(z)/Q(z)$ is either identically zero or it has a nonzero coefficient of $z^{i}$ for some $i\leqslant H+\kappa\cdot k^{d+1}/(k-1)$.

*Proof.* Suppose not. Then $F(z)-P(z)/Q(z)=z^{M}T(z)$ for some nonzero power series $T(z)$ with $T(0)$ nonzero and some $M>H+\kappa\cdot k^{d+1}/(k-1)$. Then we have

$$\sum_{i=0}^{d}a_{i}(z)P(z^{k^{i}})/Q(z^{k^{i}})=\sum_{i=0}^{d}a_{i}(z)z^{Mk^{i}}T(z^{k^{i}}). \tag{4}$$

Notice the right-hand side of (4) has a zero of at least order $M$ at $z=0$. On the other hand, we can write the left-hand side of (4) as a rational function with denominator $Q(z)Q(z^{k})\cdots Q(z^{k^{d}})$ and numerator

$$\sum_{i=0}^{d}a_{i}(z)P(z^{k^{i}})R_{i}(z),$$

where $R_{i}(z):=\prod_{j\neq i}Q(z^{k^{j}})$. Thus the numerator of the left-hand side of (4) when written in lowest terms has degree at most $H+\kappa(k^{d}+\cdots+k+1)$. But this can occur only if the left-hand side of (4) is identically zero since $M>H+\kappa(k^{d+1}-1)/(k-1)$, a contradiction. ∎

We can now show that our universal transcendence test (see Figure 2 in the Introduction) is valid.

*Proof of Universal test for transcendence of Mahler functions.* Let ${\bf M}$ be the matrix formed in Step 2 of our universal transcendence test described in Figure 2.

Suppose that ${\bf M}$ does not have full rank. Then there is a nonzero row vector ${\bf q}:=[q_{0},q_{1},\ldots,q_{\kappa}]$ such that ${\bf q}\cdot{\bf M}=0$. In other words,

$$(q_{\kappa}+q_{\kappa-1}z+\cdots+q_{0}z^{\kappa})F(z)$$

has the property that $0$ is the coefficient of $z^{i}$ for $i=\kappa,\ldots,\kappa+H+\kappa(k^{d+1}-1)/(k-1)$; that is, there is a polynomial $P(z)$ of degree less than $\kappa$ such that

$$(q_{\kappa}+q_{\kappa-1}z+\cdots+q_{0}z^{\kappa})F(z)-P(z)$$

has a zero of order at least $\kappa+H+\kappa(k^{d+1}-1)/(k-1)$ at $z=0$. Then $P(z)$ must have an order of zero at $z=0$ that is at least as great as the order of zero of $Q(z):=q_{\kappa}+q_{\kappa-1}z+\cdots+q_{0}z^{\kappa}$ at $z=0$. This means that $P(z)/Q(z)$ can be reduced to be written as a ratio of polynomials of degree less than $\kappa$ with the denominator being nonzero at $z=0$ and such that $F(z)-P(z)/Q(z)$ has a zero at $z=0$ of order at least $H+\kappa(k^{d+1}-1)/(k-1)$. Lemma 1 gives then that $F(z)-P(z)/Q(z)$ is identically zero and hence $F(z)$ is rational.

Conversely, if $F(z)$ is rational, then we write $F(z)=P(z)/Q(z)$ with the degree of $P(z)$ and $Q(z)$ less than $\kappa$ and use $Q(z)$ to provide a nonzero row vector ${\bf q}$ as above with ${\bf q}\cdot{\bf M}=0$. ∎

## 4. Some examples and remarks

Before giving some examples using both our tests, we consider the complexity of our universal transcendence test. Notice the functional equation (1) for $F(z)$ allows one to compute the coefficients of $F(z)$ up to $z^{n}$ in ${\rm O}(n)$ steps. Row reduction of an $m\times n$ matrix can certainly be done in ${\rm O}(mn^{2})$ steps, so in principle our universal transcendence test can be done in ${\rm O}(\kappa^{3}k^{2d})={\rm O}(H^{3}k^{2d})$ operations, where $\kappa$ and $H$ are as defined in Figure 2. Of course, for small Mahler degrees, our eigenvalue test (when applicable) can be very fast, and sometimes even done by inspection (e.g., when $F(z)$ is a degree-$2$ Mahler function using the quadratic formula).

To begin our examples, we note that our eigenvalue transcendence test (via Theorem 2) implies the following general result for degree-$1$ Mahler functions.

**Corollary 2.** Let $k\geqslant 2$ be a positive integer and $r(z)\in\mathbb{C}(z)$ be convergent inside the unit disc with $r(1)$ defined and not equal to $k^{n}$ for some $n\in\mathbb{Z}$. Then the infinite product

$$F(z):=\prod_{n\geqslant 0}r(z^{k^{n}})$$

is transcendental over $\mathbb{C}(z)$.

Setting $r(z)=(1+z+z^{2})/z$, Corollary 2 provides a new proof of the transcendence of the generating function of the Stern sequence, which was first proved in [6].

We proceed with some examples of degree-$2$ and degree-$3$ Mahler functions.

**Example 1.** The canonical examples of degree-$2$ Mahler functions are the pair $F(z)$ and $G(z)$ defined by Dilcher and Stolarsky [10]. That is, let $F(z)$ and $G(z)$ be the two $2$-Mahler functions of degree $2$ with coefficients in $\{0,1\}$ for which

$$F(z)-(1+z+z^{2})F(z^{4})+z^{4}F(z^{16})=0,$$

and

$$zG(z)-(1+z+z^{2})G(z^{4})+G(z^{16})=0.$$

Using our eigenvalue transcendence test, we note that in both cases the characteristic polynomial is $p_{F}(\lambda)=p_{G}(\lambda)=\lambda^{2}-3\lambda+1,$ which has roots $(3\pm\sqrt{5})/3$. As neither of these roots is a power of $2$, both $F(z)$ and $G(z)$ are transcendental. This result was previous proved by us [6] and independently by Adamczewski [1].

Repeating using our universal transcendence test for $F(z)$ as defined in the previous paragraph, we have $k=4$, $d=2$, and $H=4$. We get

$$\kappa=\lfloor 12/33\rfloor+\lfloor 4/12\rfloor+1=1.$$

Thus we must check the rank of the $2\times 26$ matrix ${\bf M}$ and see whether or not it has rank $2$. Computing just first three columns we see that

$${\bf M}=\left[\begin{array}[]{rrrr}1&1&1&\cdots\\
1&1&0&\cdots\end{array}\right],$$

and so ${\bf M}$ has full rank and thus $F(z)$ is transcendental. Our universal transcendence test for the function $G(z)$ is done similarly.

We provide two more results of degree-$2$ Mahler functions that are of interest to communities in theoretical computer science and combinatorics on words. Both examples contain $2$-automatic sequences whose generating functions are $2$-Mahler functions. In both cases, transcendence is known, and can be deduced from results of Adamczewski and Bugeaud [2], Adamczewski and Rivoal [3], or even from more naïve approaches.

**Example 2.** The Rudin-Shapiro sequence is given by the recurrences $r_{0}=1,$ $r_{2n}=r_{n}$, $r_{4n+1}=r_{n}$, and $r_{4n+3}=-r_{2n+1}.$ The sequence $\{r_{n}\}_{n\geqslant 0}$ is $2$-automatic and as a consequence of the above relations, its generating function $R(z)=\sum_{n\geqslant 0}r_{n}z^{n}$ satisfies the $2$-Mahler equation

$$R(z)-(1-z)R(z^{2})-2zR(z^{4})=0.$$

The function $R(z)$ has the characteristic polynomial $p_{R}(\lambda)=\lambda^{2}-2.$ Since the values of $r_{n}$ are $\pm 1$, we have that the root corresponding to $R(z)$ is $\lambda_{R}=\sqrt{2}$, which is not a power of $2$. Transcendence of $R(z)$ now follows from Theorem 2.

To apply our universal transcendence test, we see $k=2$, $d=2$, $H=1$, and we get $\kappa=2$. Thus we look at the associated $3\times 16$ matrix and determine whether or not it has rank $3$. Looking at the first $3$ columns, we have

$${\bf M}=\left[\begin{array}[]{rrrr}1&1&1&\cdots\\
1&1&-1&\cdots\\
1&-1&1&\cdots\end{array}\right],$$

which has full rank and so we have transcendence of $R(z)$.

**Example 3.** The Baum-Sweet sequence is given by the recurrences $b_{0}=1,$ $b_{4n}=b_{2n+1}=b_{n}$, and $b_{4n+2}=0.$ The sequence $\{b_{n}\}_{n\geqslant 0}$ is also $2$-automatic and as a consequence of the above relations, its generating function $B(z)=\sum_{n\geqslant 0}b_{n}z^{n}$ satisfies the $2$-Mahler equation

$$B(z)-zB(z^{2})-B(z^{4})=0.$$

The function $B(z)$ has the characteristic polynomial $p_{B}(\lambda)=\lambda^{2}-\lambda-1.$ Since the values of $b_{n}$ are $0$ or $1$, we have that $\lambda_{B}=(1+\sqrt{5})/2$. Theorem 2 implies that $B(z)$ is transcendental.

Our universal transcendence test is completed similar to the Rudin-Shapiro example; we leave it for the interested reader.

The following is an example concerning a Mahler function of degree $3$. This example seems to be the first transcendence result in the literature for a Mahler function of degree larger than $2$.

**Example 4.** Consider the following example of Dumas [11, Example 64] of a $2$-Mahler function of degree $3$; that is, consider the function $H(z)$ beginning

$$H(z)=z+z^{2}+2z^{3}+z^{4}+5z^{5}+2z^{6}+7z^{7}+z^{8}+9z^{9}+5z^{10}+\cdots,$$

which satisfies

$$z^{3}H(z)+z^{2}(2z^{4}-2z^{2}-z-2)H(z^{2})\\
-(4z^{8}+5z^{6}+z^{4}-2z^{2}-1)H(z^{4})\\
+(4z^{8}+2z^{4}-1-6z^{12})H(z^{8})=0.$$

The function $H(z)$ has the characteristic polynomial $p_{H}(\lambda)=\lambda^{3}-3\lambda^{2}-7\lambda-1$, which has distinct roots. Moreover, we see that $\lambda_{H}\approx 4.577089445$, which is not a power of $2$, and so $H(z)$ is transcendental.

To apply our universal transcendence test here one has $H=12$, $k=2$, $d=3$, and so since $\kappa=15$ one needs to compute a $16\times 253$ matrix. While, as before, one could probably get by with many fewer columns, our eigenvalue test works much faster in this case.

We end our paper with the canonical example of a degree-$1$ Mahler function, and a function for which our eigenvalue transcendence test is not applicable.

**Example 5.** The Thue-Morse sequence $\{t(n)\}_{n\geqslant 0}$ is given by $t(n)=(-1)^{s_{2}(n)}$, where $s_{2}(n)$ is the number of ones in the binary expansion of $n$. The generating function $T(z)=\sum_{n\geqslant 0}t(n)z^{n}$ satisfies

$$T(z)-(1-z)T(z^{2})=0.$$

Here $p_{T}(z)=\lambda+0,$ so since $a_{1}=0$, our eigenvalue transcendence test cannot be applied.

To apply our universal test, we note that $d=1$, $k=2$, and $H=1$. So $\kappa=2$, and we compute the rank of the $3\times 9$ matrix

$${\bf M}=\left[\begin{array}[]{rrrrrrrrr}-1&1&-1&1&1&-1&-1&1&1\\
1&-1&1&1&-1&-1&1&1&-1\\
-1&1&1&-1&-1&1&1&-1&1\end{array}\right].$$

Here one need only consider columns $2$ through $4$ to see that ${\bf M}$ has full rank, and indeed $T(z)$ is transcendental.

## References

- [1] Boris Adamczewski, *Non-converging continued fractions related to the Stern diatomic sequence*, Acta Arith. 142 (2010), no. 1, 67–78. MR 2601050 (2011e:11123)
- [2] Boris Adamczewski and Yann Bugeaud, *On the complexity of algebraic numbers. I. Expansions in integer bases*, Ann. of Math. (2) 165 (2007), no. 2, 547–565. MR 2299740 (2008a:11130)
- [3] Boris Adamczewski and Tanguy Rivoal, *Irrationality measures for some automatic real numbers*, Math. Proc. Cambridge Philos. Soc. 147 (2009), no. 3, 659–678. MR 2557148 (2010i:11110)
- [4] Jean-Paul Bézivin, *Sur une classe d’équations fonctionnelles non linéaires*, Funkcial. Ekvac. 37 (1994), no. 2, 263–271. MR 1299865 (96a:39021)
- [5] Richard P. Brent, Michael Coons, and Wadim Zudilin, *Algebraic independence of mahler functions via radial asymptotics*, Int. Math. Res. Not. IMRN, 33 pages, to appear.
- [6] Michael Coons, *The transcendence of series related to Stern’s diatomic sequence*, Int. J. Number Theory 6 (2010), no. 1, 211–217. MR 2641723 (2011i:11015)
- [7] by same author, *Extension of some theorems of W. Schwarz*, Canad. Math. Bull. 55 (2012), no. 1, 60–66. MR 2932984
- [8] by same author, *Transcendental solutions of a class of minimal functional equations*, Canad. Math. Bull. 56 (2013), no. 2, 283–291. MR 3043056
- [9] N. G. de Bruijn, *On Mahler’s partition problem*, Nederl. Akad. Wetensch., Proc. 51 (1948), 659–669 = Indagationes Math. 10, 210–220 (1948). MR 0025502 (10,16d)
- [10] Karl Dilcher and Kenneth B. Stolarsky, *Stern polynomials and double-limit continued fractions*, Acta Arith. 140 (2009), no. 2, 119–134. MR 2558448 (2010j:11020)
- [11] Philippe Dumas, *Récurrences mahlériennes, suites automatiques, études asymptotiques*, Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt, 1993, Thèse, Université de Bordeaux I, Talence, 1993. MR 1346304 (96g:11021)
- [12] Philippe Dumas and Philippe Flajolet, *Asymptotique des récurrences mahlériennes: le cas cyclotomique*, J. Théor. Nombres Bordeaux 8 (1996), no. 1, 1–30. MR 1399944 (97f:39029)
- [13] M. A. Evgrafov, *A new proof of Perron’s theorem*, Izvestiya Akad. Nauk SSSR. Ser. Mat. 17 (1953), 77–82. MR 0058109 (15,323d)
- [14] by same author, *The asymptotic behaviour of a solution of difference equations*, Dokl. Akad. Nauk SSSR 121 (1958), 26–29. MR 0106369 (21 \#5102)
- [15] G. Frobenius, *Über Matrizen aus positiven Elementen*, S.-B. Preuss. Akad. Wiss. (Berlin) (1908), 471–476.
- [16] by same author, *Über Matrizen aus positiven Elementen, II*, S.-B. Preuss. Akad. Wiss. (Berlin) (1909), 514–518.
- [17] by same author, *Über Matrizen aus nicht negativen Elementen*, S.-B. Preuss. Akad. Wiss. (Berlin) (1912), 456–477.
- [18] Kurt Mahler, *Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichungen*, Math. Ann. 101 (1929), no. 1, 342–366.
- [19] by same author, *Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen*, Math. Z. 32 (1930), no. 1, 545–585.
- [20] by same author, *Uber das Verschwinden von Potenzreihen mehrerer Veränderlichen in speziellen Punktfolgen*, Math. Ann. 103 (1930), no. 1, 573–587.
- [21] by same author, *On a special functional equation*, J. London Math. Soc. 15 (1940), 115–123. MR 0002921 (2,133e)
- [22] O. Perron, *Grundlagen für eine Theorie des Jacobischen Kettenbruchalgorithmus*, Math. Ann. 64 (1907), 1–76.
- [23] by same author, *Zur Theorie der Matrices*, Math. Ann. 64 (1907), 248–263.
- [24] E. T. Whittaker and G. N. Watson, *A course of modern analysis*, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 1996, An introduction to the general theory of infinite processes and of analytic functions; with an account of the principal transcendental functions, Reprint of the fourth (1927) edition. MR 1424469 (97k:01072)
