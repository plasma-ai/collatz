# Primes with restricted digits

James Maynard

## Abstract.

Let $a_{0}\in\{0,\dots,9\}$. We show there are infinitely many prime numbers which do not have the digit $a_{0}$ in their decimal expansion.

The proof is an application of the Hardy-Littlewood circle method to a binary problem, and rests on obtaining suitable ‘Type I’ and ‘Type II’ arithmetic information for use in Harman’s sieve to control the minor arcs. This is obtained by decorrelating Diophantine conditions which dictate when the Fourier transform of the primes is large from digital conditions which dictate when the Fourier transform of numbers with restricted digits is large. These estimates rely on a combination of the geometry of numbers, the large sieve and moment estimates obtained by comparison with a Markov process.

## 1. Introduction

Let $a_{0}\in\{0,\dots,9\}$ and let

$$\mathcal{A}_{1}=\Bigl\{\sum_{0\leq i\leq k}n_{i}10^{i}:n_{i}\in\{0,\dots,9\}\backslash\{a_{0}\},\,k\geq 0\Bigr\}$$

be the set of numbers which have no digit equal to $a_{0}$ in their decimal expansion. The number of elements of $\mathcal{A}_{1}$ which are less than $x$ is $O(x^{1-c})$, where $c=\log{(10/9)}/\log{10}\approx 0.046>0$. In particular, $\mathcal{A}_{1}$ is a sparse subset of the natural numbers. A set being sparse in this way presents several analytic difficulties if one tries to answer arithmetic questions such as whether the set contains infinitely many primes. Typically we can only show that sparse sets contain infinitely many primes when the set in question possesses some additional multiplicative structure.

The set $\mathcal{A}_{1}$ has unusually nice structure in that its Fourier transform has a convenient explicit analytic description, and is often unusually small in size. There has been much previous work [1, 2, 4, 5, 6, 11, 13] studying $\mathcal{A}_{1}$ and related sets by exploiting this Fourier structure. In particular the work of Dartyge and Mauduit [7, 8] shows the existence of infinitely many integers in $\mathcal{A}_{1}$ with at most $2$ prime factors, this result relying on the fact that $\mathcal{A}_{1}$ is well-distributed in arithmetic progressions [7, 12, 16]. We also mention the related work of Mauduit and Rivat [17] who showed the sum of digits of primes is well-distributed, and the work of Bourgain [3] which showed the existence of primes in the sparse set created by prescribing a positive proportion of the binary digits.

We show that there are infinitely many primes in $\mathcal{A}_{1}$. Our proof is based on a combination of the circle method, Harman’s sieve, the method of bilinear sums, the large sieve, the geometry of numbers and a comparison with a Markov process. In particular, we make key use of the Fourier structure of $\mathcal{A}_{1}$, in the same spirit as the aforementioned works. Somewhat surprisingly, the Fourier structure allows us to successfully apply the circle method to a binary problem.

**Theorem 1.1.** Let $X\geq 4$ and $\mathcal{A}=\{\sum_{0\leq i\leq k}n_{i}10^{i}<X:\,n_{i}\in\{0,\dots,9\}\backslash\{a_{0}\},\,k\geq 0\}$ be the set of numbers less than $X$ with no digit in their decimal expansion equal to $a_{0}$. Then we have

$$\#\{p\in\mathcal{A}\}\asymp\frac{\#\mathcal{A}}{\log{X}}\asymp\frac{X^{\log{9}/\log{10}}}{\log{X}}.$$

Here, and throughout the paper, $f\asymp g$ means that there are absolute constants $c_{1},c_{2}>0$ such that $c_{1}f<g<c_{2}f$.

Thus there are infinitely many primes with no digit $a_{0}$ when written in base $10$. Since $\#\mathcal{A}/X^{\log{9}/\log{10}}$ oscillates as $X\rightarrow\infty$, we cannot expect an asymptotic formula of the form $(c+o(1))X^{\log{9}/\log{10}}/\log{X}$. Nonetheless, we expect that

$$\#\{p\in\mathcal{A}\}=(\kappa_{\mathcal{A}}+o(1))\frac{\#\mathcal{A}}{\log{X}},$$

where

$$\kappa_{\mathcal{A}}=\begin{cases}\frac{10(\phi(10)-1)}{9\phi(10)},&\text{if $(10,a_{0})=1$,}\\
\frac{10}{9},&\text{otherwise.}\\
\end{cases} \tag{1.1}$$

Indeed, there are $(\phi(10)\kappa_{\mathcal{A}}/10+o(1))\#\mathcal{A}$ elements of $\mathcal{A}$ which are coprime to 10, and $(1+o(1))X/\log{X}$ primes less than $X$ which are coprime to 10, and $(\phi(10)/10+o(1))X$ integers less than $X$ coprime to 10. Thus if the properties ‘being in $\mathcal{A}$’ and ‘being prime’ where independent for integers $n<X$ coprime to 10, we would expect $(\kappa_{\mathcal{A}}+o(1))\#\mathcal{A}/\log{X}$ primes in $\mathcal{A}$. Theorem 1.1 shows this heuristic guess is within a constant factor of the truth, and we would be able to establish such an asymptotic formula if we had stronger ‘Type II’ information.

One can consider the same problem in bases other than 10, and with more than one excluded digit. The set of numbers less than $X$ missing $s$ digits in base $q$ has $\asymp X^{c}$ elements, where $c=\log(q-s)/\log{q}$. For fixed $s$, the density becomes larger as $q$ increases, and so the problem becomes easier. Our methods are not powerful enough to show the existence of infinitely many primes with two digits not appearing in their decimal expansion, but they can show that there are infinitely many primes with $s$ digits excluded in base $q$ provided $q$ is large enough in terms of $s$. Moreover, if the set of excluded digits possesses some additional structure this can apply to very thin sets formed in this way.

**Theorem 1.2.** Let $q$ be sufficiently large, and let $X\geq q$.

For any choice of $\mathcal{B}\subseteq\{0,\dots,q-1\}$ with $\#\mathcal{B}=s\leq q^{23/80}$, let

$$\mathcal{A}^{\prime}=\Bigl\{\sum_{0\leq i\leq k}n_{i}q^{i}<X:\,n_{i}\in\{0,\dots,q-1\}\backslash\mathcal{B},\,k\geq 0\Bigr\}$$

be the set of integers less than $X$ with no digit in base q in the set $\mathcal{B}$. Then we have

$$\#\{p\in\mathcal{A}^{\prime}\}\asymp\frac{X^{\log(q-s)/\log{q}}}{\log{X}}.$$

In the special case when $\mathcal{B}=\{0,\dots,s-1\}$ or $\mathcal{B}=\{q-s,\dots,q-1\}$, this holds in the wider range $0\leq s\leq q-q^{57/80}$.

The final case of Theorem 1.2 when $\mathcal{B}=\{0,\dots,s-1\}$ and $s\approx q-q^{57/80}$ shows the existence many primes in a set of integers $\mathcal{A}^{\prime}$ with $\#\mathcal{A}^{\prime}\approx X^{57/80}=X^{0.7125}$, a rather thin set. The exponent here can be improved slightly with more effort.

The estimates in Theorem 1.2 can be improved to asymptotic formulae if we restrict $s$ slightly further. For general $\mathcal{B}$ with $s=\#\mathcal{B}\leq q^{1/4-\delta}$ and any $q$ sufficiently large in terms of $\delta>0$ we obtain

$$\#\{p\in\mathcal{A}^{\prime}\}=(\kappa_{\mathcal{B}}+o(1))\frac{\#\mathcal{A}}{\log{X}},$$

where, if $\mathcal{B}$ contains exactly $t$ elements coprime to $q$, we have

$$\kappa_{\mathcal{B}}=\frac{q(\phi(q)-t)}{\phi(q)(q-s)}.$$

In the case of just one excluded digit, we can obtain this asymptotic formula for $q\geq 12$. In the case of $\mathcal{B}=\{0,\dots,s-1\}$, we obtain the above asymptotic formula provided $s\leq q-q^{3/4+\delta}$.

We expect several of the techniques introduced in this paper might be useful more generally in other digit-related questions about arithmetic sequences. Our general approach to counting primes in $\mathcal{A}$ and our analysis of the minor arc contribution might also be of independent interest, with potential application to other questions on primes involving sets whose Fourier transform is unrelated to Diophantine properties of the argument.

## 2. Outline

Our argument is fundamentally based on an application of the circle method. Clearly for the purposes of Theorem 1.1 we can restrict $X$ to a power of 10 for convenience. The number of primes in $\mathcal{A}$ is the number of solutions of the binary equation $p-a=0$ over primes $p$ and integers $a\in\mathcal{A}$, and so is given by

$$\#\{p\in\mathcal{A}\}=\frac{1}{X}\sum_{0\leq a<X}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathbb{P}}\Bigl(\frac{-a}{X}\Bigr),$$

where

$$\begin{aligned}S_{\mathcal{A}}(\theta)&=\sum_{a\in\mathcal{A}}e(a\theta),\\ S_{\mathbb{P}}(\theta)&=\sum_{p<X}e(p\theta).\end{aligned}$$

We then separate the contribution from the $a$ in the ‘major arcs’ which give our expected main term for $\#\{p\in\mathcal{A}\}$, and the $a$ in the ‘minor arcs’ which we bound for an error term.

The reader might be (justifiably) somewhat surprised by this, since it is well known that the circle method typically cannot be applied to binary problems. Indeed, one cannot generally hope for bounds better than ‘square-root cancellation’

$$\begin{aligned}S_{\mathbb{P}}(\theta)\ll X^{1/2},\\ S_{\mathcal{A}}(\theta)\ll\#\mathcal{A}^{1/2},\end{aligned}$$

for ‘generic’ $\theta\in[0,1]$. Thus if one cannot exploit cancellation amongst the different terms in the minor arcs, we would expect that the $\gg X$ different ‘generic’ $a$ in the sum above would contribute an error term which we can only bound as $O(X^{1/2}\#\mathcal{A}^{1/2})$, and this would dominate the expected main term.

It turns out that the Fourier transform $S_{\mathcal{A}}(\theta)$ has some somewhat remarkable features which cause it to typically have better than square-root cancellation. (A closely related phenomenon is present and crucial in the work of Mauduit and Rivat [17] and Bourgain [3].) Indeed, we establish the $\ell^{1}$ bound

$$\sum_{0\leq a<X}\Bigl|S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)\Bigr|\ll\#\mathcal{A}\,X^{0.36}. \tag{2.1}$$

which shows that for ‘generic’ $a$ we have $S_{\mathcal{A}}(a/X)\ll\#\mathcal{A}/X^{0.64}\ll X^{0.32}$. This gives us a (small) amount of room for a possible successful application of the circle method , since now we might hope the ‘generic’ $a$ would contribute a total $O(X^{0.82})$ if the bound $S_{\mathbb{P}}(a/X)\ll X^{1/2+\epsilon}$ held for all $a$ in the minor arcs, and this $O(X^{0.82})$ error term is now smaller than the expected main term of size $\#\mathcal{A}^{1+o(1)}$.

We actually get good asymptotic control over all moments (including fractional ones) of $S_{\mathcal{A}}(a/X)$ rather than just the first. By making a suitable approximation to $S_{\mathcal{A}}(\theta)$, we can re-interpret moments of this approximation as the average probability of restricted paths in a Markov process, and obtain asymptotic estimates via a finite eigenvalue computation.

By combining an $\ell^{2}$ bound for $S_{\mathbb{P}}(a/X)$ with an $\ell^{1.526}$ bound for $S_{\mathcal{A}}(a/X)$, we are able to show that it is indeed the case that ‘generic’ $a<X$ make a negligible contribution, and that we may restrict ourselves to $a\in\mathcal{E}$, some set of size $O(X^{0.36})$.

We expect that $S_{\mathbb{P}}(\theta)$ is large only when $\theta$ is close to a rational with small denominator, and $S_{\mathcal{A}}(\theta)$ is large when $\theta$ has a decimal expansion containing many 0’s or 9’s. Thus we expect the product to be large only when both of these conditions hold, which is essentially when $\theta$ is well approximated by a rational whose denominator is a small power of 10.

By obtaining suitable estimates for $\mathcal{A}$ in arithmetic progressions via the large sieve, one can verify that amongst all $a$ in the major arcs $\mathcal{M}$ where $a/X$ is well-approximated by a rational of small denominator we obtain our expected main term, and this comes from when $a/X$ is well-approximated by a rational with denominator 10.

Thus we are left to show when $a\in\mathcal{E}$ and $a/X$ is not close to a rational with small denominator, the product $S_{\mathcal{A}}(a/X)S_{\mathbb{P}}(-a/X)$ is small on average. By using an expansion of the indicator function of the primes as a sum of bilinear terms (similar to Vaughan’s identity), we are led to bound expressions such as

$$\sum_{a_{1},a_{2}\in\mathcal{E}\backslash\mathcal{M}}\Bigl|S_{\mathcal{A}}\Bigl(\frac{a_{1}}{X}\Bigr)S_{\mathcal{A}}\Bigl(\frac{a_{1}}{X}\Bigr)\Bigr|\sum_{n_{1},n_{2}\leq N}\min\Bigl(\frac{X}{N},\Bigl\|\frac{a_{1}n_{1}-a_{2}n_{2}}{X}\Bigr\|^{-1}\Bigr), \tag{2.2}$$

which is a weighted and averaged form of the typical expressions one encounters when obtaining a $\ell^{\infty}$ bound for exponential sums over primes. Here $\|\cdot\|$ is the distance to the nearest integer.

The double sum over $n_{1},n_{2}$ in (2.2) is of size $O(N^{2})$ for ‘typical’ pairs $(a_{1},a_{2})$, and if it is noticeably larger than this then $a_{1}$ and $a_{2}$ must share some Diophantine structure. We find that the pair $(a_{1},a_{2})$ must lie close to the projection from $\mathbb{Z}^{3}$ to $\mathbb{Z}^{2}$ of some low height plane or low height line if this quantity is large, where the arithmetic height of the line or plane is bounded in terms of the size of the double sum. (For example, the diagonal terms $a_{1}=a_{2}$ give a large contribution and lie on a low height line, and $a_{1},a_{2}$ which are both small give a large contribution and lie in a low height plane.)

This restricts the number and nature of pairs $(a_{1},a_{2})$ which can give a large contribution. Since we expect the size of $S_{\mathcal{A}}(a_{1}/X)S_{\mathcal{A}}(a_{2}/X)$ to be determined by digital rather than Diophantine conditions on $a_{1},a_{2}$, we expect to have a smaller total contribution when restricted to these sets. By using the explicit description of such pairs $(a_{1},a_{2})$ we succeed in obtaining such a superior bound on the sum over these pairs. It is vital here that we are restricted to $a_{1},a_{2}$ lying in the small set $\mathcal{E}$ (for points on a line) and outside of the set $\mathcal{M}$ of major arcs (for points in a lattice).

This ultimately allows us to get suitable bounds for (2.2) provided $N\in[X^{0.36},X^{0.425}]$. If this ‘Type II range’ were larger, we would be able to express the indicator function of the primes as a combination of such bilinear expressions and easily controlled terms. We would then obtain an asymptotic estimate for $\#\{p\in\mathcal{A}\}$. Unfortunately our range is not large enough to do this. Instead we work with a minorant for the indicator function of the primes throughout our argument, which is chosen such that it is essentially a combination of bilinear expressions which do fall into this range. It is this feature which means we obtain a lower bound rather than an asymptotic estimate for the number of primes in $\mathcal{A}$.

Such a minorant is constructed via Harman’s sieve, and, since it is essentially a combination of Type II terms and easily handled terms, we can obtain an asymptotic formula for elements of $\mathcal{A}$ weighed by it. This gives a lower bound

$$\#\{p\in\mathcal{A}\}\geq(c+o(1))\frac{\#\mathcal{A}}{\log{X}}$$

for some constant $c$. We use numerical integration to verify that we (just) have $c>0$, and so we obtain our asymptotic lower bound for $\#\{p\in\mathcal{A}\}$. The upper bound is a simple sieve estimate.

**Remark.** For the method used to prove Theorem 1.1, strong assumptions such as the Generalized Riemann Hypothesis appear to be only of limited benefit. In particular, even under GRH one only gets pointwise bounds of the strength $S_{\mathbb{P}}(\theta)\ll X^{3/4+o(1)}$ for ‘generic’ $\theta$, which is not strong enough to give a non-trivial minor arc bound on its own. The assumption of GRH and the above pointwise bound is sufficient to deal with the entire minor arc contribution in the regime where we obtain asymptotic formulae (i.e. when the base is sufficiently large).

## 3. Notation

We use the asymptotic notation $\ll,\gg$, $O(\cdot)$, $o(\cdot)$ throughout, denoting a dependence of the implied constant on a parameter $t$ by a subscript. As mentioned earlier, we use $f\asymp g$ to denote that both $f\ll g$ and $g\ll f$ hold. Throughout the paper $\epsilon$ will denote a single fixed positive constant which is sufficiently small; $\epsilon=10^{-100}$ would probably suffice. In particular, any implied constants may depend on $\epsilon$. We will assume that $X$ is always a suitably large integral power of 10 throughout. We will exclusively use the letter $p$ to denote a prime number, without always making this restriction explicit.

We will use the nonstandard notation that $n\sim X$ to mean that $n$ lies in the interval $(X/10,X]$ throughout the paper.

Several variables will be assumed to be non-negative integers, without directly specifying this. Thus sums such as $\sum_{n<X}$ will be assumed to be over integers $n$ with $0\leq n<X$, for example. The usage should be clear from the context.

It will be convenient to normalize the Fourier transform of $\mathcal{A}$, and to be able to view it at different scales. With this in mind, we define

$$F_{Y}(\theta)=Y^{-\log{9}/\log{10}}\Bigl|\sum_{n<Y}\mathbf{1}_{\mathcal{A}_{1}}(n)e(n\theta)\Bigr|. \tag{3.1}$$

Whenever we encounter the function $F_{Y}$ we assume that $Y$ is a positive integral power of 10. (Or that they are powers of $q$ in Section 16.) We use $\|\cdot\|$ to denote the distance to the nearest integer, and $\|\cdot\|_{2}$ to denote the standard Euclidean norm. We use $\mathbf{1}_{\mathcal{A}_{1}}$ for the indicator function of the set $\mathcal{A}_{1}$ of integers with restricted digits. Here $e(x)=e^{2\pi ix}$ is the complex exponential function.

We need to make use of various numerical estimates throughout the paper, some of which succeed only by a small margin. We have endeavored to avoid too many explicit calculations and we encourage the reader to not pay too much attention to the numerical constants appearing on a first reading.

## 4. Structure of the paper

In Section 6, we use a sieve decomposition to reduce the proof of Theorem 1.1 to the proof of Proposition 6.1 and Proposition 6.2, which are asymptotic estimates for particular types of terms arising from sieve decompositions. These propositions are established in Section 7.

In Section 7, we use sieve theory to reduce the proof of Proposition 6.1 and Proposition 6.2 to the proof of Proposition 7.1 and Proposition 7.2, which are our ‘Type I’ and ‘Type II’ estimates. These will be established in Section 8 and Section 9 respectively.

In Section 8 we use a large sieve argument to reduce the proof of our Type I estimate Proposition 7.1 to that of Lemma 8.1 and Lemma 8.2, which are Fourier $\ell^{\infty}$ and $\ell^{1}$ bounds. These will be established in Section 10.

In Section 9 we use the circle method and geometric decompositions to reduce the proof of our Type II estimate Proposition 7.2 to that of Proposition 9.1, Proposition 9.2 and Proposition 9.3, which are our estimates for the ‘major arcs’, the ‘generic minor arcs’ and the ‘exceptional minor arcs’. These will be established in Sections 11, 12 and 13 respectively.

In Section 10 we establish various Fourier estimates. In particular we establish Lemma 8.1 and Lemma 8.2, as well as several auxiliary lemmas which will be used in later sections.

In Section 11 use results on primes in arithmetic progressions to establish our major arc estimate Proposition 9.1, making use of the estimates of Section 10.

In Section 12 we use Fourier moment bounds from Section 10 to establish our generic minor arc estimate Proposition 9.2.

In Section 13 we use the geometry of numbers to reduce the proof of the exceptional minor arc estimate Proposition 9.3 to the proof of Proposition 13.3 and Proposition 13.4, which are estimates from frequencies constrained to lie in low height lattices or low height lines. These will be established in Section 14 and Section 15.

In Section 14 we establish our estimate for low height lattices Proposition 13.3, using the estimates of Section 10.

In Section 15 we establish our estimate for low height lines Proposition 13.4 , using the geometric counting estimates and the results of Section 10. This completes the proof of Theorem 1.1.

In Section 16, we sketch the modifications in the argument required to establish Theorem 1.2.

In particular, the dependency graph between the main statements in the proof of Theorem 1.1 is as follows:

## 5. Basic estimates

We will make frequent use of some well-known facts in analytic number theory without extra comment. In particular, we make use of the Prime Number Theorem in short intervals and arithmetic progressions with error term (see [10, Chapter 22], for example). This states that for any $A>0$ we have

$$\sum_{\begin{subarray}{c}Y\leq n\leq Y+\Delta Y\\
n\equiv a\pmod{q}\end{subarray}}\Lambda(n)=\frac{\Delta Y}{\phi(q)}+O_{A}\Bigl(\frac{Y}{(\log{Y})^{A}}\Bigr) \tag{5.1}$$

provided $\Delta\geq(\log{Y})^{-A}$ and $q\leq(\log{Y})^{A}$ and $\gcd(a,q)=1$.

We recall the following sieve estimate (see, for example, [18, Theorem 7.11]): For $u>1+1/(\log{Y})^{1/2}$

$$\#\{n<Y:\,p|n\Rightarrow p\geq Y^{1/u}\}=(\omega(u)+o_{u}(1))\frac{uY}{\log{Y}}, \tag{5.2}$$

where $\omega(u)$ is the Buchstab function defined by the delay-differential equation

$$\begin{aligned}\qquad\omega(u)&=1/u,&&1\leq u\leq 2,\qquad\\ \omega^{\prime}(u)&=\omega(u-1)-\omega(u),&&u>2.\end{aligned}$$

We recall some results from the geometry of numbers and Minkowski’s theory of successive minima (see, for example, [9, Page 110]). A lattice in $\mathbb{R}^{k}$ is a discrete subgroup of the additive group $\mathbb{R}^{k}$. For any lattice $\Lambda$ there is a Minkowski-reduced basis $\{\mathbf{v}_{1},\dots,\mathbf{v}_{r}\}$ of linearly independent vectors in $\mathbb{R}^{k}$ such that

$$\Lambda=\mathbf{v}_{1}\mathbb{Z}+\dots+\mathbf{v}_{r}\mathbb{Z},$$

and for any $x_{1},\dots,x_{r}\in\mathbb{R}$ we have

$$\|x_{1}\mathbf{v}_{1}+\dots+x_{r}\mathbf{v}_{r}\|_{2}\asymp\sum_{i=1}^{r}\|x_{i}\mathbf{v}_{i}\|_{2},$$

and with $\|\mathbf{v}_{1}\|_{2}\cdots\|\mathbf{v}_{r}\|_{2}\asymp\det(\Lambda)$, where these implied constants depend only on the ambient dimension $k$. Here $\det(\Lambda)$ is the $r$-dimensional volume of the fundamental parallelepiped, given by

$$\Bigl\{\sum_{i=1}^{r}x_{i}\mathbf{v}_{i}:\,x_{1},\dots,x_{r}\in[0,1]\Bigr\}.$$

We say $r$ is the rank of the lattice. We see the properties of the Minkowski-reduced basis above indicate that each generating vector $\mathbf{v}_{i}$ has a positive proportion of its length in a direction orthogonal to all the other basis vectors.

## 6. Sieve Decomposition and proof of Theorem 1.1

First, we prove Theorem 1.1 assuming two key propositions, given below. This reduces the problem to establishing Proposition 6.1 and Proposition 6.2 which we do over the remaining sections.

As remarked in Section 2, it suffices to consider $X$ as a power of 10. If $X=10^{k}$ we will think of all elements of $\mathcal{A}$ as having $k$ digits, none of which is equal to $a_{0}$. This is equivalent to slightly changing the definition of $\mathcal{A}$ in the case when $a_{0}=0$ (since it restricts $\mathcal{A}$ to $(X/10,X]$), but by considering $X$, $X/10$, $X/100$, $\dots$ we see that we can easily recover Theorem 1.1 for the original set $\mathcal{A}$ from this situation.

We will make a decomposition of $\#\{p\in\mathcal{A}{}\}$ into various terms following Harman’s sieve (see [15] for more details). Each of these terms can then be asymptotically estimated by Proposition 6.1 or Proposition 6.2 (given below), or can be trivially bounded below by 0. To keep track of the terms in this decomposition we apply the same decomposition to the set

$$\mathcal{B}=\{0\leq n<X\}$$

by considering a weighted sequence $w_{n}$.

Let $w_{n}$ be weights supported on non-negative integers $n<X$ given by

$$w_{n}=\mathbf{1}_{\mathcal{A}{}}(n)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}=\mathbf{1}_{\mathcal{A}{}}(n)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{X}\geq-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{X}. \tag{6.1}$$

(We recall that $\mathbf{1}_{\mathcal{A}}$ is the indicator function of $\mathcal{A}$, and $\kappa_{\mathcal{A}}$ is the constant given by (1.1).) For a set $\mathcal{C}$ we define

$$\begin{aligned}\mathcal{C}_{d}&=\{c:\,cd\in\mathcal{C}\},\\ S(\mathcal{C},z)&=\#\{c\in\mathcal{C}:\,p|c\Rightarrow p>z\}.\end{aligned}$$

Given an integer $d>0$ and a real number $z>0$, let

$$S_{d}(z)=\sum_{\begin{subarray}{c}n<X/d\\
p|n\Rightarrow p>z\end{subarray}}w_{nd}=S(\mathcal{A}{}_{d},z)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{X}S(\mathcal{B}{}_{d},z). \tag{6.2}$$

We expect that $S_{d}(z)$ is typically small for a wide range of $d$ and $z$. The following two propositions show that this is the case for certain $d,z$.

**Proposition 6.1 (Sieve asymptotic terms).** Fix an integer $\ell\geq 0$. Let $\theta_{1}=9/25+2\epsilon$ and $\theta_{2}=17/40-2\epsilon$. Let $\mathcal{L}$ be a set of $O(1)$ affine linear functions $L:\mathbb{R}^{\ell}\rightarrow\mathbb{R}$. Then we have

$$\sum_{\begin{subarray}{c}X^{\theta_{2}-\theta_{1}}\leq p_{1}\leq\dots\leq p_{\ell}\\
p_{1}\cdots p_{\ell}\leq X^{1-\theta_{1}}\end{subarray}}^{*}S_{p_{1}\cdots p_{\ell}}(X^{\theta_{2}-\theta_{1}})=o_{\mathcal{L}}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr),$$

where $\sum^{*}$ indicates the summation is restricted by the conditions

$$L\Bigl(\frac{\log{p}_{1}}{\log{X}},\,\dots\,,\,\frac{\log{p_{\ell}}}{\log{X}}\Bigr)\geq 0$$

for all $L\in\mathcal{L}$.

Proposition 6.1 includes the case $\ell=0$, where we interpret the statement as

$$S_{1}(X^{\theta_{2}-\theta_{1}})=o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr). \tag{6.3}$$

**Proposition 6.2 (Type II terms).** Fix an integer $\ell\geq 1$. Let $\theta_{1},\theta_{2},\mathcal{L}$ be as in Proposition 6.1, and let $\mathcal{I}\subseteq\{1,\dots,\ell\}$ and $j\in\{1,\dots,\ell\}$. Then we have

$$\sum_{\begin{subarray}{c}X^{\theta_{2}-\theta_{1}}\leq p_{1}\leq\dots\leq p_{\ell}\\
X^{\theta_{1}}\leq\prod_{i\in\mathcal{I}}p_{i}\leq X^{\theta_{2}}\\
p_{1}\cdots p_{\ell}\leq X/p_{j}\end{subarray}}^{*}S_{p_{1}\cdots p_{\ell}}(p_{j})=o_{\mathcal{L}}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr),$$

and

$$\sum_{\begin{subarray}{c}X^{\theta_{2}-\theta_{1}}\leq p_{1}\leq\dots\leq p_{\ell}\\
X^{1-\theta_{2}}\leq\prod_{i\in\mathcal{I}}p_{j}\leq X^{1-\theta_{1}}\\
p_{1}\cdots p_{\ell}\leq X/p_{j}\end{subarray}}^{*}S_{p_{1}\cdots p_{\ell}}(p_{j})=o_{\mathcal{L}}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr),$$

where $\sum^{*}$ indicates the same restriction of summation to $L\geq 0$ for all $L\in\mathcal{L}$ as in Proposition 6.1.

We note that by inclusion-exclusion the same result holds if some of the inequalities $L\geq 0$ are replaced by the strict inequality $L>0$.

*Proof of Theorem 1.1 assuming Proposition 6.1 and Proposition 6.2.* Let $\theta_{1}=9/25+2\epsilon$ and $\theta_{2}=17/40-2\epsilon$ as in Proposition 6.1.

We first consider the upper bound for Theorem 1.1, which is essentially a standard sieve upper bound. Since $\theta_{2}-\theta_{1}<1/2$, we have

$$\#\{p\in\mathcal{A}{}\}=S(\mathcal{A}{},X^{1/2})+O(X^{1/2})\leq S(\mathcal{A}{},X^{\theta_{2}-\theta_{1}})+O(X^{1/2}).$$

Thus, using (6.3) and the fact (5.2) that there are $O(X/\log{X})$ integers in $[0,X]$ with no prime factors smaller than $X^{\theta_{2}-\theta_{1}}$, we have

$$\begin{aligned}\#\{p\in\mathcal{A}{}\}&\leq S(\mathcal{A}{},X^{\theta_{2}-\theta_{1}})+O(X^{1/2})\\ &=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{X}S(\mathcal{B}{},X^{\theta_{2}-\theta_{1}})+S_{1}(X^{\theta_{2}-\theta_{1}})+O(X^{1/2})\\ &=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{X}\#\{n<X:\,p|n\Rightarrow p>X^{\theta_{2}-\theta_{1}}\}+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)\\ &\ll\frac{\#\mathcal{A}{}}{\log{X}}.\end{aligned}$$

Thus it suffices to establish the lower bound.

To simplify notation, we let $z_{1}\leq z_{2}\leq z_{3}\leq z_{4}\leq z_{5}\leq z_{6}$ be given by

$$\begin{aligned}&z_{1}=X^{\theta_{2}-\theta_{1}},&&z_{2}=X^{\theta_{1}},&&z_{3}=X^{\theta_{2}},\\ &z_{4}=X^{1/2},&&z_{5}=X^{1-\theta_{2}},&&z_{6}=X^{1-\theta_{1}}.\end{aligned}$$

We have

$$\#\{p\in\mathcal{A}{}\}=\#\{p\in\mathcal{A}{}:\,p>X^{1/2}\}+O(X^{1/2})=S_{1}(z_{4})+(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}.$$

Thus we wish to bound $S_{1}(z_{4})$ from below. By Buchstab’s identity (i.e. inclusion-exclusion on the least prime factor) we have

$$S_{1}(z_{4})=S_{1}(z_{1})-\sum_{z_{1}<p\leq z_{4}}S_{p}(p).$$

The term $S_{1}(z_{1})$ is $o(\#\mathcal{A}{}/\log{X})$ by (6.3) from Proposition 6.1. We split the sum over $p$ into ranges $(z_{i},z_{i+1}]$, and see that all the terms with $p\in(z_{2},z_{3}]$ are also negligible by Proposition 6.2. This gives

$$S_{1}(z_{4})=-\sum_{z_{1}<p\leq z_{2}}S_{p}(p)-\sum_{z_{3}<p\leq z_{4}}S_{p}(p)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr).$$

We wish to replace $S_{p}(p)$ by $S_{p}(\min(p,(X/p)^{1/2}))$. We note that these are the same when $p\leq X^{1/3}$, but if $p>X^{1/3}$ then there are additional terms in $S_{p}((X/p)^{1/2})$ from primes in the interval $((X/p)^{1/2},p]$. For $\delta=1/(\log{X})^{1/2}$, by the prime number theorem and Proposition 6.1, we have

$$\begin{align*}0&\leq\sum_{p<X^{1/2}}\Bigl(S(\mathcal{A}{}_{p},\min(p,(X/p)^{1/2}))-S(\mathcal{A}{}_{p},p)\Bigr)\\ &\leq\sum_{p<X^{1/2-\delta}}\sum_{\begin{subarray}{c}(X/p)^{1/2}<q\leq p\\
qp\in\mathcal{A}{}\end{subarray}}1+\sum_{X^{1/2-\delta}\leq p\leq X^{1/2}}S(\mathcal{A}{}_{p},z_{1})\\ &\ll\sum_{\begin{subarray}{c}a\in\mathcal{A}{}\\
a<X^{1-\delta}\end{subarray}}1+\frac{\#\mathcal{A}{}}{\log{X}}\sum_{X^{1/2-\delta}\leq p<X^{1/2}}\frac{1}{p}\\ &=o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr). \tag{6.4}\end{align*}$$

Here, and throughout this section, $q$ is restricted to being a prime number. Similarly, we get corresponding bounds for $S(\mathcal{B}{}_{p},\min(p,(X/p)^{1/2}))$, and so we can replace $S_{p}(p)$ with $S_{p}(\min(p,(X/p)^{1/2}))$ at the cost of a small error.

Using this, and applying Buchstab’s identity again, we have

$$\begin{aligned}S_{1}(z_{4})&=-\sum_{z_{1}<p\leq z_{2}}S_{p}(\min(p,(X/p)^{1/2}))-\sum_{z_{3}<p\leq z_{4}}S_{p}(\min(p,(X/p)^{1/2}))+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)\\ &=-\sum_{z_{1}<p\leq z_{2}}S_{p}(z_{1})-\sum_{z_{3}<p\leq z_{4}}S_{p}(z_{1})+\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\end{subarray}}S_{pq}(q)\\ &\qquad+\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\end{subarray}}S_{pq}(q)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr).\end{aligned}$$

The first two terms above are asymptotically negligible by Proposition 6.1, and so this simplifies to

$$S_{1}(z_{4}) =\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\end{subarray}}S_{pq}(q)+\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\end{subarray}}S_{pq}(q)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr). \tag{6.5}$$

We perform further decompositions to the remaining terms in (6.5). We first concentrate on the first term on the right hand. Splitting the ranges of $pq$ into intervals, and recalling those with a $pq$ in the interval $[z_{2},z_{3}]$ or $[z_{5},z_{6}]$ make a negligible contribution by Proposition 6.2, we obtain

$$\begin{align*}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\end{subarray}}S_{pq}(q)&=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{6}<pq\end{subarray}}S_{pq}(q)+\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{3}\leq pq<z_{5}\end{subarray}}S_{pq}(q)\\ &\qquad+\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{1}\leq pq<z_{2}\end{subarray}}S_{pq}(q)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr). \tag{6.6}\end{align*}$$

Here we have dropped the condition $q\leq(X/p)^{1/2}$ in the final sum, since this is implied by $q\leq p$ and $pq\leq z_{2}$. On recalling the definition (6.1) of $w_{n}$, we can lower bound the first term of (6.6) by dropping the non-negative contribution from the set $\mathcal{A}{}$ via $w_{n}\geq-\kappa_{\mathcal{A}}\#\mathcal{A}{}/X$. By partial summation, and using the estimate (5.2), this gives

$$\begin{align*}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{6}<pq\end{subarray}}S_{pq}(q)&\geq\frac{-\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{6}<pq\end{subarray}}S(\mathcal{B}_{pq},q)\\ &\geq\frac{-\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{6}<pq\end{subarray}}\sum_{\begin{subarray}{c}n<X/pq\\
P^{-}(n)>q\end{subarray}}1\\ &\geq-(\kappa_{\mathcal{A}}+o(1))\#\mathcal{A}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{6}<pq\end{subarray}}\frac{\omega\Bigl(\frac{\log{X/pq}}{\log{q}}\Bigr)}{pq\log{q}}+o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iint\limits_{\begin{subarray}{c}\theta_{2}-\theta_{1}<v<u<\theta_{1}\\
v<(1-u)/2\\
1-\theta_{1}<u+v\end{subarray}}\omega\Bigl(\frac{1-u-v}{v}\Bigr)\frac{dudv}{uv^{2}}. \tag{6.7}\end{align*}$$

Here $\omega(u)$ is Buchstab’s function, and $P^{-}(n)$ denotes the least prime factor of $n$.

We perform further decompositions to the second term of (6.6), first splitting according to the size of $q^{2}p$ compared with $z_{6}$.

$$\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q\leq(X/p)^{1/2}\\
z_{3}\leq pq<z_{5}\end{subarray}}S_{pq}(q)=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
q^{2}p<z_{6}\end{subarray}}S_{pq}(q)+\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\end{subarray}}S_{pq}(q). \tag{6.8}$$

For the second term of (6.8) when $q^{2}p$ is large, we first separate the contribution from products of three primes. By an essentially identical argument to when we replaced $S_{p}(p)$ by $S_{p}(\min(p,(X/p)^{1/2}))$ in (6.4), we may replace $S_{pq}(q)$ by $S_{pq}(\min(q,(X/pq)^{1/2}))$ at the cost of a negligible error term (since $pq<z_{6}$). By Buchstab’s identity we have (with $r$ restricted to being prime)

$$\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\end{subarray}}S_{pq}(\min(q,(X/pq)^{1/2}))=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\end{subarray}}S_{pq}((X/pq)^{1/2})+\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\\
q<r\leq(X/pq)^{1/2}\\
\end{subarray}}S_{pqr}(r).$$

The first term above is counting products of exactly three primes, and for these terms we drop the contribution from $\mathcal{A}{}$ for a lower bound. By partial summation and the prime number theorem, this gives

$$\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\end{subarray}}S_{pq}((X/pq)^{1/2})\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iint\limits_{\begin{subarray}{c}\theta_{2}-\theta_{1}<v<u<\theta_{1}\\
\theta_{2}<u+v<1-\theta_{2}\\
1-\theta_{1}<2v+u<1\end{subarray}}\frac{dudv}{uv(1-u-v)}. \tag{6.9}$$

For the terms not coming from products of 3 primes, we split our summation according to the size of $qr$, noting that this is negligible if $qr\in[z_{2},z_{3}]$ by Proposition 6.2. For the terms with $qr\notin[z_{2},z_{3}]$ we just take the trivial lower bound. Thus

$$\begin{align*}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\\
q<r\leq(X/pq)^{1/2}\end{subarray}}S_{pqr}(r)&=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\\
q<r\leq(X/pq)^{1/2}\\
qr<z_{2}\end{subarray}}S_{pqr}(r)+\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{3}\leq pq<z_{5}\\
z_{6}\leq q^{2}p\leq X\\
q<r\leq(X/pq)^{1/2}\\
qr>z_{3}\end{subarray}}S_{pqr}(r)\\ &\qquad+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iiint\limits_{(u,v,w)\in\mathcal{R}_{1}}\omega\Bigl(\frac{1-u-v-w}{w}\Bigr)\frac{dudvdw}{uvw^{2}} \tag{6.10}\\ &-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iiint\limits_{(u,v,w)\in\mathcal{R}_{2}}\omega\Bigl(\frac{1-u-v-w}{w}\Bigr)\frac{dudvdw}{uvw^{2}}, \tag{6.11}\end{align*}$$

where $\mathcal{R}_{1}$ and $\mathcal{R}_{2}$ are given by

$$\begin{aligned}\mathcal{R}_{1}&=\Bigl\{(u,v,w):\,\theta_{2}-\theta_{1}<v<u<\theta_{1},\,\theta_{2}<u+v<1-\theta_{2},\,1-\theta_{1}<u+2v<1,\\ &\qquad v<w<(1-u-v)/2,\,v+w<\theta_{1}\Bigr\},\\ \mathcal{R}_{2}&=\Bigl\{(u,v,w):\,\theta_{2}-\theta_{1}<v<u<\theta_{1},\,\theta_{2}<u+v<1-\theta_{2},\,1-\theta_{1}<u+2v<1,\\ &\qquad v<w<(1-u-v)/2,\,v+w>\theta_{2}\Bigr\}.\end{aligned}$$

Together (6.9), (6.10) and (6.11) give a suitable lower bound for the terms in (6.8) with $q^{2}p\geq z_{6}$.

When $q^{2}p<z_{6}$ we can apply two further Buchstab iterations, since then we can evaluate terms $S_{pqr}(z_{1})$ with $r\leq q\leq p$ using Proposition 6.1 as $pqr\leq pq^{2}<z_{6}$. As before, we may replace $S_{pq}(q)$ by $S_{pq}(\min(q,(X/pq)^{1/2}))$ and $S_{pqr}(r)$ with $S_{pqr}(\min(r,(X/pqr)^{1/2}))$ at the cost of negligible error terms (since $pqr<z_{6}$). This gives

$$\begin{aligned}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\end{subarray}}S_{pq}(q)&=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\end{subarray}}S_{pq}(\min(q,(X/pq)^{1/2}))+o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr)\\ &=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\end{subarray}}S_{pq}(z_{1})-\sum_{\begin{subarray}{c}z_{1}<r\leq q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\\
r\leq(X/pq)^{1/2}\end{subarray}}S_{pqr}(r)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)\\ &=o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)-\sum_{\begin{subarray}{c}z_{1}<r\leq q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\\
r\leq(X/pq)^{1/2}\end{subarray}}S_{pqr}(\min(r,(X/pqr)^{1/2}))\\ &=o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)-\sum_{\begin{subarray}{c}z_{1}<r\leq q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\\
r\leq(X/pq)^{1/2}\end{subarray}}S_{pqr}(z_{1})+\sum_{\begin{subarray}{c}z_{1}<s\leq r\leq q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\\
r^{2}pq,s^{2}rpq\leq X\end{subarray}}S_{pqrs}(s)\\ &=o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)+\sum_{\begin{subarray}{c}z_{1}<s\leq r\leq q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\\
r^{2}pq,s^{2}pqr\leq X\end{subarray}}S_{pqrs}(s),\end{aligned}$$

where $r,s$ are restricted to primes in the sums above. Finally we see that any part of the final sum with a product of two of $p,q,r,s$ in $[z_{2},z_{3}]$ can be discarded by Proposition 6.2. Trivially lower bounding the remaining terms as we did before yields

$$\begin{align*}\sum_{\begin{subarray}{c}z_{1}<s\leq r\leq q\leq p\leq z_{2}\\
q^{2}p<z_{6}\\
z_{3}\leq pq<z_{5}\\
r^{2}pq,s^{2}pqr\leq X\end{subarray}}&S_{pqrs}(s)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iiiint\limits_{(u,v,w,t)\in\mathcal{R}_{3}}\omega\Bigl(\frac{1-u-v-w-t}{t}\Bigr)\frac{dudvdwdt}{uvwt^{2}}, \tag{6.12}\end{align*}$$

where $\mathcal{R}_{3}$ is given by

$$\begin{aligned}\mathcal{R}_{3}=\Bigl\{(u,v,w,t):\,&\theta_{2}-\theta_{1}<t<w<v<u<\theta_{1},\,u+2v<1-\theta_{1},u+v+2w<1,\\ &u+v+w+2t<1,\,\theta_{2}<u+v<1-\theta_{2},\\ &\{u+v,u+w,u+t,v+w,v+t,w+t\}\cap[\theta_{1},\theta_{2}]=\emptyset\,\Bigr\}.\end{aligned}$$

This completes our decomposition of the terms from (6.8), coming from the second term of (6.6). We note that we could have imposed various further restrictions such as $u+v+w\notin[\theta_{1},\theta_{2}]$ in $\mathcal{R}_{3}$, but for ease of calculation we do not include these.

We perform decompositions to the third term of (6.6) in a similar way to how we dealt with the second term. We have $q^{2}p<(qp)^{3/2}<z_{2}^{3/2}<z_{6}$ so, as above, we can apply two Buchstab iterations and use Proposition 6.1 to evaluate the terms $S_{pqr}(z_{1})$ since we have $pqr\leq pq^{2}<z_{6}$. Furthermore, we notice that terms with any of $pqr,pqs,prs$, or $qrs$ in $[z_{2},z_{3}]\cup[z_{5},z_{6}]$ are negligible by Proposition 6.2. This gives

$$\begin{align*}\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{1}\leq pq<z_{2}\end{subarray}}S_{pq}(q)&=\sum_{\begin{subarray}{c}z_{1}<q\leq p\leq z_{2}\\
z_{1}\leq pq<z_{2}\end{subarray}}S_{pq}(z_{1})-\sum_{\begin{subarray}{c}z_{1}<r\leq q\leq p\leq z_{2}\\
z_{1}\leq pq<z_{2}\end{subarray}}S_{pqr}(r)\\ &=o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr)-\sum_{\begin{subarray}{c}z_{1}<r\leq q\leq p\leq z_{2}\\
z_{1}\leq pq<z_{2}\end{subarray}}S_{pqr}(z_{1})+\sum_{\begin{subarray}{c}z_{1}<s<r<q<p<z_{2}\\
z_{1}<pq<z_{2}\end{subarray}}S_{pqrs}(s)\\ &=\sum_{\begin{subarray}{c}z_{1}<s<r<q<p<z_{2}\\
z_{1}<pq<z_{2}\\
prq,pqs,prs,qrs\notin[z_{2},z_{3}]\\
pqrs\notin[z_{2},z_{3}]\cup[z_{5},z_{6}]\end{subarray}}S_{pqrs}(s)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iiiint\limits_{(u,v,w,t)\in\mathcal{R}_{4}}\omega\Bigl(\frac{1-u-v-w-t}{t}\Bigr)\frac{dudvdwdt}{uvwt^{2}}, \tag{6.13}\end{align*}$$

where

$$\begin{aligned}\mathcal{R}_{4}=\Bigl\{(u,v,w,t):\,&\theta_{2}-\theta_{1}<t<w<v<u<\theta_{1},\,u+v<\theta_{1},\\ &u+v+w+t\notin[\theta_{1},\theta_{2}]\cup[1-\theta_{2},1-\theta_{1}],\\ &\{u+v+w,u+v+t,u+w+t,v+w+t\}\cap[\theta_{1},\theta_{2}]=\emptyset\Bigr\}.\end{aligned}$$

We note that for $\mathcal{R}_{4}$ we have dropped different constraints to those we dropped in $\mathcal{R}_{3}$.

Together (6.7), (6.9), (6.10), (6.11), (6.12) and (6.13) give our lower bound for all the terms occurring in (6.6), and so gives a lower bound for first term from (6.5) which covers all terms with $p\leq z_{2}$.

We are left to consider the second term from (6.5), which is the remaining terms with $p\in(z_{3},z_{4}]$. We treat these in a similar manner to those with $p\leq z_{2}$. We first split the sum according to the size of $qp$. Terms with $qp\in[z_{5},z_{6}]$ are negligible by Proposition 6.2, so we are left to consider $qp\in(z_{3},z_{5})$ or $qp>z_{6}$. We then split the terms with $qp\in(z_{3},z_{5})$ according to the size of $q^{2}p$ compared with $z_{6}$. This gives

$$\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\end{subarray}}S_{pq}(q)=S_{1}+S_{2}+S_{3}+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr),$$

where

$$\begin{align*}S_{1}&=\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\\
z_{6}<qp\end{subarray}}S_{pq}(q)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iint\limits_{\begin{subarray}{c}\theta_{2}<u<1/2\\
\theta_{2}-\theta_{1}<v<(1-u)/2\\
1-\theta_{1}<u+v\end{subarray}}\omega\Bigl(\frac{1-u-v}{v}\Bigr)\frac{dudv}{uv^{2}}, \tag{6.14}\\ S_{2}&=\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\\
z_{3}<qp<z_{5}\\
z_{6}\leq q^{2}p\end{subarray}}S_{pq}(q)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iint\limits_{\begin{subarray}{c}\theta_{2}<u<1/2\\
\theta_{2}-\theta_{1}<v<(1-u)/2\\
\theta_{2}<u+v<1-\theta_{2}\\
1-\theta_{1}<2v+u\end{subarray}}\omega\Bigl(\frac{1-u-v}{v}\Bigr)\frac{dudv}{uv^{2}}, \tag{6.15}\end{align*}$$

and where

$$S_{3}=\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\\
z_{3}<qp<z_{5}\\
q^{2}p<z_{6}\end{subarray}}S_{pq}(q).$$

We apply two further Buchstab iterations to $S_{3}$ (we can handle the intermediate terms using Proposition 6.1 as before since $q^{2}p<z_{6}$). As before, we may replace $S_{pq}(q)$ by $S_{pq}(\min(q,(X/pq)^{1/2}))$ and $S_{pqr}(r)$ by $S_{pqr}(\min(r,(X/pqr)^{1/2}))$ at the cost of a negligible error term (since $pqr<z_{6}$). This gives

$$\begin{align*}S_{3}&=\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\\
z_{3}<qp<z_{5}\\
q^{2}p<z_{6}\end{subarray}}S_{pq}(\min(q,(X/pq)^{1/2}))+o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr)\\ &=\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<q\leq(X/p)^{1/2}\\
q^{2}p<z_{6}\\
z_{3}<qp<z_{5}\end{subarray}}S_{pq}(z_{1})-\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<r\leq q\leq(X/p)^{1/2}\\
q^{2}p<z_{6}\\
z_{3}<qp<z_{5}\\
r^{2}qp\leq X\end{subarray}}S_{pqr}(\min(r,(X/pqr)^{1/2}))+o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr)\\ &=o\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr)-\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<r\leq q\leq(X/p)^{1/2}\\
q^{2}p<z_{6}\\
z_{3}<qp<z_{5}\\
r^{2}qp\leq X\end{subarray}}S_{pqr}(z_{1})+\sum_{\begin{subarray}{c}z_{3}<p\leq z_{4}\\
z_{1}<s\leq r\leq q\leq(X/p)^{1/2}\\
q^{2}p<z_{6}\\
z_{3}<qp<z_{5}\\
s^{2}qrp,r^{2}qp\leq X\end{subarray}}S_{pqrs}(s)\\ &=\sum_{\begin{subarray}{c}z_{3}<p<z_{4}\\
z_{1}<s\leq r\leq q\leq(X/p)^{1/2}\\
q^{2}p<z_{6}\\
z_{3}<qp<z_{5}\\
s^{2}qrp,r^{2}qp\leq X\\
pq,pr,ps,qr,qs,rs\notin[z_{2},z_{3}]\cup[z_{5},z_{6}]\end{subarray}}S_{pqrs}(s)+o\Bigl(\frac{\#\mathcal{A}{}}{\log{X}}\Bigr)\\ &\geq-(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}\iiiint\limits_{(u,v,w,t)\in\mathcal{R}_{5}}\omega\Bigl(\frac{1-u-v-w-t}{t}\Bigr)\frac{dudvdwdt}{uvwt^{2}}, \tag{6.16}\end{align*}$$

where

$$\begin{aligned}\mathcal{R}_{5}=\Bigl\{(u,v,w,t):\,&\theta_{2}-\theta_{1}<t<w<v,\,\theta_{2}<u<1/2,\,u+2v<1-\theta_{1},\\ &u+v+2w<1,\,u+v+w+2t<1,\,\theta_{2}<u+v<1-\theta_{2},\\ &\{u+v,u+w,u+t,v+w,v+t,w+t\}\notin[\theta_{1},\theta_{2}]\,\Bigr\}.\end{aligned}$$

Together (6.14), (6.15), (6.16) give our lower bound for the second term from (6.5), which is all the terms with $p\in[z_{3},z_{4}]$. This completes our lower bound for $S_{1}(z_{4})$.

Let $I_{1},\dots,I_{9}$ denote the integrals in (6.7), (6.9), (6.10), (6.11), (6.12), (6.13), (6.14), (6.15) and (6.16) respectively. Putting everything together, we obtain

$$\begin{aligned}\#\{p\in\mathcal{A}{}\}&=(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}+S_{1}(z_{4})\\ &\geq(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\log{X}}(1-I_{1}-I_{2}-I_{3}-I_{4}-I_{5}-I_{6}-I_{7}-I_{8}-I_{9}).\end{aligned}$$

In particular, we have

$$\#\{p\in\mathcal{A}{}\}\geq(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{1000\log{X}} \tag{6.17}$$

provided that $I_{1}+\dots+I_{9}\leq 0.999$. Numerical integration[^1] then gives the following bounds on $I_{1},\dots,I_{9}$ in the case when $\theta_{1}$ and $\theta_{2}$ in the definition of $I_{1},\dots,I_{9}$ are replaced by $9/25$ and $17/40$ respectively.

$$\begin{aligned}I_{1}&\leq 0.02895,&I_{2}&\leq 0.35718,\\ I_{3}&\leq 0.01402,&I_{4}&\leq 0.04238,\\ I_{5}&\leq 0.05547,&I_{6}&\leq 0.06622,\\ I_{7}&\leq 0.21879,&I_{8}&\leq 0.20339,\\ I_{9}&\leq 0.00924.\end{aligned}$$

Thus in this case we have $I_{1}+\dots+I_{9}<0.996$, and so by continuity we have $I_{1}+\dots+I_{9}<0.996+O(\epsilon)$ when $\theta_{1}=9/25+2\epsilon$ and $\theta_{2}=17/40-2\epsilon$. Thus, taking $\epsilon$ suitably small, we see that (6.17) holds, and so we have completed the proof of Theorem 1.1 for $X$ sufficiently large. If $X\geq 4$ is bounded by a constant, then Theorem 1.1 follows (after potentially adjusting the implied constants) on noting that either 2 or 3 is a prime in $\mathcal{A}$ and so Theorem 1.1 also holds for bounded $X\geq 4$. ∎

We note that there are various ways in which one can improve the numerical estimates, but we have restricted ourselves to the above decomposition in the interests of clarity. Judiciously employing further Buchstab decompositions would give small numerical improvements, for example.

Thus it suffices to establish Propositions 6.1 and 6.2.

## 7. Sieve Asymptotics

In this section we prove Proposition 6.1 and Proposition 6.2 assuming Proposition 7.1 and Proposition 7.2, given below. This reduces the problem to proving standard ‘Type I’ and ‘Type II’ estimates. These propositions will then be proven in Sections 8 and 9.

Before we state the propositions, we set up some extra notation. Let

$$\mathcal{Q}_{\ell}(\eta)=\{(x_{1},\dots,x_{\ell})\in\mathbb{R}^{\ell}:\,\eta\leq x_{1}\leq\dots\leq x_{\ell},\,x_{1}+\dots+x_{\ell}=1\}.$$

By a closed convex polytope in $\mathbb{R}^{\ell}$ we mean a region $\mathcal{R}$ defined by a finite number of non-strict affine linear inequalities in the coordinates (equivalently, this is the convex hull of a finite set of points in $\mathbb{R}^{\ell}$). Given a closed convex polytope $\mathcal{R}\subseteq\mathcal{Q}_{\ell}(\eta)$, we let

$$\mathbf{1}_{\mathcal{R}}(a)=\begin{cases}1,\qquad&\text{if }a=p_{1}\cdots p_{\ell}\text{ for some $p_{1},\dots,p_{\ell}$ with }\Bigl(\frac{\log{p_{1}}}{\log{a}},\dots,\frac{\log{p_{\ell}}}{\log{a}}\Bigr)\in\mathcal{R},\\
0,&\text{otherwise.}\end{cases}$$

We caution that $\mathbf{1}_{\mathcal{R}}$ counts numbers with a particular type of prime factorization, and should not be confused with $\mathbf{1}_{\mathcal{A}}$, the indicator function of the set $\mathcal{A}$. We recall $\mathcal{B}=\{n\in\mathbb{Z}:\,0\leq n<X\}$.

Our two key propositions that we will use are given below.

**Proposition 7.1 (Type I estimate).** Let $A>0$ and $Q\leq X^{50/77}(\log{X})^{-2A-2}$. Then we have

$$\sum_{\begin{subarray}{c}q<Q\\
(q,10)=1\end{subarray}}\Bigl|\#\{a\in\mathcal{A}:\,q|a,\,(a,10)=1\}-\kappa\frac{\#\mathcal{A}}{q}\Bigr|\ll_{A}\frac{\#\mathcal{A}}{(\log{X})^{A}},$$

where

$$\kappa=\begin{cases}\frac{\phi(10)}{9},\qquad&\text{if }(a_{0},10)\neq 1,\\
\frac{\phi(10)-1}{9},&\text{if }(a_{0},10)=1.\end{cases}$$

**Proposition 7.2 (Type II estimate).** Let $\eta>0$, and let $\ell\leq 2\eta^{-1}$. Let $\mathcal{R}\subseteq\mathcal{Q}_{\ell}(\eta)$ be a closed convex polytope in $\mathbb{R}^{\ell}$ which has the property that

$$\mathbf{e}\in\mathcal{R}\Rightarrow\sum_{i\in\mathcal{I}}e_{i}\in\Bigl[\frac{9}{25}+\epsilon,\frac{17}{40}-\epsilon\Bigr]$$

for some set $\mathcal{I}\subseteq\{1,\dots,\ell\}$. Then we have

$$\sum_{\begin{subarray}{c}a\in\mathcal{A}\end{subarray}}\mathbf{1}_{\mathcal{R}}(a)=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}{}}\sum_{n<X}\mathbf{1}_{\mathcal{R}}(n)+O_{\mathcal{R},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}\log\log{X}}\Bigr),$$

where

$$\kappa_{\mathcal{A}}=\begin{cases}\frac{10(\phi(10)-1)}{9\phi(10)},\qquad&\text{if $(10,a_{0})=1$,}\\
\frac{10}{9},&\text{otherwise.}\\
\end{cases}$$

Proposition 6.2 follows quickly from Proposition 7.2, but it will be convenient to establish a slightly more general version where the primes can be as small as $X^{\eta}$.

**Lemma 7.3 (Type II terms, alternative formulation).** Fix an integer $\ell\geq 1$ and a quantity $\eta>0$. Let $\theta_{1}=9/25+2\epsilon$, $\theta_{2}=17/40-2\epsilon$, and $\mathcal{L}$ be as in Proposition 6.2, and let $\mathcal{I}\subseteq\{1,\dots,\ell\}$ and $j\in\{1,\dots,\ell\}$. Then we have

$$\sum_{\begin{subarray}{c}X^{\eta}\leq p_{1}\leq\dots\leq p_{\ell}\\
X^{\theta_{1}}\leq\prod_{i\in\mathcal{I}}p_{i}\leq X^{\theta_{2}}\\
p_{1}\cdots p_{\ell}\leq X/p_{j}\end{subarray}}^{*}S_{p_{1}\cdots p_{\ell}}(p_{j})=o_{\mathcal{L},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr),$$

and

$$\sum_{\begin{subarray}{c}X^{\eta}\leq p_{1}\leq\dots\leq p_{\ell}\\
X^{1-\theta_{2}}\leq\prod_{i\in\mathcal{I}}p_{j}\leq X^{1-\theta_{1}}\\
p_{1}\cdots p_{\ell}\leq X/p_{j}\end{subarray}}^{*}S_{p_{1}\cdots p_{\ell}}(p_{j})=o_{\mathcal{L},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr),$$

where $\sum^{*}$ indicates the same restriction of summation to $L\geq 0$ for all $L\in\mathcal{L}$ as in Proposition 6.2.

As before, we note that by inclusion-exclusion the same result holds if some of the constraints $L\geq 0$ are replaced with $L>0$. We see Proposition 6.2 follows immediately from Lemma 7.3 on choosing $\eta=\theta_{2}-\theta_{1}$.

*Proof of Lemma 7.3 assuming Proposition 7.2.* We just deal with the case when $\prod_{i\in\mathcal{I}}p_{i}\in[X^{\theta_{1}},X^{\theta_{2}}]$; the other case is entirely analogous with $\theta_{1}$ and $\theta_{2}$ simply replaced with $1-\theta_{2}$ and $1-\theta_{1}$ throughout. (Notice that if $\mathbf{e}\in\mathcal{R}\subseteq\mathcal{Q}_{\ell}(\eta)$ satisfies $\sum_{i\in\mathcal{I}}e_{i}\in[23/40+\epsilon,16/25-\epsilon]$, then $\sum_{i\notin\mathcal{I}}e_{i}\in[9/25+\epsilon,17/40-\epsilon]$. Thus the interval $[9/25+\epsilon,17/40-\epsilon]$ in Proposition 7.2 can be replaced by the interval $[23/40+\epsilon,16/25-\epsilon]$, and so Proposition 7.2 applies similarly in both cases.)

Recall the definition (6.2) of $S_{d}(z)$. We see that $S_{p_{1}\cdots p_{\ell}}(p_{j})$ is a sum of $w_{n}$ only involving integers $n$ with at most $1/\eta$ prime factors, since all prime factors are of size at least $X^{\eta}$. The terms with exactly $r$ prime factors (for some $r\leq 1/\eta$) are a sum of $w_{p_{1}\cdots p_{r}}$ over $p_{1},\dots,p_{r}$ with the summation only restricted by a bounded number of linear inequalities on $\log{p_{1}}/\log{X},\dots,\log{p_{r}}/\log{X}$. (These are the previous restrictions on $p_{1},\dots,p_{\ell}$, and the restriction $p_{j}\leq p_{\ell+1}\leq\dots\leq p_{r}$). We may write the condition $X^{\eta}\leq p_{1}$ and the restriction on the size of $\prod_{i\in\mathcal{I}}p_{i}$ and $\prod_{i=1}^{\ell}p_{i}$ as linear conditions only involving $\log{p_{1}}/\log{X},\dots,\log{p_{\ell}}/\log{X}$ with coefficients having constants depending only on $\eta$. Thus, after increasing $\mathcal{L}$ to include these conditions, it suffices to show that

$$\sum_{\begin{subarray}{c}p_{1}\leq\dots\leq p_{\ell}\\
p_{j}\leq p_{\ell+1}\leq\dots\leq p_{r}\end{subarray}}^{*}w_{p_{1}\cdots p_{r}}=o_{\mathcal{L},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr), \tag{7.1}$$

where $\sum^{*}$ indicates that the summation is restricted by the conditions

$$L\Bigl(\frac{\log{p_{1}}}{\log{X}},\dots,\frac{\log{p_{\ell}}}{\log{X}}\Bigr)\geq 0 \tag{7.2}$$

for all $L\in\mathcal{L}$.

Let $\delta=1/\log\log{X}$. We first trivially discard the contribution from $n=p_{1}\cdots p_{r}<X^{1-\delta}$. Each $n$ appears $O_{\eta}(1)$ times in (7.1), so recalling the definition (6.1) of $w_{n}$ and dropping the other constraints, the total contribution from such terms is

$$\ll_{\eta}\sum_{\begin{subarray}{c}n\in\mathcal{A}\\
n<X^{1-\delta}\end{subarray}}1+\frac{\#\mathcal{A}}{\#\mathcal{B}}\sum_{n<X^{1-\delta}}1\ll\#\mathcal{A}^{1-\delta}+\frac{\#\mathcal{A}}{X^{\delta}}=o_{\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr). \tag{7.3}$$

Thus it is sufficient to show

$$\sum_{\begin{subarray}{c}p_{1}\leq\dots\leq p_{\ell}\\
p_{j}\leq p_{\ell+1}\leq\dots\leq p_{r}\\
p_{1}\cdots p_{r}\geq X^{1-\delta}\end{subarray}}^{*}w_{p_{1}\cdots p_{r}}=o_{\mathcal{L},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr). \tag{7.4}$$

Since we have the constraint $p_{1}\cdots p_{\ell}\leq X/p_{j}\leq X^{1-\eta}$, the result follows immediately if $r=\ell$ (if $\eta<\delta$ the result is trivial). Thus we may assume that $r>\ell$, so none of the constraints involve all the $p_{i}$. We now wish to replace $\log{p_{i}}/\log{X}$ with $\log{p_{i}}/\log{n}$ in the conditions (7.2). For $n\in[X^{1-\delta},X]$, we have

$$\frac{\log{p_{i}}}{\log{X}}\leq\frac{\log{p_{i}}}{\log{n}}\leq(1+2\delta)\frac{\log{p_{i}}}{\log{X}},$$

and so if exactly one of $L\Bigl(\frac{\log{p_{1}}}{\log{X}},\dots,\frac{\log{p_{\ell}}}{\log{X}}\Bigr)$ and $L\Bigl(\frac{\log{p_{1}}}{\log{n}},\dots,\frac{\log{p_{\ell}}}{\log{n}}\Bigr)$ is non-negative, we must have

$$\Bigr|L\Bigl(\frac{\log{p_{1}}}{\log{n}},\dots,\frac{\log{p_{\ell}}}{\log{n}}\Bigr)\Bigl|\ll_{\mathcal{L}}\delta. \tag{7.5}$$

To bound the contribution of such terms, let $\gamma>0$ be a parameter and

$$G(\gamma,L):=\sum_{\begin{subarray}{c}n^{\eta}\leq p_{1},\dots,\,p_{r}\\
-\gamma\leq L(\frac{\log{p_{1}}}{\log{n}},\dots,\frac{\log{p_{\ell}}}{\log{n}})\leq\gamma\\
n^{\theta_{1}}\leq\prod_{i\in\mathcal{I}}p_{i}\leq n^{\theta_{2}+\epsilon}\end{subarray}}\Bigl(1_{\mathcal{A}}(p_{1}\cdots p_{r})+\frac{\#\mathcal{A}}{\#\mathcal{B}}1_{\mathcal{B}}(p_{1}\cdots p_{r})\Bigr).$$

(Here the summation is over all choices of primes $p_{1},\dots,p_{r}$, and for any such choice $n=p_{1}\cdots p_{r}$. We do not restrict to $n\geq X^{1-\delta}$ in the summation.) We wish to show that if $\gamma=o_{L,\eta}(1)$ then $G(\gamma,L)=o_{L,\eta}(\#\mathcal{A}/\log{X})$, and we will do this by first thinking of $\gamma$ fixed but very small.

We split the sum into at most $r!=O_{\eta}(1)$ subsums where the variables are ordered (we potentially double-count the contribution from $p_{i}=p_{i^{\prime}}$ for an upper bound). Thus, after relabelling the $p_{i}$, we see that

$$G(\gamma,L)\ll\sup_{\begin{subarray}{c}i_{1},\dots,i_{\ell}\in\{1,\dots,r\}\\
\text{distinct}\end{subarray}}\sum_{\begin{subarray}{c}n^{\eta}\leq p_{1}\leq\dots\leq p_{r}\\
-\gamma\leq L(\frac{\log{p_{i_{1}}}}{\log{n}},\dots,\frac{\log{p_{i_{\ell}}}}{\log{n}})\leq\gamma\\
n^{\theta_{1}}\leq\prod_{i\in\mathcal{I}^{\prime}}p_{i}\leq n^{\theta_{2}+\epsilon}\end{subarray}}\Bigl(1_{\mathcal{A}}(p_{1}\cdots p_{r})+\frac{\#\mathcal{A}}{\#\mathcal{B}}1_{\mathcal{B}}(p_{1}\cdots p_{r})\Bigr)$$

for some set $\mathcal{I}^{\prime}\subseteq\{1,\dots,r\}$. Let $\mathcal{R}=\mathcal{R}(\gamma,L,\eta)\subseteq\mathcal{Q}_{r}(\eta)$ be given by

$$\mathcal{R}=\Bigl\{(x_{1},\dots,x_{r})\in\mathcal{Q}_{r}(\eta):\,-\gamma\leq L(x_{i_{1}},\dots,x_{i_{\ell}})\leq\gamma,\,\sum_{i\in\mathcal{I}^{\prime}}x_{i}\in[\theta_{1},\theta_{2}+\epsilon]\Bigr\}.$$

Then $\mathcal{R}$ satisfies the conditions of Proposition 7.2, so

$$\begin{aligned}\sum_{\begin{subarray}{c}n^{\eta}\leq p_{1}\leq\dots\leq p_{r}\\
-\gamma\leq L(\frac{\log{p_{i_{1}}}}{\log{n}},\dots,\frac{\log{p_{i_{\ell}}}}{\log{n}})\leq\gamma\\
n^{\theta_{1}}\leq\prod_{i\in\mathcal{I}^{\prime}}p_{i}\leq n^{\theta_{2}+\epsilon}\end{subarray}}1_{\mathcal{A}}(p_{1}\cdots p_{r})&=\sum_{n\in\mathcal{A}}\mathbf{1}_{\mathcal{R}}(n)\\ &=\frac{\#\mathcal{A}}{\#\mathcal{B}}\sum_{n<X}\mathbf{1}_{\mathcal{R}}(n)+o_{\mathcal{R}}\Bigl(\frac{\#\mathcal{A}}{\log{X}\log\log{X}}\Bigr).\end{aligned}$$

Thus

$$G(\gamma,L)\ll\frac{\#\mathcal{A}}{\#\mathcal{B}}\sup_{\begin{subarray}{c}i_{1},\dots,i_{\ell}\in\{1,\dots,r\}\\
\text{distinct}\end{subarray}}\sum_{n<X}\mathbf{1}_{\mathcal{R}}(n)+O_{L,\eta,\gamma}\Bigl(\frac{\#\mathcal{A}}{\log{X}\log\log{X}}\Bigr).$$

By the Prime Number Theorem and partial summation, we have

$$\sum_{n<X}\mathbf{1}_{\mathcal{R}}(n)=\frac{X}{\log{X}}\idotsint\limits_{(e_{1},\dots,e_{r})\in\mathcal{R}}\frac{de_{1}\dots de_{r-1}}{\prod_{i=1}^{r}e_{i}}+O_{\mathcal{R}}\Bigl(\frac{X}{(\log{X})^{2}}\Bigr).$$

Since all components of elements of $\mathcal{R}$ are at least $\eta$, the integral is bounded by $\eta^{-r}$ times the $(r-1)-$dimensional volume of $\mathcal{R}$. Since $L$ involves at most $\ell\leq r-1$ coordinates and $\mathcal{R}\subseteq[\eta,1]^{r}$, this volume is $O_{L,\eta}(\gamma)$. Thus

$$G(\gamma,L)=O_{L,\eta}\Bigl(\frac{\gamma\#\mathcal{A}}{\log{X}}\Bigr)+O_{L,\eta,\gamma}\Bigl(\frac{\#\mathcal{A}}{\log{X}\log\log{X}}\Bigr).$$

If $\gamma\rightarrow 0$ as $X\rightarrow\infty$ suitably slowly, we see that this shows that $G(\gamma,L)=o_{L,\eta}(\#\mathcal{A}/\log{X})$. But from the definition of $G$, we see that $G(\gamma,L)$ is non-decreasing in $\gamma$, so in fact we deduce that for any $\gamma=o_{L,\eta}(1)$ we have $G(\gamma,L)=o_{L,\eta}(\#\mathcal{A}/\log{X})$.

We see from (7.5) that the error introduced to (7.4) by replacing $\log{p_{i}}/\log{X}$ with $\log{p_{i}}/\log{n}$ in the conditions (7.2) is $O(\sum_{L\in\mathcal{L}}G(\gamma,L))$ for some $\gamma\ll_{\mathcal{L}}\delta=o_{\mathcal{L}}(1)$. By the above discussion, this is $o_{\mathcal{L},\eta}(\#\mathcal{A}/\log{X})$, which is negligible.

After making this change, we may reintroduce the terms with $n<X^{1-\delta}$ at the cost of a negligible error by using the bound (7.3) again. Thus

$$\sum_{\begin{subarray}{c}p_{1}\leq\dots\leq p_{\ell}\\
p_{j}\leq p_{\ell+1}\leq\dots\leq p_{r}\\
p_{1}\cdots p_{r}\geq X^{1-\delta}\end{subarray}}^{*}w_{p_{1}\cdots p_{r}}=\sum_{\begin{subarray}{c}p_{1}\leq\dots\leq p_{\ell}\\
p_{j}\leq p_{\ell+1}\leq\dots\leq p_{r}\end{subarray}}^{**}w_{p_{1}\cdots p_{r}}+o_{\mathcal{L},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr),$$

where $\sum^{**}$ indicates the sum is constrained to

$$L\Bigl(\frac{\log{p_{1}}}{\log{n}},\dots,\frac{\log{p_{\ell}}}{\log{n}}\Bigr)\geq 0$$

for all $L\in\mathcal{L}$. Moreover, since we had the constraint $\prod_{i\in\mathcal{I}}p_{i}\in[X^{\theta_{1}},X^{\theta_{2}}]$ in (7.2), this second sum includes the constraint $\prod_{i\in\mathcal{I}}p_{i}\in[n^{\theta_{1}},n^{\theta_{2}}]$. We now split the summation into $O_{\eta}(1)$ subsums where the $p_{i}$ are totally ordered. After relabelling the coordinates, Proposition 7.2 applies to each of these sums, since the linear constraints $L\geq 0$ for $L\in\mathcal{L}$ define a closed convex polytope (depending only on $\mathcal{L}$), and the ordering of the variables ensures that this lies within $\mathcal{Q}_{r}(\eta)$ (recall that the constraint $X^{\eta}\leq p_{1}$ becomes $n^{\eta}\leq p_{1}$, so all primes are at least $n^{\eta}$). The constraint $\prod_{i\in\mathcal{I}}p_{i}\in[n^{\theta_{1}},n^{\theta_{2}}]$ corresponds to the sum of a subset of the coordinates of all points in the polytope lying in $[\theta_{1},\theta_{2}]$. Proposition 7.2 shows that the contribution from each such sum is $o_{\mathcal{L},\eta}(\#\mathcal{A}/\log{X})$. Since there are $O_{\eta}(1)$ such sums, the total contribution is $o_{\mathcal{L},\eta}(\#\mathcal{A}/\log{X})$, giving the result. ∎

Our aim for the remainder of this section is to establish Proposition 6.1 using Proposition 7.1 and Proposition 7.2. We first establish an auxiliary lemma.

**Lemma 7.4 (Fundamental Lemma).** For $\delta>0$ we have

$$\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{A}{}_{d},X^{\delta})-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\delta})\Bigr|\ll\frac{\exp(-\delta^{-2/3})}{\log{X}}\#\mathcal{A}+\frac{\#\mathcal{A}}{(\log{X})^{100}}.$$

The implied constant is independent of $\delta$.

*Proof of Lemma 7.4 assuming Proposition 7.1.* If $\delta>\epsilon^{4}$ then since $S(\mathcal{C},X^{t})$ is nonnegative and decreasing in $t$ for any set $\mathcal{C}$, we have

$$\begin{aligned}-\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}}S(\mathcal{B}{}_{d},X^{\epsilon^{4}})&\leq S(\mathcal{A}{}_{d},X^{\delta})-\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\delta})\\ &\leq\Bigl(S(\mathcal{A}{}_{d},X^{\epsilon^{4}})-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\epsilon^{4}})\Bigr)+\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\epsilon^{4}}).\end{aligned}$$

Since $S(\mathcal{B}{}_{d},X^{\epsilon^{4}})\ll X/(d\log{X})$ for $d<X^{1-\epsilon}$ by (5.2), this gives

$$\Bigl|S(\mathcal{A}{}_{d},X^{\delta})-\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\delta})\Bigr|=\Bigl|S(\mathcal{A}{}_{d},X^{\epsilon^{4}})-\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\epsilon^{4}})\Bigr|+O\Bigl(\frac{\#\mathcal{A}{}}{d\log{X}}\Bigr).$$

By the rough number estimate (5.2) again, we see that the sum of $1/d$ over $d<X$ with all prime factors bigger that $X^{\delta}$ is $O_{\delta}(1)$. Thus the result for $\delta>\epsilon^{4}$ follows from the result for $\delta=\epsilon^{4}$, so we may assume without loss of generality that $\delta\leq\epsilon^{4}$.

Let

$$\mathcal{A}^{\prime}=\{a\in\mathcal{A}{}:\,(a,10)=1\}.$$

Then $\#\mathcal{A}^{\prime}=\kappa\#\mathcal{A}{}$, where $\kappa$ is the constant given in Proposition 7.1. Let $R_{d}(e)$ be defined by

$$\#\{a\in\mathcal{A}_{d}^{\prime}:\,e|a\}=\frac{\kappa\#\mathcal{A}{}}{de}+R_{d}(e).$$

We put $q=de$ and see from Proposition 7.1 that for any $A>0$ the error terms $R_{d}(e)$ satisfy

$$\begin{align*}\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\sum_{\begin{subarray}{c}e<X^{\epsilon/2}\\
(e,10)=1\\
p|e\Rightarrow p\leq X^{\delta}\end{subarray}}R_{d}(e)&\ll\sum_{\begin{subarray}{c}q<X^{50/77-\epsilon/2}\\
(q,10)=1\end{subarray}}\Bigl|\#\mathcal{A}^{\prime}_{q}-\frac{\kappa\#\mathcal{A}{}}{q}\Bigr|\\ &\ll_{A}\frac{\#\mathcal{A}}{(\log{X})^{A}}. \tag{7.6}\end{align*}$$

By the fundamental lemma of sieve methods (see, for example, [14, Theorem 6.9]) we have

$$S(\mathcal{A}^{\prime}_{d},X^{\delta})=\Bigl(1-O\Bigl(\exp\Bigl(\frac{-\epsilon}{2\delta}\Bigr)\Bigr)\Bigr)\frac{\kappa\#\mathcal{A}{}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)+O\Bigl(\sum_{\begin{subarray}{c}e<X^{\epsilon/2}\\
(e,10)=1\\
p|e\Rightarrow p\leq X^{\delta}\end{subarray}}R_{d}(e)\Bigr).$$

Summing over $d$ and using the bound (7.6), we obtain

$$\begin{aligned}\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|&S(\mathcal{A}^{\prime}_{d},X^{\delta})-\frac{\kappa\#\mathcal{A}{}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\Bigr|\\ &\ll\exp\Bigl(-\frac{\epsilon}{2\delta}\Bigr)\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\#\mathcal{A}{}\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\frac{1}{d}+\frac{\#\mathcal{A}}{(\log{X})^{100}}.\end{aligned}$$

The product in the final bound is $O(\delta^{-1}(\log{X})^{-1})$, and the inner sum over $d$ is seen to be $O(\delta^{-1})$ by an Euler product upper bound. Finally, since we are assuming that $\delta\leq\epsilon^{4}$, we have that $\delta^{-2}\exp(-\epsilon/(2\delta))\ll\exp(-\delta^{-2/3})$. Thus

$$\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{A}^{\prime}_{d},X^{\delta})-\frac{\kappa\#\mathcal{A}{}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\Bigr|\ll\frac{\exp(-\delta^{-2/3})\#\mathcal{A}}{\log{X}}+\frac{\#\mathcal{A}}{(\log{X})^{100}}. \tag{7.7}$$

An identical argument works for the set $\mathcal{B}^{\prime}=\{n<X:\,(n,10)=1\}$ instead of $\mathcal{A}^{\prime}$. This gives

$$\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{B}_{d}^{\prime},X^{\delta})-\frac{\#\mathcal{B}^{\prime}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\Bigr|\ll\frac{\exp(-\delta^{-2/3})\#\mathcal{B}^{\prime}}{\log{X}}+\frac{\#\mathcal{B}^{\prime}}{(\log{X})^{100}}. \tag{7.8}$$

We see that for $(d,10)=1$ we have $S(\mathcal{A}^{\prime}_{d},X^{\delta})=S(\mathcal{A}{}_{d},X^{\delta})$, that $S(\mathcal{B}^{\prime}_{d},X^{\delta})=S(\mathcal{B}{}_{d},X^{\delta})$, and that $\#\mathcal{B}^{\prime}=\phi(10)\#\mathcal{B}{}/10$. Thus, by the triangle inequality

$$\begin{aligned}\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}&\Bigl|S(\mathcal{A}{}_{d},X^{\delta})-\frac{10\kappa\#\mathcal{A}{}}{\phi(10)\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\delta})\Bigr|\\ &\leq\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{A}_{d}^{\prime},X^{\delta})-\frac{\kappa\#\mathcal{A}{}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\Bigr|\\ &\qquad+\frac{10\kappa\#\mathcal{A}{}}{\phi(10)\#\mathcal{B}{}}\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{B}_{d}^{\prime},X^{\delta})-\frac{\#\mathcal{B}^{\prime}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\Bigr|\\ &\qquad+\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|\frac{\kappa\#\mathcal{A}{}}{d}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)-\frac{10\kappa\#\mathcal{A}{}\#\mathcal{B}^{\prime}}{\phi(10)d\#\mathcal{B}{}}\prod_{\begin{subarray}{c}p\leq X^{\delta}\\
p\nmid 10\end{subarray}}\Bigl(1-\frac{1}{p}\Bigr)\Bigr|.\end{aligned}$$

We bound the first summation by (7.7), the second summation by (7.8), and note that since $\#\mathcal{B}^{\prime}=\phi(10)\#\mathcal{B}{}/10$, the third summation is zero. Since $\kappa_{\mathcal{A}}=10\kappa/\phi(10)$, this gives

$$\sum_{\begin{subarray}{c}d<X^{50/77-\epsilon}\\
p|d\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{A}{}_{d},X^{\delta})-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{d},X^{\delta})\Bigr|\ll\frac{\exp(-\delta^{-2/3})}{\log{X}}\#\mathcal{A}+\frac{\#\mathcal{A}}{(\log{X})^{100}}.\qed$$

Using Lemma 7.4 we can now prove Proposition 6.1.

*Proof of Proposition 6.1 assuming Lemma 7.3 and Lemma 7.4.* Recall that $\theta_{1}=9/25+2\epsilon$, $\theta_{2}=17/40-2\epsilon$. Let $\theta:=\theta_{2}-\theta_{1}$, and let $\delta\geq 1/\log\log{X}$ be a small quantity which we will eventually choose to tend to 0 in a suitable manner. In particular, $\delta$ will be small compared with $\epsilon$.

We first consider the contribution from $p_{1}\cdots p_{\ell}<X^{\theta_{1}}$. Given a set $\mathcal{C}$ and an integer $d$, we let

$$\begin{aligned}T_{m}(\mathcal{C};d)&=\sum_{\begin{subarray}{c}X^{\delta}<p_{m}^{\prime}\leq\dots\leq p_{1}^{\prime}\leq X^{\theta}\\
dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{\theta_{1}}\end{subarray}}S(\mathcal{C}_{p_{1}^{\prime}\cdots p_{m}^{\prime}},X^{\delta}),\\ U_{m}(\mathcal{C};d)&=\sum_{\begin{subarray}{c}X^{\delta}<p_{m}^{\prime}\leq\dots\leq p_{1}^{\prime}\leq X^{\theta}\\
dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{\theta_{1}}\end{subarray}}S(\mathcal{C}_{p_{1}^{\prime}\cdots p_{m}^{\prime}},p_{m}^{\prime}),\\ V_{m}(\mathcal{C};d)&=\sum_{\begin{subarray}{c}X^{\delta}<p_{m}^{\prime}\leq\dots\leq p_{1}^{\prime}\leq X^{\theta}\\
X^{\theta_{1}}<dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{\theta_{1}}p_{m}^{\prime}\end{subarray}}S(\mathcal{C}_{p_{1}^{\prime}\cdots p_{m}^{\prime}},p_{m}^{\prime}).\end{aligned}$$

Buchstab’s identity shows that

$$U_{m}(\mathcal{C};d)=T_{m}(\mathcal{C};d)-U_{m+1}(\mathcal{C};d)-V_{m+1}(\mathcal{C};d).$$

We define $T_{0}(\mathcal{C};d)=S(\mathcal{C};X^{\delta})$ and $V_{0}(\mathcal{C};d)=0$. This gives for $d\leq X^{\theta_{1}}$

$$S(\mathcal{C},X^{\theta})=T_{0}(\mathcal{C};d)-V_{1}(\mathcal{C};d)-U_{1}(\mathcal{C};d)=\sum_{m\geq 0}(-1)^{m}(T_{m}(\mathcal{C};d)+V_{m}(\mathcal{C};d)).$$

We apply the above decomposition to $\mathcal{A}{}_{d}$. This gives an expression with $O(\delta^{-1})$ terms since trivially $T_{m}(\mathcal{A}{}_{d};d)=U_{m}(\mathcal{A}{}_{d};d)=V_{m}(\mathcal{A}{}_{d};d)=0$ if $m>1/\delta$. Applying the same decomposition to $\mathcal{B}{}_{d}$, taking the weighted difference, and summing over $d=p_{1}\cdots p_{\ell}$ we obtain

$$\begin{align*}\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}S(\mathcal{A}{}_{d},X^{\theta})&-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{X}\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}S(\mathcal{B}{}_{d},X^{\theta})\\ &\ll\sum_{0\leq m\ll 1/\delta}\,\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}\Bigl|T_{m}(\mathcal{A}{}_{d};d)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{X}T_{m}(\mathcal{B}{}_{d};d)\Bigr|\\ &+\sum_{0\leq m\ll 1/\delta}\Bigl|\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}\Bigl(V_{m}(\mathcal{A}{}_{d};d)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{X}V_{m}(\mathcal{B}{}_{d};d)\Bigr)\Bigr|. \tag{7.9}\end{align*}$$

Here $\sum^{\prime}$ indicates we are summing over all choices of $p_{1},\dots,p_{\ell}$ which appear in the summation in Proposition 6.1 with the additional condition that $d=p_{1}\cdots p_{\ell}<X^{\theta_{1}}$.

We note that $p_{1},\dots,p_{\ell}\geq X^{\theta}$, so $d$ has $O(1)$ prime factors and any integer $e$ can be represented $O(1)$ times as $dp_{1}^{\prime}\cdots p_{m}^{\prime}$ for some primes $p_{m}^{\prime}\leq\dots\leq p_{1}^{\prime}$ and some choice of $p_{1},\dots,p_{\ell}$ defining $d$. Thus, expanding the definition of $T_{m}$, if $\delta\leq\epsilon$ we have

$$\begin{align*}\sum_{0\leq m\ll 1/\delta}\,\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}&\Bigl|T_{m}(\mathcal{A}{}_{d};d)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}T_{m}(\mathcal{B}{}_{d};d)\Bigr|\\ &\ll\sum_{\begin{subarray}{c}e<X^{\theta_{1}}\\
p|e\Rightarrow p>X^{\delta}\end{subarray}}\Bigl|S(\mathcal{A}{}_{e},X^{\delta})-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}S(\mathcal{B}{}_{e},X^{\delta})\Bigr|\\ &\ll\frac{\delta^{-1}\exp(-\delta^{-2/3})\#\mathcal{A}}{\log{X}}. \tag{7.10}\end{align*}$$

Here we applied by Lemma 7.4 in the last line, using $\delta\geq 1/\log\log{X}$.

We now consider the $V_{m}$ terms. We expand the definition of $V_{m}$ as a sum. We note that $p_{m}^{\prime}\leq X^{\theta}=X^{\theta_{2}-\theta_{1}}$, so the summation is constrained by $X^{\theta_{1}}\leq dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{\theta_{2}}$, which is our Type II constraint. We see that all terms have $dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X/p_{m}^{\prime}$, so we can insert this condition without changing the sum. We recall $p_{1},\dots,p_{\ell}$ are constrained only by some linear conditions on $\log{p_{1}}/\log{X},\dots,\log{p_{\ell}}/\log{X}$. Thus we see that the sum is of the form considered in Lemma 7.3 with $\eta=\delta$, since all the conditions in the summation can be written as linear constraints on $\log{p_{i}}/\log{X}$ for $1\leq i\leq\ell$ and $\log{p_{j}^{\prime}}/\log{X}$ for $1\leq j\leq m$. Thus, by Lemma 7.3, we have

$$\sum_{m\ll\delta^{-1}}\Bigl|\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}\Bigl(V_{m}(\mathcal{A}{}_{d};d)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}V_{m}(\mathcal{B}_{d};d)\Bigr)\Bigr|=o_{\delta,\mathcal{L}}\Bigl(\frac{\#\mathcal{A}}{\log{X}}\Bigr). \tag{7.11}$$

Putting together (7.9), (7.10) and (7.11), we obtain

$$\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}S(\mathcal{A}{}_{d},X^{\theta})-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}{}}{\#\mathcal{B}{}}\sideset{}{{}^{\prime}}{\sum}_{p_{1},\dots,p_{\ell}}S(\mathcal{B}{}_{d},X^{\theta})\ll\Bigl(\exp(-\delta^{-1/2})+o_{\delta,\mathcal{L}}(1)\Bigr)\frac{\#\mathcal{A}}{\log{X}}.$$

Letting $\delta\rightarrow 0$ sufficiently slowly then gives the result for $d<X^{\theta_{1}}$.

The contribution from $d$ with $X^{\theta_{2}}<d<X^{1-\theta_{2}}$ can be handled by an identical argument, where instead of restricting to $dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{\theta_{1}}$ and $X^{\theta_{1}}<dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{\theta_{1}}p_{m}^{\prime}$ in $T_{m}$, $U_{m}$ and $V_{m}$, we instead restrict to $dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{1-\theta_{2}}$ and $X^{1-\theta_{2}}<dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{1-\theta_{2}}p_{m}^{\prime}$ respectively. The terms corresponding to $V_{m}$ involve $a\in\mathcal{A}{}_{dp_{1}^{\prime}\cdots p_{m}^{\prime}}$ with $X^{1-\theta_{2}}<dp_{1}^{\prime}\cdots p_{m}^{\prime}\leq X^{1-\theta_{1}}\leq X/p_{m}^{\prime}$, so can be handled by the second part of Lemma 7.3 instead of the first part. Since $50/77>1-17/40+2\epsilon=1-\theta_{2}$, the terms corresponding to $T_{m}$ can still be handled by Lemma 7.4.

Finally, the contribution from $d$ with $X^{\theta_{1}}\leq d\leq X^{\theta_{2}}$ or $X^{1-\theta_{2}}\leq d\leq X^{1-\theta_{1}}$ can be bounded almost immediately by Lemma 7.3. One Buchstab iteration gives

$$S_{d}(X^{\theta})=S_{d}(X^{\delta})-\sum_{X^{\delta}<p<X^{\theta}}S_{dp}(p).$$

We put $d=p_{1}\cdots p_{\ell}$ and sum over $p_{1},\dots,p_{\ell}$ satisfying the constraints imposed by $\mathcal{L}$ and such that $d\in[X^{1-\theta_{2}},X^{1-\theta_{1}}]$. The first term makes a negligible total contribution by Lemma 7.4 since $d\leq X^{1-\theta_{1}}<X^{50/77-\epsilon}$. The second term makes negligible total contribution by Lemma 7.3 (noting that $dp\leq X^{1-\theta_{1}+\theta}\leq X^{1-\theta}\leq X/p$). This gives the result when $d\in[X^{1-\theta_{2}},X^{1-\theta_{1}}]$. The argument for $d\in[X^{\theta_{1}},X^{\theta_{2}}]$ is completely analogous.

Together these cover the whole range $p_{1}\cdots p_{\ell}\leq X^{1-\theta_{1}}$, giving the result. ∎

Thus, since Lemma 7.3 and Lemma 7.4 follow from Proposition 7.1 and Proposition 7.2, it suffices to establish Proposition 7.1 and Proposition 7.2.

## 8. Type I estimate

In this section we establish our ‘Type I’ estimate Proposition 7.1, assuming the more technical Lemmas 8.1 and 8.2, which we will establish later in Section 10. We recall that Proposition 7.1 describes the number of elements of $\mathcal{A}$ in arithmetic progressions to modulus up to $X^{50/77-\epsilon}\approx X^{0.65}$ on average.

Our Type I estimate is based on suitable bounds on the Fourier Transform

$$S_{\mathcal{A}}(\theta)=\sum_{a\in\mathcal{A}}e(a\theta)$$

of the set $\mathcal{A}$. We recall our definition of the function $F_{Y}$ from (3.1), which is a normalized version of $S_{\mathcal{A}}$. In particular, $|S_{\mathcal{A}}(\theta)|=\#\mathcal{A}\cdot F_{X}(\theta)$. The two key lemmas which we use in this section are the following.

**Lemma 8.1 (Large sieve estimate).** We have

$$\sum_{q\leq Q}\sum_{\begin{subarray}{c}0<a<q\\
(a,q)=1\end{subarray}}F_{Y}\Bigl(\frac{a}{q}\Bigr) \ll Q^{54/77}+\frac{Q^{2}}{Y^{50/77}}.$$

**Lemma 8.2 ($\ell^{\infty}$ bound).** Let $q<Y^{1/3}$ be of the form $q=q_{1}q_{2}$ with $(q_{1},10)=1$ and $q_{1}>1$, and let $|\eta|<Y^{-2/3}/2$. Then for any integer $a$ coprime with $q$ we have

$$F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)\ll\exp\Bigl(-c\frac{\log{Y}}{\log{q}}\Bigr)$$

for some absolute constant $c>0$.

*Proof of Proposition 7.1 assuming Lemma 8.1 and Lemma 8.2.* By Möbius inversion and using additive characters, we have for $(q,10)=1$

$$\begin{aligned}\#\mathcal{A}^{\prime}_{q}&=\#\{a\in\mathcal{A}:\,q|a,\,(a,10)=1\}\\ &=\sum_{\begin{subarray}{c}a\in\mathcal{A}\\
q|a\end{subarray}}\sum_{d|(10,a)}\mu(d)\\ &=\sum_{d|10}\mu(d)\sum_{a\in\mathcal{A}}\Bigl(\frac{1}{dq}\sum_{0\leq b<dq}e\Bigl(\frac{ab}{dq}\Bigr)\Bigr)\\ &=\sum_{d|10}\frac{\mu(d)}{dq}\sum_{0\leq b<dq}S_{\mathcal{A}}\Bigl(\frac{b}{dq}\Bigr).\end{aligned}$$

We write $b/dq=b^{\prime}/dq^{\prime}$ with $(b^{\prime},q^{\prime})=1$, and separate the terms with $q^{\prime}=1$. We then let $b^{\prime}/dq^{\prime}=b^{\prime\prime}/d^{\prime}q^{\prime}$ with $(b^{\prime\prime},d^{\prime}q^{\prime})=1$. For $(q,10)=1$ we see that this representation is unique for all $b,d$ under consideration. Thus

$$\begin{aligned}\#\mathcal{A}^{\prime}_{q}&=\sum_{d|10}\frac{\mu(d)}{dq}\sum_{0\leq b^{\prime}<d}S_{\mathcal{A}}\Bigl(\frac{b^{\prime}}{d}\Bigr)+O\Bigl(\sum_{d|10}\sum_{\begin{subarray}{c}q^{\prime}|q\\
q^{\prime}>1\end{subarray}}\sum_{\begin{subarray}{c}0\leq b^{\prime}<dq^{\prime}\\
(b^{\prime},q^{\prime})=1\end{subarray}}\frac{1}{q}\Bigl|S_{\mathcal{A}}\Bigl(\frac{b^{\prime}}{dq^{\prime}}\Bigr)\Bigr|\Bigr)\\ &=\frac{1}{q}\#\{a\in\mathcal{A}:(a,10)=1\}+O\Bigl(\frac{\#\mathcal{A}}{q}\sum_{d^{\prime}|10}\sum_{\begin{subarray}{c}q^{\prime}|q\\
q^{\prime}>1\end{subarray}}\sum_{\begin{subarray}{c}0\leq b^{\prime\prime}<d^{\prime}q^{\prime}\\
(b^{\prime\prime},d^{\prime}q^{\prime})=1\end{subarray}}F_{X}\Bigl(\frac{b^{\prime\prime}}{d^{\prime}q^{\prime}}\Bigr)\Bigr).\end{aligned}$$

We note that $\#\{a\in\mathcal{A}:(a,10)=1\}=\kappa\#\mathcal{A}$. Summing over $q<Q$ with $(q,10)=1$ and letting $q=q^{\prime}q^{\prime\prime}$, we obtain

$$\begin{align*}\sum_{\begin{subarray}{c}q<Q\\
(q,10)=1\end{subarray}}\Bigl|\#\mathcal{A}_{q}^{\prime}-\frac{\kappa\#\mathcal{A}}{q}\Bigr|&\ll\sum_{\begin{subarray}{c}q<Q\\
(q,10)=1\end{subarray}}\frac{\#\mathcal{A}}{q}\sum_{d^{\prime}|10}\sum_{\begin{subarray}{c}q^{\prime}|q\\
q^{\prime}>1\end{subarray}}\sum_{\begin{subarray}{c}0\leq b^{\prime\prime}<dq^{\prime}\\
(b^{\prime\prime},d^{\prime}q^{\prime})=1\end{subarray}}F_{X}\Bigl(\frac{b^{\prime\prime}}{d^{\prime}q^{\prime}}\Bigr)\\ &\ll\sum_{\begin{subarray}{c}1<q^{\prime}<Q\\
(q^{\prime},10)=1\end{subarray}}\frac{\#\mathcal{A}}{q^{\prime}}\sum_{d^{\prime}|10}\sum_{\begin{subarray}{c}0\leq b^{\prime\prime}<d^{\prime}q^{\prime}\\
(b^{\prime\prime},d^{\prime}q^{\prime})=1\end{subarray}}F_{X}\Bigl(\frac{b^{\prime\prime}}{d^{\prime}q^{\prime}}\Bigr)\sum_{q^{\prime\prime}<Q/q^{\prime}}\frac{1}{q^{\prime\prime}}\\ &\ll\#\mathcal{A}(\log{X})^{2}\sup_{\begin{subarray}{c}Q_{1}\leq Q\\
d^{\prime}|10\end{subarray}}\frac{1}{Q_{1}}\sum_{\begin{subarray}{c}q^{\prime}\sim Q_{1}\\
(q^{\prime},10)=1\\
q^{\prime}>1\end{subarray}}\sum_{\begin{subarray}{c}0\leq b^{\prime\prime}<d^{\prime}q^{\prime}\\
(b^{\prime\prime},d^{\prime}q^{\prime})=1\end{subarray}}F_{X}\Bigl(\frac{b^{\prime\prime}}{d^{\prime}q^{\prime}}\Bigr). \tag{8.1}\end{align*}$$

Here we recall our notation that $q^{\prime}\sim Q_{1}$ means $q^{\prime}\in(Q_{1}/10,Q_{1}]$. By Lemma 8.1 we have for any $d|10$

$$\frac{1}{Q_{1}}\sum_{q\sim Q_{1}}\sum_{\begin{subarray}{c}0\leq a<dq\\
(a,dq)=1\end{subarray}}F_{X}\Bigl(\frac{a}{dq}\Bigr)\ll\frac{1}{Q_{1}^{23/77}}+\frac{Q_{1}}{X^{50/77}},$$

which gives the required bound if $Q_{1}>(\log{X})^{4A+8}$ on recalling that $Q_{1}\leq Q\leq X^{50/77}(\log{X})^{-2A-2}$. In the case $Q_{1}\leq(\log{X})^{4A+8}$ we instead use Lemma 8.2, which gives

$$\frac{1}{Q_{1}}\sum_{\begin{subarray}{c}q\sim Q_{1}\\
(q,10)=1\\
q>1\end{subarray}}\sum_{\begin{subarray}{c}a\leq dq\\
(a,dq)=1\end{subarray}}F_{X}\Bigl(\frac{a}{dq}\Bigr)\ll Q_{1}\sup_{\begin{subarray}{c}(a,q)=1\\
1<q\leq Q_{1}\\
(q,10)=1\\
d|10\end{subarray}}F_{X}\Bigl(\frac{a}{dq}\Bigr)\ll_{A}\frac{Q_{1}}{(\log{X})^{100(A+1)}}.$$

Thus we see that the bound (8.1) is $O_{A}(\#\mathcal{A}/(\log{X})^{A})$ in either case, as required. ∎

We are left to establish Proposition 7.2 and Lemma 8.1 and Lemma 8.2.

## 9. Type II estimate

In this section we reduce our ‘Type II’ estimate to various major arc and minor arc estimates. In particular, we will reduce the proof of Proposition 7.2 to the proof of Propositions 9.1, 9.2 and 9.3. We first recall the statement of Propositon 7.2 which allows us to count integers in $\mathcal{A}$ with a specific type of prime factorization provided such numbers always have a ‘conveniently sized’ factor.

**Proposition (Type II estimate Proposition 7.2 restated).** Let $\eta>0$, and let $\ell\leq 2\eta^{-1}$. Let $\mathcal{R}\subseteq\mathcal{Q}_{\ell}(\eta)$ be a closed convex polytope in $\mathbb{R}^{\ell}$ which has the property that

$$\mathbf{e}\in\mathcal{R}\Rightarrow\sum_{i\in\mathcal{I}}e_{i}\in\Bigl[\frac{9}{25}+\epsilon,\frac{17}{40}-\epsilon\Bigr]$$

for some set $\mathcal{I}\subseteq\{1,\dots,\ell\}$. Then we have

$$\sum_{\begin{subarray}{c}a\in\mathcal{A}\end{subarray}}\mathbf{1}_{\mathcal{R}}(a)=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}{}}{\#\mathcal{B}{}}\sum_{n<X}\mathbf{1}_{\mathcal{R}}(n)+O_{\mathcal{R},\eta}\Bigl(\frac{\#\mathcal{A}}{\log{X}\log\log{X}}\Bigr),$$

where

$$\kappa_{\mathcal{A}}=\begin{cases}\frac{10(\phi(10)-1)}{9\phi(10)},\qquad&\text{if $(10,a_{0})=1$,}\\
\frac{10}{9},&\text{otherwise.}\\
\end{cases}$$

To avoid technical issues due to the fact that $\sum_{n<Y}\mathbf{1}_{\mathcal{A}}(n)$ can fluctuate with $Y$, we will replace our counts $\mathbf{1}_{\mathcal{R}}(n)$ with a weight $\Lambda_{\mathcal{R}}$, where for a set $\mathcal{R}\subseteq[\eta,1]^{\ell}$ we define

$$\Lambda_{\mathcal{R}}(n)=\sum_{\begin{subarray}{c}p_{1},\dots,p_{\ell}\\
p_{1}\cdots p_{\ell}=n\\
(\frac{\log{p}_{1}}{\log{X}},\dots,\frac{\log{p_{\ell}}}{\log{X}})\in\mathcal{R}\end{subarray}}\prod_{i=1}^{\ell}\log{p_{i}}. \tag{9.1}$$

We note that in $\Lambda_{\mathcal{R}}$ the conditions are on $\log{p_{i}}/\log{X}$, whereas in $\mathbf{1}_{\mathcal{R}}$ the conditions are on $\log{p_{i}}/\log{n}$. If every $\mathbf{e}\in\mathcal{R}$ has $e_{1}\leq\dots\leq e_{\ell}$ then at most one term occurs in the summation, so $\Lambda_{\mathcal{R}}$ simplifies to

$$\Lambda_{\mathcal{R}}(n)=\begin{cases}\prod_{i=1}^{\ell}\log{p_{i}},\qquad&\text{if }n=p_{1}\cdots p_{\ell}\text{ and }(\frac{\log{p}_{1}}{\log{X}},\dots,\frac{\log{p_{\ell}}}{\log{X}})\in\mathcal{R},\\
0,&\text{otherwise.}\end{cases}$$

We prove Proposition 7.2 by an application of the Hardy-Littlewood circle method, whereby we study the functions

$$S_{\mathcal{A}}(\theta)=\sum_{a\in\mathcal{A}}e(a\theta),\qquad S_{\mathcal{R}}(\theta)=\sum_{n<X}\Lambda_{\mathcal{R}}(n)e(n\theta).$$

Proposition 7.2 then relies on the following three components.

**Proposition 9.1 (Major arcs).** Fix $\eta>0$ and let $\ell\in\mathbb{Z}$ satisfy $1\leq\ell\leq 2/\eta$. Let $\delta=(\log\log{X})^{-1}$, and let $\mathcal{R}_{X}=\mathcal{R}_{X}(a_{1},\dots,a_{\ell-1})$ be given by

$$\mathcal{R}_{X}=\Bigl\{\mathbf{e}\in\mathbb{R}^{\ell}:e_{i}\in(a_{i},a_{i}+\delta]\text{ for }1\leq i\leq\ell-1,\,\sum_{i=1}^{\ell}e_{i}\leq 1,\,e_{\ell}\geq\max\Bigl(\frac{\eta}{4},1-\sum_{i=1}^{\ell-1}a_{i}-\ell\delta\Bigr)\Bigr\},$$

for some $a_{1},\dots,a_{\ell-1}\in\mathbb{R}$ satisfying $\min_{i}a_{i}\geq\eta/2$ and $\sum_{i=1}^{\ell-1}a_{i}<1-\eta/2$.

Let $\mathcal{M}=\mathcal{M}(C)$ be given by

$$\mathcal{M}=\Bigl\{0\leq a<X:\,\Bigl|\frac{a}{X}-\frac{b}{q}\Bigr|\leq\frac{(\log{X})^{C}}{X}\text{ for some integers $b,q$ with }q\leq(\log{X})^{C}\Bigr\}.$$

Then

$$\frac{1}{X}\sum_{\begin{subarray}{c}0\leq a<X\\
a\in\mathcal{M}\end{subarray}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-a}{X}\Bigr)=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{R}_{X}}(n)+O_{C,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{C}}\Bigr).$$

Here $\kappa_{\mathcal{A}}$ is the constant given in Proposition 7.2. The implied constant depends on $C$ and $\eta$, but not on $\mathcal{R}_{X}$ or $a_{1}\dots,a_{\ell-1}$.

**Proposition 9.2 (Generic minor arcs).** Fix $\eta>0$ and let $\ell\in\mathbb{Z}$ satisfy $1\leq\ell\leq 2/\eta$. Let $\mathcal{R}\subseteq\mathbb{R}^{\ell}$ be a closed convex polytope. Let $\mathcal{M}=\mathcal{M}(C)$ be as in Proposition 9.1.

Then there is some exceptional set $\mathcal{E}\subseteq[0,X]$ with

$$\#\mathcal{E}\leq X^{23/40},$$

such that

$$\frac{1}{X}\sum_{\begin{subarray}{c}a<X\\
a\notin\mathcal{E}\end{subarray}}\Big|S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}}\Bigl(\frac{-a}{X}\Bigr)\Big|\ll_{\eta}\frac{\#\mathcal{A}}{X^{\epsilon}}.$$

The implied constant depends on $\eta$, but not on $\mathcal{R}$.

**Proposition 9.3 (Exceptional minor arcs).** Let $A>0$. Let $\eta$, $\ell$, $\mathcal{R}_{X}=\mathcal{R}_{X}(a_{1},\dots,a_{\ell-1})$ and $\mathcal{M}=\mathcal{M}(C)$ be as given in Proposition 9.1. Let $a_{1},\dots,a_{\ell-1}$ in the definition of $\mathcal{R}_{X}$ satisfy $\sum_{i\in\mathcal{I}}a_{i}\in[9/25+\epsilon/2,17/40-\epsilon/2]\cup[23/40+\epsilon/2,16/25-\epsilon/2]$ for some $\mathcal{I}\subseteq\{1,\dots,\ell-1\}$, and let $C=C(A,\eta)$ in the definition of $\mathcal{M}$ be sufficiently large in terms of $A$ and $\eta$. Let $\mathcal{E}\subseteq[0,X]$ be any set such that $\#\mathcal{E}\leq X^{23/40}$. Then we have

$$\frac{1}{X}\sum_{\begin{subarray}{c}a\in\mathcal{E}\\
a\notin\mathcal{M}\end{subarray}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-a}{X}\Bigr)\ll_{\eta,A}\frac{\#\mathcal{A}}{(\log{X})^{A}}.$$

The implied constant depends on $\eta$ and $A$, but not on $\mathcal{R}_{X}$ or $a_{1},\dots,a_{\ell-1}$.

We expect the contribution from the major arcs $\mathcal{M}$ to give the main contribution. Proposition 9.1 shows that we can get an asymptotic formula from frequencies in $\mathcal{M}$. Proposition 9.2 shows that most frequencies contribute negligibly, and that any significant contribution must come from some small exceptional set $\mathcal{E}$. (In view of Proposition 9.1, we must have $\mathcal{E}$ contains elements of $\mathcal{M}$ and so $\mathcal{E}$ is non-empty). We would expect that we can take $\mathcal{E}=\mathcal{M}$, but cannot quite show this. However, Proposition 9.3 shows that $\mathcal{E}\setminus\mathcal{M}$ contributes negligibly to our sum, which is sufficient for our purposes.

*Proof of Proposition 7.2 assuming Propositions 9.1, 9.2 and 9.3 and Lemma 7.4.* Let $\delta=(\log\log{X})^{-1}$. Clearly we may assume that $\delta$ is sufficiently small in terms of $\eta$, since otherwise the result is trivial. We note that $\ell\geq 2$, since the sum of coordinates of points in $\mathcal{R}$ is 1 but a non-trivial subset of them lies in $[9/25,17/40]$. Given reals $a_{1},\dots,a_{\ell-1}\geq 0$ and $\gamma>0$ and a set $\mathcal{S}\in\mathbb{R}^{\ell}$, let

$$\begin{aligned}\mathcal{C}(\mathbf{a};\gamma)&:=\Bigl(a_{1},a_{1}+\gamma\Bigr]\times\dots\times\Bigl(a_{\ell-1},a_{\ell-1}+\gamma\Bigr],\\ \mathcal{C}^{+}(\mathbf{a};\gamma)&:=\Bigl\{\mathbf{e}\in[\eta/4,1]^{\ell}:\,(e_{1},\dots,e_{\ell-1})\in\mathcal{C}(\mathbf{a};\gamma),\,\sum_{i=1}^{\ell}e_{i}\leq 1,\,e_{\ell}\geq 1-\sum_{i=1}^{\ell-1}a_{i}-\ell\delta\Bigr\},\\ \tilde{\mathbf{1}}_{\mathcal{S}}(n)&:=\begin{cases}1,\qquad&n=p_{1}\cdots p_{\ell}\text{ for some $p_{1},\dots,p_{\ell}$ with }\Bigl(\frac{\log{p_{1}}}{\log{X}},\dots,\frac{\log{p_{\ell}}}{\log{X}}\Bigr)\in\mathcal{S},\\
0,&\text{otherwise.}\end{cases}\end{aligned}$$

We see that $\mathbf{1}_{\mathcal{S}}$ and $\tilde{\mathbf{1}}_{\mathcal{S}}$ differ in that the denominators of the fractions are $\log{n}$ and $\log{X}$ respectively.

We cover $[\eta,1]^{\ell-1}$ by $O(\delta^{-(\ell-1)})$ disjoint hypercubes $\mathcal{C}(\mathbf{a},\delta)$ of side length $\delta$ (for example, we can take all $\mathbf{a}\in\{0,\delta,2\delta,\dots,\lceil\delta^{-1}\rceil\delta\}^{\ell-1}$). Let $\overline{\mathcal{R}}\subseteq[\eta,1]^{\ell-1}$ denote the projection of $\mathcal{R}$ onto the first $\ell-1$ coordinates (which is also a closed convex polytope). We see that if $n\in[X^{1-\delta^{2}},X]$ then $\log{n}$ and $\log{X}$ differ by a factor of at most $1-\delta^{2}$. In particular, if $\log{p_{j}}/\log{X}\in[a_{j},a_{j}+\delta]$ then certainly $\log{p_{j}}/\log{n}\in[a_{j},a_{j}+2\delta]$. This means that if $\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}$ and $\log{p_{j}}/\log{X}\in[a_{j},a_{j}+\delta]$ for all $j\leq\ell-1$, then $\mathbf{1}_{\mathcal{R}}(p_{1}\cdots p_{\ell})=1$ for all $p_{\ell}\in[X^{1-\delta^{2}}/p_{1}\cdots p_{\ell-1},X/p_{1}\cdots p_{\ell-1}]$. Thus for $n\in[X^{1-\delta^{2}},X]$

$$\mathbf{1}_{\mathcal{R}}(n)\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)=\begin{cases}0,\qquad&\text{if $\overline{\mathcal{R}}\cap\mathcal{C}(\mathbf{a};2\delta)=\emptyset$},\\
\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n),&\text{if $\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}$},\\
O(\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)),&\text{otherwise}.\end{cases} \tag{9.2}$$

If $\mathcal{C}(\mathbf{a};2\delta)\cap\overline{\mathcal{R}}\neq\emptyset$ but $\mathcal{C}(\mathbf{a};2\delta)\not\subseteq\overline{\mathcal{R}}$ then $\mathcal{C}(\mathbf{a};2\delta)$ intersects the boundary $\partial\overline{\mathcal{R}}$ of $\overline{\mathcal{R}}$.

Since $\mathbf{1}_{\mathcal{R}}(n)$ is supported on $n$ with $\ell$ prime factors all at least $n^{\eta}$, if $n=p_{1}\cdots p_{\ell}\geq X^{1-\delta^{2}}$ and $\mathbf{1}_{\mathcal{R}}(n)=1$ then there is an $\mathbf{a}$ with $a_{i}\geq\eta/2$ such that $\tilde{\mathbf{1}}_{\mathcal{C}(\mathbf{a};\delta)}(p_{1}\cdots p_{\ell-1})=1$. Moreover, since $n\geq X^{1-\delta^{2}}$ we have $p_{\ell}\geq X^{1-\delta^{2}}/p_{1}\cdots p_{\ell-1}\geq X^{1-\sum_{i=1}^{\ell-1}a_{i}-\ell\delta}$, so in fact $\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)=1$. Since the cubes are disjoint, this happens for exactly one choice of $\mathbf{a}$. Therefore we have for any $n\in[X^{1-\delta^{2}},X]$

$$\mathbf{1}_{\mathcal{R}}(n)=\sum_{\mathbf{a}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\mathbf{1}_{\mathcal{R}}(n).$$

Using this with (9.2) to split the summation over hypercubes $\mathcal{C}$, we find

$$\begin{aligned}&\Bigl|\sum_{\begin{subarray}{c}m\in\mathcal{A}\\
X^{1-\delta^{2}}<m<X\end{subarray}}\mathbf{1}_{\mathcal{R}}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{X^{1-\delta^{2}}<n<X}\mathbf{1}_{\mathcal{R}}(n)\Bigr|\\ &\leq\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}\end{subarray}}\Bigl|\sum_{\begin{subarray}{c}m\in\mathcal{A}\\
X^{1-\delta^{2}}<m<X\end{subarray}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{X^{1-\delta^{2}}<n<X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr|\\ &\quad+\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\cap\partial\overline{\mathcal{R}}\neq\emptyset\end{subarray}}O\Bigl(\sum_{\begin{subarray}{c}m\in\mathcal{A}\\
X^{1-\delta^{2}}<m<X\end{subarray}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)+\sum_{X^{1-\delta^{2}}<n<X}\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr).\end{aligned}$$

Re-inserting terms with $m\leq X^{1-\delta^{2}}$ and $n\leq X^{1-\delta^{2}}$, we obtain

$$\begin{align*}\Bigl|\sum_{m\in\mathcal{A}}\mathbf{1}_{\mathcal{R}}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}&\sum_{n<X}\mathbf{1}_{\mathcal{R}}(n)\Bigr|\leq\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}\end{subarray}}\Bigl|\sum_{m\in\mathcal{A}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr|\\ &\qquad+\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\cap\partial\overline{\mathcal{R}}\neq\emptyset\end{subarray}}O\Bigl(\sum_{m\in\mathcal{A}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)+\sum_{n<X}\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr)\\ &\qquad+O\Bigl(\sum_{\begin{subarray}{c}m\in\mathcal{A}\\
m\leq X^{1-\delta^{2}}\end{subarray}}1\Bigr)+O\Bigl(\frac{\#\mathcal{A}}{X}\sum_{n\leq X^{1-\delta^{2}}}1\Bigr). \tag{9.3}\end{align*}$$

The final two terms above satisfy

$$\sum_{\begin{subarray}{c}m\in\mathcal{A}\\
m\leq X^{1-\delta^{2}}\end{subarray}}1+\kappa_{\mathcal{A}}\frac{\#\mathcal{A}}{X}\sum_{n\leq X^{1-\delta^{2}}}1\ll\#\mathcal{A}^{1-\delta^{2}}+\frac{\#\mathcal{A}}{X^{\delta^{2}}}\ll\frac{\delta\#\mathcal{A}}{\log{X}}. \tag{9.4}$$

We now consider the contribution to (9.3) from $\mathcal{C}(\mathbf{a};2\delta)\cap\partial\overline{\mathcal{R}}\neq\emptyset$. Since $\mathcal{R}\subseteq[\eta,1]^{\ell}$, we must have $a_{i}\geq\eta/2$ and since the coordinates of points in $\mathcal{R}$ sum to 1 we also have $\sum_{i=1}^{\ell-1}a_{i}\leq 1-\eta/2$. Since $\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)$ and $\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)$ have the same support, which is restricted to integers with no factor less than $X^{\eta/4}$, we have $\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\ll_{\eta}(\log{X})^{-\ell}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)$. Thus we have

$$\begin{align*}\sum_{m\in\mathcal{A}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)&+\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\\ &\ll_{\eta}\frac{1}{(\log{X})^{\ell}}\Bigl(\sum_{m\in\mathcal{A}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)+\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr)\\ &\leq\frac{1}{(\log{X})^{\ell}}\Bigl|\sum_{m\in\mathcal{A}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr|\\ &\qquad+\frac{2}{(\log{X})^{\ell}}\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n). \tag{9.5}\end{align*}$$

Here we used the triangle inequality in the final line. By the prime number theorem, for any choice of $\mathbf{a}\in[0,2]^{\ell-1}$ we have

$$\begin{aligned}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)&\leq\sum_{\begin{subarray}{c}p_{1},\dots,p_{\ell-1}\\
p_{i}\in(X^{a_{i}},X^{a_{i}+\delta}]\end{subarray}}\Bigl(\prod_{i=1}^{\ell-1}\log{p_{i}}\Bigr)\sum_{p_{\ell}<X/p_{1}\cdots p_{\ell-1}}\log{p_{\ell}}\\ &\ll X\sum_{\begin{subarray}{c}p_{1},\dots,p_{\ell-1}\\
p_{i}\in(X^{a_{i}},X^{a_{i}+\delta}]\end{subarray}}\prod_{i=1}^{\ell-1}\frac{\log{p_{i}}}{p_{i}}\\ &\ll\delta^{\ell-1}X(\log{X})^{\ell-1}.\end{aligned}$$

Since $\mathcal{R}$ is a closed convex polytope, so is $\overline{\mathcal{R}}\subseteq\mathbb{R}^{\ell-1}$. Therefore there are $O_{\mathcal{R}}(\delta^{-(\ell-2)})$ hypercubes $\mathcal{C}(\mathbf{a};2\delta)$ which intersect $\partial\overline{\mathcal{R}}$. Thus the contribution to (9.3) from the final term of (9.5) is

$$\begin{align*}\ll\frac{\#\mathcal{A}}{X(\log{X})^{\ell}}\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\cap\partial\overline{\mathcal{R}}\neq\emptyset\end{subarray}}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)&\ll\frac{\delta^{\ell-1}\#\mathcal{A}}{\log{X}}\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\cap\partial\overline{\mathcal{R}}\neq\emptyset\end{subarray}}1\\ &\ll_{\mathcal{R}}\frac{\delta\#\mathcal{A}}{\log{X}}. \tag{9.6}\end{align*}$$

We now consider the terms with $\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}$. Since $\mathcal{R}\subseteq\mathcal{Q}_{\ell}(\eta)$, if $\mathbf{e}\in\mathcal{R}$ then $e_{1}\leq\dots\leq e_{\ell}$, so if $\mathbf{e}^{\prime}\in\overline{\mathcal{R}}$ then $e_{1}^{\prime}\leq\dots\leq e_{\ell-1}^{\prime}$. Therefore, since $\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}$,

$$a_{j}+\delta<a_{j+1}\text{ for }j\in\{1,\dots,\ell-2\}. \tag{9.7}$$

Since $\sum_{i=1}^{\ell}e_{i}=1$ and $e_{\ell-1}\leq e_{\ell}$ for $\mathbf{e}\in\mathcal{R}$, if $\mathbf{e}^{\prime}\in\overline{\mathcal{R}}$ then $e_{\ell-1}^{\prime}\leq 1-\sum_{i=1}^{\ell-1}e_{i}^{\prime}$. Therefore, since $(a_{1}+2\delta,\dots,a_{\ell-1}+2\delta)\in\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}$, we have

$$a_{\ell-1}+2\delta\leq 1-\sum_{i=1}^{\ell-1}a_{i}-(2\ell-2)\delta\leq 1-\sum_{i=1}^{\ell-1}a_{i}-\ell\delta. \tag{9.8}$$

Together (9.7) and (9.8) imply that at most one term occurs in the summation in $\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}$. Thus for such $\mathcal{C}(\mathbf{a};2\delta)$, since the coordinates are localized, we have

$$\begin{align*}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)&=\frac{(1+O_{\eta}(\delta))\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)}{(1-\sum_{i=1}^{\ell-1}a_{i})(\prod_{i=1}^{\ell-1}a_{i})(\log{X})^{\ell}}\\ &=\frac{\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)}{(1-\sum_{i=1}^{\ell-1}a_{i})(\prod_{i=1}^{\ell-1}a_{i})(\log{X})^{\ell}}+O_{\eta}(\delta\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)). \tag{9.9}\end{align*}$$

Thus

$$\begin{align*}\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}\end{subarray}}&\Bigl|\sum_{m\in\mathcal{A}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr|\\ &\ll_{\eta}\frac{1}{(\log{X})^{\ell}}\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}\end{subarray}}\Bigl|\sum_{m\in\mathcal{A}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)-\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr|\\ &\qquad+\delta\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}\end{subarray}}\Bigl(\sum_{m\in\mathcal{A}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)+\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr). \tag{9.10}\end{align*}$$

Since any $n=p_{1}\cdots p_{\ell}$ contributing to the second term above is counted at most once and has all prime factors at least $X^{\eta/4}$, we have

$$\begin{align*}\delta\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\subseteq\overline{\mathcal{R}}\end{subarray}}\Bigl(\sum_{m\in\mathcal{A}}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)+\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{X}\sum_{n<X}\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr)&\ll\delta S(\mathcal{A},X^{\eta/4})+\delta\frac{\#\mathcal{A}}{X}S(\mathcal{B},X^{\eta/4})\\ &\ll_{\eta}\frac{\delta\#\mathcal{A}}{\log{X}}. \tag{9.11}\end{align*}$$

Here we used Lemma 7.4 and (5.2) in the final line. Combining (9.4), (9.5), (9.6), (9.10) and (9.11), we find (9.3) is bounded by

$$\ll_{\eta}\frac{1}{(\log{X})^{\ell}}\sum_{\begin{subarray}{c}\mathbf{a}\\
\mathcal{C}(\mathbf{a};2\delta)\cap\overline{\mathcal{R}}\neq\emptyset\end{subarray}}\Bigl|\sum_{m\in\mathcal{A}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)-\kappa_{\mathcal{A}}\frac{\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)\Bigr|+\frac{\delta\#\mathcal{A}}{\log{X}}.$$

Thus to establish Proposition 7.2 it is sufficient to show that for any $A>0$, we have

$$\sum_{\begin{subarray}{c}m\in\mathcal{A}\end{subarray}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)=\frac{\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)+O_{A,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{A}}\Bigr), \tag{9.12}$$

uniformly for every hypercube $\mathcal{C}(\mathbf{a};\delta)$ of side length $\delta$ with $\mathcal{C}(\mathbf{a};2\delta)\cap\overline{\mathcal{R}}\neq\emptyset$.

Since $\sum_{i\in\mathcal{I}}e_{i}\in[9/25+\epsilon,17/40-\epsilon]$ if $\mathbf{e}\in\mathcal{R}$, by taking $\mathcal{J}=\mathcal{I}$ or $\mathcal{J}=\{1,\dots,\ell\}\backslash\mathcal{I}$, we must have that $\sum_{i\in\mathcal{J}}a_{j}\in[9/25+\epsilon/2,17/40-\epsilon/2]\cup[23/40+\epsilon/2,16/25-\epsilon/2]$ for some $\mathcal{J}\subseteq\{1,\dots,\ell-1\}$ for any $\mathbf{a}$ such that $\mathcal{C}(\mathbf{a};2\delta)\cap\mathcal{R}\neq\emptyset$. Since $\mathcal{R}\subseteq[\eta,1]^{\ell}$, we have $\min_{i}a_{i}\geq\eta/2$ and $\sum_{i=1}^{\ell-1}a_{i}<1-\eta/2$ if $\mathcal{C}(\mathbf{a};2\delta)\cap\mathcal{R}\neq\emptyset$. Thus all hypercubes under consideration satisfy the assumptions on $\mathcal{R}_{X}$ of Propositions 9.1-9.3.

By Fourier expansion we have

$$\sum_{m\in\mathcal{A}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)=\frac{1}{X}\sum_{0\leq b<X}S_{\mathcal{A}}\Bigl(\frac{b}{X}\Bigr)S_{\mathcal{C}^{+}(\mathbf{a};\delta)}\Bigl(\frac{-b}{X}\Bigr).$$

We split the summation over $b$ into the sets $\mathcal{M}$, $[0,X)\backslash(\mathcal{E}\cup\mathcal{M})$ and $\mathcal{E}\backslash\mathcal{M}$, where $\mathcal{M}$ is as given by Proposition 9.1, and $\mathcal{E}$ is the set who existence is asserted by Proposition 9.2. We then apply Propositions 9.1, 9.2 and 9.3 respectively to each set in turn. Let $H_{\mathcal{C}^{+}}(\theta)=S_{\mathcal{A}}(\theta)S_{\mathcal{C}^{+}(\mathbf{a};\delta)}(-\theta)$. For $C$ in the definition of $\mathcal{M}$ sufficiently large in terms of $A$ and $\eta$, this gives

$$\begin{aligned}\sum_{m\in\mathcal{A}}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m)&=\frac{1}{X}\sum_{b\in\mathcal{M}}H_{\mathcal{C}^{+}}\Bigl(\frac{b}{X}\Bigr)+\frac{1}{X}\sum_{b\notin\mathcal{E}\cup\mathcal{M}}H_{\mathcal{C}^{+}}\Bigl(\frac{b}{X}\Bigr)+\frac{1}{X}\sum_{\begin{subarray}{c}b\in\mathcal{E}\\
b\notin\mathcal{M}\end{subarray}}H_{\mathcal{C}^{+}}\Bigl(\frac{b}{X}\Bigr)\\ &=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)+O_{A,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{A}}\Bigr).\end{aligned}$$

This gives (9.12), and hence completes the proof of Proposition 7.2. ∎

Since Lemma 7.4 follows from Proposition 7.1, which in turn follows from Lemmas 8.1 and 8.2, we are left to establish Lemma 8.1, Lemma 8.2, Proposition 9.1, Proposition 9.2 and Proposition 9.3.

## 10. Fourier Estimates

In this section we collect various distributional bounds on the Fourier transform

$$S_{\mathcal{A}}(\theta)=\sum_{a\in\mathcal{A}}e(a\theta),$$

which will underpin our later analysis. In particular, we establish Lemma 8.1 and Lemma 8.2, as well as several other related estimates. Specifically, Lemma 8.1 is a special case of Lemma 10.5, and Lemma 8.2 is the same as Lemma 10.1.

We recall our normalized version of $S_{\mathcal{A}}(\theta)$ from (3.1)

$$F_{Y}(\theta)=Y^{-\log{9}/\log{10}}\Bigl|\sum_{n<Y}\mathbf{1}_{\mathcal{A}_{1}}(n)e(n\theta)\Bigr|.$$

We recall that we assume $Y$ is an integral power of ten whenever we encounter $F_{Y}$ to avoid some unimportant technicalities. In particular,

$$F_{Y}(\theta)\leq 1 \tag{10.1}$$

for all $\theta$ and $Y$. The key property of $F_{Y}$ which we exploit is that it has an exceptionally nice product form. If $Y=10^{k}$, then letting $n=\sum_{i=0}^{k-1}n_{i}10^{i}$ have decimal digits $n_{k-1},\dots,n_{0}$, we find

$$\begin{align*}F_{Y}(\theta)&=\frac{1}{9^{k}}\Bigl|\sum_{n_{0},\dots,n_{k-1}\in\{0,\dots,9\}\backslash\{a_{0}\}}e\Bigl(\sum_{i=0}^{k-1}n_{i}10^{i}\theta\Bigr)\Bigr|\\ &=\prod_{i=0}^{k-1}\frac{1}{9}\Bigl|\sum_{n_{i}\in\{0,\dots,9\}\backslash\{a_{0}\}}e(n_{i}10^{i}\theta)\Bigr|\\ &=\prod_{i=1}^{k}\frac{1}{9}\Bigl|\frac{e(10^{i}\theta)-1}{e(10^{i-1}\theta)-1}-e(a_{0}10^{i-1}\theta)\Bigr|. \tag{10.2}\end{align*}$$

We note that $F_{Y}$ is periodic modulo 1, and that the above product formula gives the identity

$$F_{UV}(\theta)=F_{U}(\theta)F_{V}(U\theta). \tag{10.3}$$

(We recall that we assume that $U$ and $V$ are both powers of 10 in such a statement.)

**Lemma 10.1 ($\ell^{\infty}$ bound, Lemma 8.2 restated).** Let $q<Y^{1/3}$ be of the form $q=q_{1}q_{2}$ with $(q_{1},10)=1$ and $q_{1}>1$, and let $|\eta|<Y^{-2/3}/2$. Then for any integer $a$ coprime with $q$ we have

$$F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)\ll\exp\Bigl(-c\frac{\log{Y}}{\log{q}}\Bigr)$$

for some absolute constant $c>0$.

*Proof.* From the bounds coming from truncated Taylor expansions, we have that

$$\begin{aligned}|e(n\theta)+e((n+1)\theta)|^{2}=2+2\cos(2\pi\|\theta\|)&\leq 4-4\pi^{2}\|\theta\|^{2}+4\pi^{4}\|\theta\|^{4}/3\\ &\leq 4-4\|\theta\|^{2}\leq 4\exp(-\|\theta\|^{2}).\end{aligned}$$

We recall that $\|\cdot\|$ denotes the distance to the nearest integer. This implies that

$$\Bigl|\sum_{n_{i}\in\{0,\dots,9\}\backslash\{a_{0}\}}e(n_{i}\theta)\Bigr|\leq 7+2\exp(-\|\theta\|^{2}/2)\leq 9\exp\Bigl(-\frac{\|\theta\|^{2}}{20}\Bigr).$$

For the final inequality we used the convexity of $\exp(-x^{2})$. We substitute this bound into our expression (10.2) for $F_{Y}$, which gives for $Y=10^{k}$

$$\begin{aligned}F_{Y}(t)&=\prod_{i=0}^{k-1}\frac{1}{9}\Bigl|\sum_{n_{i}\in\{0,\dots,9\}\backslash\{a_{0}\}}e(n_{i}10^{i}t)\Bigr|\\ &\leq\exp\Bigl(-\frac{1}{20}\sum_{i=0}^{k-1}\|10^{i}t\|^{2}\Bigr).\end{aligned}$$

If $t=a/q_{1}q_{2}$ with $q_{1}>1$, $(q_{1},10)=1$ and $(a,q_{1})=1$, then $\|10^{i}t\|\geq 1/q_{1}q_{2}$ for all $i$. Similarly, if $t=a/q_{1}q_{2}+\eta$ with $a,q_{1},q_{2}$ as above, with $|\eta|<Y^{-2/3}/2$ and with $q=q_{1}q_{2}<Y^{1/3}$ then for $i\leq k/3$ we have $\|10^{i}t\|\geq 1/q-10^{i}|\eta|\geq 1/2q$. However, if $\|10^{i}t\|<1/20$ then $\|10^{i+1}t\|=10\|10^{i}t\|$. Thus, for any interval $\mathcal{I}\subseteq[0,k/3]$ of length $\log{q}/\log{10}$, there must be some integer $i\in\mathcal{I}$ such that $\|10^{i}(a/q+\eta)\|>1/200$. This implies that

$$\sum_{i=0}^{k}\Bigl\|10^{i}\Bigl(\frac{a}{q}+\eta\Bigr)\Bigr\|^{2}\geq\frac{1}{10^{5}}\Bigl\lfloor\frac{\log{Y}}{3\log{q}}\Bigr\rfloor.$$

Substituting this into the bound for $F$, and recalling we assume $q<Y^{1/3}$ gives the result. ∎

**Lemma 10.2 (Markov moment bound).** Let $J$ be a positive integer. Let $\lambda_{t,J}$ be the largest eigenvalue of the $10^{J}\times 10^{J}$ matrix $M_{t}$, given by

$$(M_{t})_{i,j}=\begin{cases}G(a_{1},\dots,a_{J+1})^{t},&\text{if }i-1=\sum_{\ell=1}^{J}a_{\ell+1}10^{\ell-1},\,j-1=\sum_{\ell=1}^{J}a_{\ell}10^{\ell-1}\\
&\text{ for some }a_{1},\dots,a_{J+1}\in\{0,\dots 9\},\\
0,&\text{otherwise,}\end{cases}$$

where

$$G(t_{0},\dots,t_{J})=\sup_{|\gamma|\leq 10^{-J-1}}\frac{1}{9}\Bigl|\frac{e(\sum_{j=0}^{J}t_{j}10^{-j}+10\gamma)-1}{e(\sum_{j=0}^{J}t_{j}10^{-j-1}+\gamma)-1}-e\Bigl(\sum_{j=0}^{J}\frac{a_{0}t_{j}}{10^{j+1}}+a_{0}\gamma\Bigr)\Bigr|.$$

Then we have that

$$\sum_{0\leq a<10^{k}}F_{10^{k}}\Bigl(\frac{a}{10^{k}}\Bigr)^{t}\ll_{J,t}\lambda_{t,J}^{k}.$$

*Proof.* We recall the product formula (10.3) with $Y=10^{k}$

$$F_{Y}(\theta)=\prod_{i=1}^{k}\frac{1}{9}\Bigl|\frac{e(10^{i}\theta)-1}{e(10^{i-1}\theta)-1}-e(a_{0}10^{i-1}\theta)\Bigr|,$$

where we interpret the term in parentheses as $9$ if $\|10^{i-1}\theta\|=0$. Writing $\theta=\sum_{i=1}^{k}t_{i}10^{-i}$ for $t_{i}\in\{0,\dots,9\}$, we see that the $(k-j)^{th}$ term in the product depends only on $t_{k-j},\dots,t_{k}$. Moreover, the value of the term is mainly dependent on the first few of these digits by continuity. Thus we may approximate the absolute value of $F_{Y}(\theta)$ by a product where the $j^{th}$ term depends only on $t_{j},\dots,t_{j+J}$ for some constant $J$. Explicitly, we have

$$\begin{aligned}F_{Y}\Bigl(\sum_{i=1}^{k}\frac{t_{i}}{10^{i}}\Bigr)&\leq\prod_{i=1}^{k}\sup_{|\gamma|\leq 10^{-J-1}}\frac{1}{9}\Bigl|\frac{e(\sum_{j=0}^{J}\frac{t_{i+j}}{10^{j}}+10\gamma)-1}{e(\sum_{j=0}^{J}\frac{t_{i+j}}{10^{j+1}}+\gamma)-1}-e\Bigl(a_{0}\sum_{j=0}^{J}\frac{t_{i+j}}{10^{j+1}}+a_{0}\gamma\Bigr)\Bigr|\\ &=\prod_{i=1}^{k}G(t_{i},\dots,t_{i+J}),\end{aligned}$$

where we put $t_{j}=0$ for $j>k$.

With this formulation we can interpret the above bound in terms of the probability of a walk on $\{0,\dots,9,\infty\}^{k}$. Let $t\in\mathbb{R}$ be given. Consider an order-$J$ Markov chain $X_{1},X_{2},\dots$ where for $a,a_{1},\dots,a_{n}\in\{0,\dots,9\}$ we have for $n>J$

$$\mathbb{P}(X_{n}=a|X_{n-i}=a_{i}\text{ for }1\leq i\leq J)=cG(a,a_{1},a_{2},\dots,a_{J})^{t}$$

for some suitably small constant $c$ (so that the probability that $X_{n}\in\{0,\dots,9\}$ is less than 1). To make this a genuine Markov chain we choose the probability that $X_{n}=\infty$ given $X_{n-1},\dots,X_{n-J}$ to be such that the probabilities add up to 1, and if $X_{n}=\infty$ then we have that $X_{n+1}=\infty$ with probability 1.

Then we have that

$$F_{Y}\Bigl(\sum_{i=1}^{k}\frac{a_{i}}{10^{i-1}}\Bigr)^{t}\leq c^{-k}\mathbb{P}(X_{i}=a_{k+J+1-i}\text{ for }J<i\leq k+J|X_{1}=\dots=X_{J}=0).$$

The sum (over all paths in $\{0,\dots,9\}^{k}$) of the probabilities of paths is a linear combination of the entries in the $k^{th}$ power of the transition matrix restricted to $\{0,\dots,9\}$. Thus such a moment estimate is a linear combination of the $k^{th}$ power of the eigenvalues of this matrix. This allows us to estimate any moment of $F_{Y}(a/Y)$ over $a\in[0,Y)$ uniformly for all $k$ by performing a finite eigenvalue calculation. In particular, this gives us a (arbitrarily good as $J$ increases) numerical approximation to the distribution function of $F_{Y}$.

Explicitly, let $M_{t}$ be the $10^{J}\times 10^{J}$ matrix given by

$$(M_{t})_{i,j}=\begin{cases}G(a_{1},\dots,a_{J+1})^{t},&\text{if }i-1=\sum_{\ell=1}^{J}a_{\ell+1}10^{\ell-1},\,j-1=\sum_{\ell=1}^{J}a_{\ell}10^{\ell-1}\\
&\text{ for some }a_{1},\dots,a_{J+1}\in\{0,\dots,9\},\\
0,&\text{otherwise,}\end{cases}$$

and let $\lambda_{t,J}$ be the absolute value of the largest eigenvalue of $M_{t}$. Since $G(t_{1},\dots,t_{J+1})>0$ for all $t_{1},\dots,t_{J+1}$, we have that $M_{t}$ is irreducible, and so each eigenspace corresponding to an eigenvalue of modulus $\lambda_{t,J}$ has dimension 1 by the Perron-Frobenius Theorem. Let $(M_{t})_{i,j}=m_{i,j}$. By expanding out the $k^{th}$ power, we have

$$(M_{t}^{k})_{i,j}=\sum_{i_{1},\dots,i_{k-1}\in\{0,\dots,10^{J}-1\}}m_{i,i_{1}}m_{i_{1},i_{2}}\cdots m_{i_{k-1},j}.$$

We recall that $m_{i,j}=0$ unless there is $a_{1},\dots,a_{J+1}\in\{0,\dots,9\}$ such that

$$\begin{aligned}i-1&=a_{2}+10a_{3}+\dots+10^{J-1}a_{J+1},\\ j-1&=a_{1}+10a_{2}+\dots+10^{J-1}a_{J}.\end{aligned}$$

Thus the product $m_{i,i_{1}}m_{i_{1},i_{2}}\cdots m_{i_{k-1},j}$ is non-zero only if there are $a_{1},\dots,a_{k+J}\in\{0,\dots,9\}$ such that

$$\begin{aligned}j-1&=a_{1}+10a_{2}+\dots+10^{J-1}a_{J},\\ i_{k-1}-1&=a_{2}+10a_{3}+\dots+10^{J-1}a_{J+1},\\ i_{1}-1&=a_{k}+10a_{k+1}+\dots+10^{J-1}a_{J+k-1},\\ i-1&=a_{k+1}+10a_{k=2}+\dots+10^{J-1}a_{J+k}.\end{aligned}$$

If this is the case then we have

$$m_{i,i_{1}}m_{i_{1},i_{2}}\cdots m_{i_{k-1},j}=\prod_{i=1}^{k}G(a_{i},a_{i+1},\dots,a_{i+J})^{t}.$$

Thus, fixing $i=1$ so that $a_{k+1}=\dots=a_{J+k}=0$, and summing over $j$, we have that

$$\begin{aligned}\sum_{j=0}^{10^{J}-1}(M_{t}^{k})_{1,j}&=\sum_{i_{1},\dots,i_{k-1},j\in\{0,\dots,10^{J}-1\}}m_{1,i_{1}}m_{i_{1},i_{2}}\cdots m_{i_{k-1},j}\\ &=\sum_{\begin{subarray}{c}a_{1},\dots,a_{k}\in\{0,\dots,9\}\\
a_{k+1}=\dots=a_{k+J}=0\end{subarray}}G(a_{1},\dots,a_{J+1})^{t}\cdots G(a_{k},\dots,a_{k+J})^{t}\\ &\geq\sum_{a=0}^{10^{k}-1}F_{Y}\Bigl(\frac{a}{10^{k}}\Bigr)^{t}.\end{aligned}$$

On the other hand, by the eigenvalue expansion of $M_{t}$, we have

$$\sum_{j=0}^{10^{J}-1}(M_{t}^{k})_{1,j}\ll_{t,J}\lambda_{t,J}^{k}.$$

This gives the result. ∎

**Lemma 10.3 ($\ell^{1}$ bound).** We have for any $k\in\mathbb{N}$

$$\sum_{\mathbf{t}\in\{0,\dots,9\}^{k}}\prod_{i=1}^{k}G(t_{i},\dots,t_{i+4})\ll 10^{27k/77}.$$

In particular, we have for $Y_{1}\asymp Y_{2}\asymp Y_{3}$

$$\sup_{\beta\in\mathbb{R}}\sum_{a<Y_{1}}F_{Y_{2}}\Bigl(\beta+\frac{a}{Y_{3}}\Bigr)\ll Y_{1}^{27/77},$$

and

$$\int_{0}^{1}F_{Y}(t)dt\ll\frac{1}{Y^{50/77}}.$$

Here $27/77\approx 0.35$ is slightly larger than 1/3, and $50/77\approx 0.65$.

*Proof.* This follows from Lemma 10.2 and a numerical bound on $\lambda_{1,4}$. Specifically, by Lemma 10.2 taking $J=4$ we find

$$\sum_{\mathbf{t}\in\{0,\dots,9\}^{k}}\prod_{i=1}^{k-4}G(t_{i},\dots,t_{i+J})\leq\sum_{j}(M_{1}^{k-4})_{1,j}\ll\lambda_{1,4}^{k}. \tag{10.4}$$

A numerical calculation[^2] reveals that

$$\lambda_{1,4}<2.24190<10^{27/77} \tag{10.5}$$

for all choices of $a_{0}\in\{0,\dots,9\}$. Thus, letting $Y=10^{k}$ we have $\lambda_{1,4}^{k}<Y^{27/77}$, which gives the first result.

For the second bound, let $U_{1}=\max(1,Y_{3}/Y_{2})$. Since $Y_{3}\asymp Y_{2}$, we have $U_{1}\ll 1$. Any $a<Y_{1}$ can be written as $a=a_{1}+U_{1}a_{2}+Y_{3}a_{3}$ for some $0\leq a_{1}<U_{1}\ll 1$, $0\leq a_{2}<Y_{3}/U_{1}=\min(Y_{3},Y_{2})$ and $0\leq a_{3}<Y_{1}/Y_{3}\ll 1$. Since there are $O(1)$ choices of $a_{1},a_{3}$ and these can be absorbed into the supremum over $\beta$, we see that it suffices to show

$$\sup_{\beta\in\mathbb{R}}\sum_{a_{2}<\min(Y_{2},Y_{3})}F_{Y_{2}}\Bigl(\beta+\frac{a_{2}}{Y_{2}}\Bigr)\ll Y_{2}^{27/77}.$$

Since $F_{Y_{2}}\geq 0$ we can extend the summation to $a_{2}<Y_{2}$. Thus without loss of generality we may assume that $Y_{1}=Y_{2}=Y_{3}=Y=10^{k}$. We see that

$$\begin{align*}F_{Y}\Bigl(\sum_{i=1}^{k}\frac{t_{i}}{10^{i}}+\eta\Bigr)&\leq\prod_{i=1}^{k-4}\Bigl(G(t_{i},\dots,t_{i+4})+O(10^{i-1}\eta)\Bigr)\\ &=(1+O_{J}(Y\eta))\prod_{i=1}^{k-4}G(t_{i},\dots,t_{i+4}). \tag{10.6}\end{align*}$$

Here we used the fact that $G(t_{i},\dots,t_{i+4})$ is bounded away from 0 for all $t_{1},\dots,t_{k}\in\{0,\dots,9\}$ since it is the maximal absolute value of a trigonometric polynomial over an interval. Since $F$ is periodic modulo 1 we see that

$$\sup_{\beta\in\mathbb{R}}\sum_{\mathbf{t}\in\{0,\dots,9\}^{k}}F_{Y}\Bigl(\sum_{i=1}^{k}\frac{t_{i}}{10^{i}}+\beta\Bigr)=\sup_{\eta\in[0,Y^{-1}]}\sum_{\mathbf{t}\in\{0,\dots,9\}^{k}}F_{Y}\Bigl(\sum_{i=1}^{k}\frac{t_{i}}{10^{i}}+\eta\Bigr),$$

and so the second bound of the lemma follows from (10.6), (10.4) and (10.5) on letting $a=\sum_{i=1}^{k}t_{i}/10^{i}$. For the final bound we integrate (10.6) over $\eta\in[0,Y^{-1}]$ and sum over $t_{1},\dots,t_{k}\in\{0,\dots,9\}$, giving

$$\begin{aligned}\int_{0}^{1}F_{Y}(t)dt&=\sum_{a=0}^{Y-1}\int_{0}^{1/Y}F_{Y}(a/Y+\eta)d\eta\\ &\ll\frac{1}{Y}\sum_{\mathbf{t}\in\{0,\dots,9\}^{k}}\prod_{i=1}^{k-4}G(t_{i},\dots,t_{i+4})\\ &\ll\frac{1}{Y^{50/77}}.\qed\end{aligned}$$

**Lemma 10.4 ($235/154^{th}$ moment bound).** We have that

$$\#\Bigl\{0\leq a<Y:\,F_{Y}\Bigl(\frac{a}{Y}\Bigr)\sim\frac{1}{B}\Bigr\}\ll B^{235/154}Y^{59/433}.$$

Here $235/154\approx 1.5$ and $59/433\approx 0.14$. We recall that $n\sim X$ means that $X/10<n\leq X$.

*Proof.* This follows from Lemma 10.2 and a numerical bound for $\lambda_{235/154,4}$. Explicitly, we take $J=4$ and $Y=10^{k}$. By Lemma 10.2 we have

$$\begin{aligned}\#\Bigl\{0\leq a<Y:\,F_{Y}\Bigl(\frac{a}{Y}\Bigr)\sim\frac{1}{B}\Bigr\}&\leq B^{235/154}\sum_{0\leq a<Y}F_{Y}\Bigl(\frac{a}{Y}\Bigr)^{235/154}\\ &\ll B^{235/154}\lambda_{235/154,4}^{k}.\end{aligned}$$

A numerical calculation[^3] reveals that

$$\lambda_{235/154,4}<1.36854<10^{59/433},$$

for all choices of $a_{0}\in\{0,\dots,9\}$. Substituting this in the bound above gives the result. ∎

**Lemma 10.5 (Large sieve estimates).** We have

$$\begin{aligned}\sup_{\beta\in\mathbb{R}}\sum_{a\leq q}\sup_{|\eta|<\delta}F_{Y}\Bigl(\frac{a}{q}+\beta+\eta\Bigr)&\ll\Bigl(1+\delta q\Bigr)\Bigl(q^{27/77}+\frac{q}{Y^{50/77}}\Bigr),\\ \sup_{\beta\in\mathbb{R}}\sum_{q\leq Q}\sum_{\begin{subarray}{c}0<a<q\\
(a,q)=1\end{subarray}}\sup_{|\eta|<\delta}F_{Y}\Bigl(\frac{a}{q}+\beta+\eta\Bigr)&\ll\Bigl(1+\delta Q^{2}\Bigr)\Bigl(Q^{54/77}+\frac{Q^{2}}{Y^{50/77}}\Bigr),\end{aligned}$$

and for any integer $d$, we have

$$\sup_{\beta\in\mathbb{R}}\sum_{\begin{subarray}{c}q\leq Q\\
d|q\end{subarray}}\sum_{\begin{subarray}{c}0<a<q\\
(a,q)=1\end{subarray}}\sup_{|\eta|<\delta}F_{Y}\Bigl(\frac{a}{q}+\beta+\eta\Bigr) \ll\Bigl(1+\frac{\delta Q^{2}}{d}\Bigr)\Bigl(\Bigl(\frac{Q^{2}}{d}\Bigr)^{27/77}+\frac{Q^{2}}{dY^{50/77}}\Bigr).$$

*Proof.* For each $a\leq q$, let $|\eta_{a}|$ maximize $F_{U}(a/q+\eta)$ over $|\eta|<\delta$. Since the fractions $a/q$ are all separated from one another by at least $1/q$, we have for any $t$

$$\#\Bigl\{a\leq q:\,\eta_{a}+\frac{a}{q}\in\Bigl[t-\frac{1}{2q},t+\frac{1}{2q}\Bigr]\Bigr\}\ll 1+q\delta.$$

Thus, considering $t=b/q-\beta$, we see that

$$\sum_{a\leq q}\sup_{|\eta|<\delta}F_{U}\Bigl(\frac{a}{q}+\beta+\eta\Bigr)\ll(1+q\delta)\sum_{b\leq q}\sup_{|\eta|\leq 1/2q}F_{U}\Bigl(\frac{b}{q}+\eta\Bigr). \tag{10.7}$$

We have that

$$F_{U}(t)=F_{U}(s)+\int_{s}^{t}F_{U}^{\prime}(v)dv.$$

Thus integrating over $s\in[t-\gamma,t+\gamma]$ for some $\gamma>0$, we have

$$F_{U}(t)\ll\frac{1}{\gamma}\int_{t-\gamma}^{t+\gamma}F_{U}(s)ds+\int_{t-\gamma}^{t+\gamma}|F_{U}^{\prime}(s)|ds.$$

This implies that

$$\sup_{|\eta|\leq\gamma}F_{U}(t+\eta)\ll\frac{1}{\gamma}\int_{t-2\gamma}^{t+2\gamma}F_{U}(s)ds+\int_{t-2\gamma}^{t+2\gamma}|F_{U}^{\prime}(s)|ds.$$

Taking $\gamma=1/2q$, we obtain

$$\begin{align*}\sum_{b\leq q}\sup_{|\eta|\leq 1/2q}F_{U}\Bigl(\frac{b}{q}+\eta\Bigr)&\ll\sum_{b\leq q}\Bigl(Q\int_{b/q-1/q}^{b/q+1/q}F_{U}(s)ds+\int_{b/q-1/q}^{b/q+1/q}|F^{\prime}_{U}(s)|ds\Bigr)\\ &\ll q\int_{0}^{1}F_{U}(t)dt+\int_{0}^{1}|F_{U}^{\prime}(t)|dt. \tag{10.8}\end{align*}$$

Writing $U=10^{u}$ and $n=\sum_{i=0}^{u-1}n_{i}10^{i}$, we see that

$$|F_{U}^{\prime}(t)|=\frac{2\pi}{9^{u}}\Bigl|\sum_{n<10^{u}}n\mathbf{1}_{\mathcal{A}}(n)e(nt)\Bigr|.$$

Writing $n=\sum_{j=0}^{u-1}n_{j}10^{j-1}$ and using the triangle inequality, we have

$$\begin{aligned}|F_{U}^{\prime}(t)|&\leq\frac{2\pi}{9^{u}}\sum_{j=0}^{u-1}10^{j}\Bigl|\sum_{0\leq n_{j}<10}n_{j}\mathbf{1}_{\mathcal{A}}(n_{j})e(n_{j}10^{j}t)\Bigr|\prod_{\begin{subarray}{c}0\leq i\leq u-1\\
i\neq j\end{subarray}}\Bigl|\sum_{0\leq n_{i}<10}\mathbf{1}_{\mathcal{A}}(n_{i})e(n_{i}10^{i}t)\Bigr|\\ &\ll\frac{10^{u}}{9^{u}}\sup_{j\leq u}\prod_{\begin{subarray}{c}0\leq i\leq u-1\\
i\neq j\end{subarray}}\Bigl|\sum_{0\leq n_{i}<10}\mathbf{1}_{\mathcal{A}}(n_{i})e(n_{i}10^{i}t)\Bigr|.\end{aligned}$$

We recall the function $G$ from Lemma 10.2. Since $G(t_{1},\dots,t_{1+J})$ is bounded away from 0, we see that for $\eta\ll U^{-1}$

$$\begin{aligned}\Bigl|F^{\prime}_{U}\Bigl(\sum_{i=1}^{u}\frac{t_{i}}{10^{i}}+\eta\Bigr)\Bigr|&\ll U\prod_{i=1}^{u}\Bigl(G(t_{i},\dots,t_{i+J})+O(10^{i}\eta)\Bigr)\\ &\ll(U+O(U^{2}\eta))\prod_{i=1}^{u}G(t_{i},\dots,t_{i+J}).\end{aligned}$$

Thus, integrating over $\eta\in[0,U^{-1}]$, taking $J=4$, and using Lemma 10.3, we obtain

$$\int_{0}^{1}|F^{\prime}_{U}(t)|dt\ll\sum_{\mathbf{t}\in\{0,\dots,9\}^{u}}\prod_{i=1}^{u}G(t_{i},\dots,t_{i+4})\ll U^{27/77}. \tag{10.9}$$

By Lemma 10.3 we have

$$\int_{0}^{1}F_{U}(t)dt\ll\frac{1}{U^{50/77}}. \tag{10.10}$$

Combining (10.10), (10.9), (10.8) and (10.7), we obtain

$$\sum_{a\leq q}\sup_{|\eta|<\delta}F_{U}\Bigl(\frac{a}{q}+\beta+\eta\Bigr)\ll\Bigl(1+\delta q\Bigr)\Bigl(U^{27/77}+\frac{q}{U^{50/77}}\Bigr).$$

Combining this with the trivial bound

$$F_{Y}(t)\leq F_{U}(t)$$

for $U\leq Y$, and choosing $U$ maximally subject to $U\leq q$ and $U\leq Y$ gives the first result of the lemma.

The other bounds follow from entirely analogous arguments. In particular we note that for $(a,q)=1$, $q<Q$, the numbers $a/q$ are separated from one another by $1/Q^{2}$, and those with $d|q$ are separated from each other by $d/Q^{2}$, so we have the equivalent of (10.7) with $\delta q$ replaced by $\delta Q^{2}$ or $\delta Q^{2}/d$ and $|\eta|\leq 1/2q$ replaced by $|\eta|\leq 1/2Q^{2}$ or $|\eta|\leq d/2Q^{2}$. ∎

**Lemma 10.6 (Hybrid Bounds).** Let $E\geq 1$. Then we have

$$\begin{aligned}\sum_{a\leq q}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)&\ll(qE)^{27/77}+\frac{qE}{Y^{50/77}},\\ \sum_{\begin{subarray}{c}q<Q\\
d|q\end{subarray}}\sum_{\begin{subarray}{c}a\leq q\\
(a,q)=1\end{subarray}}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)&\ll\Bigl(\frac{Q^{2}E}{d}\Bigr)^{27/77}+\frac{Q^{2}E}{dY^{50/77}}.\end{aligned}$$

In the above lemma, we emphasize that $a,q,d$ are all integers, bu the summation over $\eta$ is over real numbers which are well-spaced from the condition $Y(\eta+a/q)\in\mathbb{Z}$.

*Proof.* We first note that the summand $a/q+\eta$ runs through fractions $b/Y$ with $|b|\leq E+Y$ since we have the condition $(\eta+a/q)Y\in\mathbb{Z}$. Each fraction $b/Y$ is represented $O(1+\min(qE/Y,q))$ times, since if $a_{1}/q+\eta_{1}=a_{2}/q+\eta_{2}$ then $a_{2}=a_{1}+O(qE/Y)$ and $\eta_{2}$ is determined by $a_{1},a_{2},\eta_{1}$. There are $O(1+E/Y)$ choices of $b$ giving the same fraction $\ (\mathrm{mod}\ 1)$, and since $F_{Y}$ is periodic $\ (\mathrm{mod}\ 1)$ these all give the same value of $F_{Y}(b/Y)$. Thus we may consider only $b<Y$ with each fraction $b/Y$ occurring $O((1+E/Y)\min(qE/Y,q))$ times. Thus we see that if $10qE\geq Y$ then

$$\begin{aligned}\sum_{a\leq q}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)&\ll\min\Bigl(\frac{qE}{Y},q\Bigr)\Bigl(1+\frac{E}{Y}\Bigr)\sum_{0\leq b<Y}F_{Y}\Big(\frac{b}{Y}\Bigr)\\ &\ll\frac{qE}{Y}\sum_{0\leq b<Y}F_{Y}\Big(\frac{b}{Y}\Bigr).\end{aligned}$$

In this case the result now follows from Lemma 10.3. Thus we may assume $qE<Y/10$.

Using the product formula (10.3), we have for $Y\geq UV$ powers of 10

$$F_{Y}(\theta)=F_{U}(\theta)F_{V}(U\theta)F_{Y/UV}(UV\theta).$$

We also have the trivial bound $F_{V}(U\theta)\leq 1$ of (10.1). For $UV\leq Y$ and $|\eta|<E/Y$ these give

$$F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)\leq F_{Y/UV}\Bigl(\frac{UVa}{q}+UV\eta\Bigr)\sup_{|\gamma|\leq E/Y}F_{U}\Bigl(\frac{a}{q}+\gamma\Bigr).$$

We choose $V$ and then $U$ to be the largest powers of 10 such that $V\leq Y/qE$ and $U\leq Y/VE$. Note that this choice gives $U,V\geq 1$ since $qE<Y/10$ and $q,E\geq 1$. Thus

$$\begin{aligned}\sum_{a\leq q}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)&\leq\sum_{a\leq q}\sup_{|\gamma|\leq E/Y}F_{U}\Bigl(\frac{a}{q}+\gamma\Bigr)\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q)Y\in\mathbb{Z}\end{subarray}}F_{Y/UV}\Bigl(\frac{UVa}{q}+UV\eta\Bigr)\\ &\leq\Sigma_{1}\Sigma_{2},\end{aligned}$$

where

$$\begin{aligned}\Sigma_{1}&=\sum_{a\leq q}\sup_{|\gamma|\leq E/Y}F_{U}\Bigl(\frac{a}{q}+\gamma\Bigr),\\ \Sigma_{2}&=\sup_{\beta\in\mathbb{R}}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
Y(\eta+\beta)\in\mathbb{Z}\end{subarray}}F_{Y/UV}\Bigl(UV\beta+UV\eta\Bigr)\\ &\leq\sup_{\beta^{\prime}\in\mathbb{R}}\sum_{a\leq 2E}F_{Y/UV}\Bigl(\beta^{\prime}+\frac{UVa}{Y}\Bigr).\end{aligned}$$

Since we chose $U$ and $V$ maximally, we have $V\geq Y/10qE$, so $q/100\leq U\leq 10q$. Since $qE<Y/10$, we may extend the supremum in $\Sigma_{1}$ to $\gamma\leq 1/10q$ for an upper bound. Thus, by Lemma 10.5 we have

$$\Sigma_{1}\ll q^{27/77}.$$

Similarly, since $Y/UV\asymp E$, by Lemma 10.3 we have

$$\Sigma_{2}\ll E^{27/77}.$$

Putting this together gives the first result.

The second bound follows from an entirely analogous argument. We first split the argument depending on whether $Q^{2}E/d\geq Y/10$ or not, and use the final bound of Lemma 10.5 instead of the first bound to handle $\Sigma_{2}$. ∎

The argument giving the first bound of Lemma 10.6 is essentially sharp if the $\ell^{1}$ bounds used in the proof are sharp and if $q$ is a divisor of a power of 10 or if $QE\geq Y$. When $QE\leq Y^{1-\epsilon}$ and $q$ is not a divisor of a power of 10, however, we trivially bounded a factor $F_{V}(U(a/q+\eta))$ by 1 in the proof, which we expect not to be tight. Lemma 10.7 below allows us to obtain superior bounds (in certain ranges) provided the denominators do not have large powers of 2 or 5 dividing them.

**Lemma 10.7 (Alternative Hybrid Bound).** Let $D,E,Y,Q_{1}\geq 1$ be integral powers of 10 with $DE\ll Y$. Let $q_{1}\sim Q_{1}$ with $(q_{1},10)=1$ and let $d\sim D$ satisfy $d|10^{u}$ for some $u\geq 0$. Let

$$S=S(d,q_{1},Q_{2},E,Y)=\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\sum_{\begin{subarray}{c}a<dq_{1}q_{2}\\
(a,dq_{1}q_{2})=1\end{subarray}}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q_{1}q_{2}d)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{dq_{1}q_{2}}+\eta\Bigr).$$

Then we have

$$S\ll(DE)^{27/77}(Q_{1}Q_{2}^{2})^{1/21}+\frac{E^{5/6}D^{3/2}Q_{1}Q_{2}^{2}}{Y^{10/21}}.$$

In particular, if $q=dq^{\prime}$ with $(q^{\prime},10)=1$ and $d|10^{u}$ for some integer $u\geq 0$, then we have

$$\sum_{\begin{subarray}{c}a<q\\
(a,q)=1\end{subarray}}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q}+\eta\Bigr)\ll(dE)^{27/77}q^{1/21}+\frac{E^{5/6}d^{3/2}q}{Y^{10/21}}.$$

For example, if $(q,10)=1$ and $qE$ is a sufficiently small power of $Y$, then we improve the first bound $(qE)^{27/77}$ of Lemma 10.6 in the $q$-aspect to $E^{27/77}q^{1/21}$. This improvement is important for our later estimates.

*Proof.* Choose $E^{\prime}\asymp E$ and $D^{\prime}\asymp D$ with $E^{\prime},D^{\prime}\geq 1$ integral powers of 10 such that $E^{\prime}D^{\prime}\leq Y$. Let $V$ be the largest integral power of 10 such that $V^{2}\leq Y/D^{\prime}E^{\prime}$. Since $D^{\prime}E^{\prime}\leq Y$ we have that $V\geq 1$. Let $d=d_{1}d_{2}d_{3}$ where $d_{3}=(d,D^{\prime})$ and $d_{2}d_{3}=(d,VD^{\prime})$.

By the periodicity of $F$ modulo one, the fact $(q_{1}q_{2},d)=1$, and the Chinese remainder theorem, we have

$$\begin{align*}&\sum_{\begin{subarray}{c}a<dq_{1}q_{2}\\
(a,dq_{1}q_{2})=1\end{subarray}}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/q_{1}q_{2}d)Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{dq_{1}q_{2}}+\eta\Bigr)\\ &=\sum_{\begin{subarray}{c}a^{\prime}<q_{1}q_{2}\\
(a^{\prime},q_{1}q_{2})=1\end{subarray}}\,\underset{(b_{1}+d_{1}b_{2}+d_{1}d_{2}b_{3},d)=1}{\sum_{b_{1}<d_{1}}\,\sum_{b_{2}<d_{2}}\,\sum_{b_{3}<d_{3}}}\,\sideset{}{{}^{\prime}}{\sum}_{|\eta|\leq E/Y}F_{Y}\Bigl(\frac{a^{\prime}}{q_{1}q_{2}}+\frac{b_{1}}{d_{1}d_{2}d_{3}}+\frac{b_{2}}{d_{2}d_{3}}+\frac{b_{3}}{d_{3}}+\eta\Bigr), \tag{10.11}\end{align*}$$

where the dash on $\sum^{\prime}$ indicates that $\eta$ is summed over all reals satisfying

$$\Bigl(\eta+\frac{a^{\prime}}{q_{1}q_{2}}+\frac{b_{1}}{d_{1}d_{2}d_{3}}+\frac{b_{2}}{d_{2}d_{3}}+\frac{b_{3}}{d_{3}}\Bigr)Y\in\mathbb{Z}.$$

By (10.3), we have $F_{E^{\prime}D^{\prime}V^{2}}(t)=F_{D^{\prime}}(t)F_{V^{2}}(D^{\prime}t)F_{E^{\prime}}(D^{\prime}V^{2}t)$. Since $D^{\prime}E^{\prime}V^{2}\leq Y$, we have $F_{Y}(t)\leq F_{D^{\prime}E^{\prime}V^{2}}(t)$. Thus, since $F$ is periodic modulo $1$ and $d_{3}|D^{\prime}$ and $d_{2}d_{3}|VD^{\prime}$, we have

$$\begin{aligned}F_{Y}&\Bigl(\frac{a^{\prime}}{q_{1}q_{2}}+\frac{b_{1}}{d_{1}d_{2}d_{3}}+\frac{b_{2}}{d_{2}d_{3}}+\frac{b_{3}}{d_{3}}+\eta\Bigr)\\ &\leq F_{E^{\prime}}\Bigl(\beta_{1}+D^{\prime}V^{2}\eta\Bigr)\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\beta_{2}+\frac{b_{3}}{d_{3}}+\gamma\Bigr)F_{V^{2}}\Bigl(D^{\prime}\beta_{2}+D^{\prime}\gamma\Bigr),\end{aligned}$$

where

$$\beta_{1}=D^{\prime}V^{2}\Bigl(\frac{a^{\prime}}{q_{1}q_{2}}+\frac{b_{1}}{d_{1}d_{2}d_{3}}\Bigr),\qquad\beta_{2}=\frac{a^{\prime}}{q_{1}q_{2}}+\frac{b_{1}}{d_{1}d_{2}d_{3}}+\frac{b_{2}}{d_{2}d_{3}}.$$

Moreover, by (10.3) and Cauchy-Schwarz, we have

$$F_{V^{2}}(\theta)=F_{V}(\theta)F_{V}(V\theta)\leq F_{V}(\theta)^{2}+F_{V}(V\theta)^{2}.$$

Since $d_{2}d_{3}|D^{\prime}V$, this gives

$$F_{V^{2}}\Bigl(D^{\prime}\beta_{2}+D^{\prime}\gamma\Bigr)\leq F_{V}\Bigl(D^{\prime}\beta_{2}+D^{\prime}\gamma\Bigr)^{2}+F_{V}\Big(\beta_{3}+D^{\prime}V\gamma\Bigr)^{2}.$$

where

$$\beta_{3}=\frac{D^{\prime}Va^{\prime}}{q_{1}q_{2}}+\frac{b_{1}(D^{\prime}V/d_{2}d_{3})}{d_{1}}.$$

These give

$$\begin{aligned}&\sum_{\begin{subarray}{c}a^{\prime}<q_{1}q_{2}\\
(a^{\prime},q_{1}q_{2})=1\end{subarray}}\,\underset{(b_{1}+d_{1}b_{2}+d_{1}d_{2}b_{3},d)=1}{\sum_{b_{1}<d_{1}}\,\sum_{b_{2}<d_{2}}\,\sum_{b_{3}<d_{3}}}\,\sideset{}{{}^{\prime}}{\sum}_{|\eta|\leq E/Y}F_{Y}\Bigl(\frac{a^{\prime}}{q_{1}q_{2}}+\frac{b_{1}}{d_{1}d_{2}d_{3}}+\frac{b_{2}}{d_{2}d_{3}}+\frac{b_{3}}{d_{3}}+\eta\Bigr)\\ &\ll\Sigma_{1}\sum_{\begin{subarray}{c}a^{\prime}<q_{1}q_{2}\\
(a^{\prime},q_{1}q_{2})=1\end{subarray}}\,\underset{(b_{1}+d_{1}b_{2}+d_{1}d_{2}b_{3},d)=1}{\sum_{b_{1}<d_{1}}\,\sum_{b_{2}<d_{2}}\,\sum_{b_{3}<d_{3}}}\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\beta_{2}+\frac{b_{3}}{d_{3}}+\gamma\Bigr)F_{V}\Bigl(D^{\prime}\beta_{2}+D^{\prime}\gamma\Bigr)^{2}\\ &+\Sigma_{1}\sum_{\begin{subarray}{c}a^{\prime}<q_{1}q_{2}\\
(a^{\prime},q_{1}q_{2})=1\end{subarray}}\,\underset{(b_{1}+d_{1}b_{2}+d_{1}d_{2}b_{3},d)=1}{\sum_{b_{1}<d_{1}}\,\sum_{b_{2}<d_{2}}\,\sum_{b_{3}<d_{3}}}\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\beta_{2}+\frac{b_{3}}{d_{3}}+\gamma\Bigr)F_{V}\Big(\beta_{3}+D^{\prime}V\gamma\Bigr)^{2},\end{aligned}$$

where

$$\Sigma_{1}=\sup_{\beta\in\mathbb{R}}\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
Y(\eta+\beta)\in\mathbb{Z}\end{subarray}}F_{E^{\prime}}\Bigl(D^{\prime}V^{2}\beta+D^{\prime}V^{2}\eta\Bigr)\leq\sup_{\beta^{\prime}\in\mathbb{R}}\sum_{a\leq 2E}F_{E^{\prime}}\Bigl(\beta^{\prime}+\frac{D^{\prime}V^{2}a}{Y}\Bigr).$$

Since $(d_{1}d_{2}d_{3},D^{\prime})=d_{3}$ and $(q_{1}q_{2},d)=1$, as $a^{\prime}$, $b_{1}$ and $b_{2}$ go through all residue classes $\ (\mathrm{mod}\ q_{1}q_{2})$, $\ (\mathrm{mod}\ d_{1})$ and $\ (\mathrm{mod}\ d_{2})$ respectively subject to $(a^{\prime},q_{1}q_{2})=(b_{1}+d_{1}b_{2},d_{1}d_{2})=1$, we see that $D^{\prime}\beta_{2}$ goes through all values of $c/q_{1}q_{2}d_{1}d_{2}\ (\mathrm{mod}\ 1)$ for $0<c<q_{1}q_{2}d_{1}d_{2}$ with $(c,q_{1}q_{2}d_{1}d_{2})=1$, and each value is attained exactly once. Similarly, since $(d_{1}d_{2}d_{3},D^{\prime}V)=d_{2}d_{3}$, we see that $\beta_{3}$ goes through every value of $c/q_{1}q_{2}d_{1}\ (\mathrm{mod}\ 1)$ with $0<c<q_{1}q_{2}d_{1}$ and $(c,q_{1}q_{2}d_{1})=1$ exactly once as $a$ goes through the values $\ (\mathrm{mod}\ q_{1}q_{2})$ and $b_{1}$ goes through the values $\ (\mathrm{mod}\ d_{1})$ with $(a,q_{1}q_{2})=(b_{1},d_{1})=1$.

Thus we have

$$\begin{aligned}\sum_{\begin{subarray}{c}a^{\prime}<q_{1}q_{2}\\
(a^{\prime},q_{1}q_{2})=1\end{subarray}}\underset{(b_{1}+d_{1}b_{2}+d_{1}d_{2}b_{3},d)=1}{\sum_{b_{1}<d_{1}}\,\sum_{b_{2}<d_{2}}\,\sum_{b_{3}<d_{3}}}\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\beta_{2}+\frac{b_{3}}{d_{3}}+\gamma\Bigr)F_{V}\Bigl(D^{\prime}\beta_{2}+D^{\prime}\gamma\Bigr)^{2}\ll\Sigma_{2}\Sigma_{3},\\ \sum_{\begin{subarray}{c}a^{\prime}<q_{1}q_{2}\\
(a^{\prime},q_{1}q_{2})=1\end{subarray}}\underset{(b_{1}+d_{1}b_{2}+d_{1}d_{2}b_{3},d)=1}{\sum_{b_{1}<d_{1}}\,\sum_{b_{2}<d_{2}}\,\sum_{b_{3}<d_{3}}}\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\beta_{2}+\frac{b_{3}}{d_{3}}+\gamma\Bigr)F_{V}\Big(\beta_{3}+D^{\prime}V\gamma\Bigr)^{2}\ll\Sigma_{4}\Sigma_{5},\end{aligned}$$

where

$$\begin{aligned}\Sigma_{2}&=\sup_{\beta\in\mathbb{R}}\sum_{b_{3}<d_{3}}\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\frac{b_{3}}{d_{3}}+\beta+\gamma\Bigr),\\ \Sigma_{3}&=\sum_{\begin{subarray}{c}a_{1}<d_{1}d_{2}q_{1}q_{2}\\
(a_{1},d_{1}d_{2}q_{1}q_{2})=1\end{subarray}}\sup_{|\gamma|\leq E/Y}F_{V}\Bigl(\frac{a_{1}}{d_{1}d_{2}q_{1}q_{2}}+D^{\prime}\gamma\Bigr)^{2},\\ \Sigma_{4}&=\sup_{\beta\in\mathbb{R}}\sum_{b^{\prime}<d_{2}d_{3}}\sup_{|\gamma|\leq E/Y}F_{D^{\prime}}\Bigl(\frac{b^{\prime}}{d_{2}d_{3}}+\beta+\gamma\Bigr),\\ \Sigma_{5}&=\sum_{\begin{subarray}{c}a_{2}<d_{1}q_{1}q_{2}\\
(a_{2},d_{1}q_{1}q_{2})=1\end{subarray}}\sup_{|\gamma|\leq E/Y}F_{V}\Bigl(\frac{a_{2}}{d_{1}q_{1}q_{2}}+D^{\prime}V\gamma\Bigr)^{2}.\end{aligned}$$

We note that only $\Sigma_{3}$ and $\Sigma_{5}$ depend on $q_{2}$. Thus, summing over $q_{2}\sim Q_{2}$ with $(q_{2},10)=1$ we obtain

$$\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\,\sum_{\begin{subarray}{c}a<dq_{1}q_{2}\\
(a,dq_{1}q_{2})=1\end{subarray}}\,\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/dq_{1}q_{2})Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q_{1}q_{2}d}+\eta\Bigr)\leq\Sigma_{1}(\Sigma_{2}\Sigma_{3}^{\prime}+\Sigma_{4}\Sigma_{5}^{\prime}), \tag{10.12}$$

where $\Sigma_{1}$, $\Sigma_{2}$ and $\Sigma_{4}$ are as above and $\Sigma_{3}^{\prime}$ and $\Sigma_{5}^{\prime}$ are given by

$$\begin{aligned}\Sigma_{3}^{\prime}&=\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\sum_{\begin{subarray}{c}a_{1}<d_{1}d_{2}q_{1}q_{2}\\
(a_{1},d_{1}d_{2}q_{1}q_{2})=1\end{subarray}}\sup_{|\gamma|\leq E/Y}F_{V}\Bigl(\frac{a_{1}}{d_{1}d_{2}q_{1}q_{2}}+D^{\prime}\gamma\Bigr)^{2},\\ \Sigma_{5}^{\prime}&=\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\sum_{\begin{subarray}{c}a_{2}<d_{1}q_{1}q_{2}\\
(a_{2},d_{1}q_{1}q_{2})=1\end{subarray}}\sup_{|\gamma|\leq E/Y}F_{V}\Bigl(\frac{a_{2}}{d_{1}q_{1}q_{2}}+D^{\prime}V\gamma\Bigr)^{2}.\end{aligned}$$

Since $Y/D^{\prime}V^{2}\asymp E\asymp E^{\prime}$, by Lemma 10.3 we have

$$\Sigma_{1}\ll E^{27/77}. \tag{10.13}$$

We have $d_{2}d_{3}\leq d\leq D$ and $DE\ll Y$, so $E/Y\ll 1/d_{2}d_{3}$. Thus, by Lemma 10.5, we have

$$\begin{align*}\Sigma_{2}&\ll d_{3}^{27/77}, \tag{10.14}\\ \Sigma_{4}&\ll(d_{2}d_{3})^{27/77}. \tag{10.15}\end{align*}$$

We are left to bound $\Sigma_{3}^{\prime}$ and $\Sigma_{5}^{\prime}$, which are very similar. Let

$$\Sigma^{\prime}=\Sigma^{\prime}(q_{1},d_{1},d_{2})=\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\sum_{\begin{subarray}{c}a_{1}<d_{1}d_{2}q_{1}q_{2}\\
(a_{1},d_{1}d_{2}q_{1}q_{2})=1\end{subarray}}\sup_{|\gamma|\leq D^{\prime}EV/Y}F_{V}\Bigl(\frac{a_{1}}{d_{1}d_{2}q_{1}q_{2}}+\gamma\Bigr)^{2}.$$

We note that $\Sigma^{\prime}(q_{1},d_{1},d_{2})$ is the same as $\Sigma_{3}^{\prime}$ except we have increased the range of the supremum, and so we have $\Sigma_{3}^{\prime}\leq\Sigma^{\prime}(q_{1},d_{1},d_{2})$. Moreover, we see that $\Sigma_{5}^{\prime}$ is a special case of $\Sigma^{\prime}$ with $d_{2}=1$, so $\Sigma_{5}^{\prime}=\Sigma^{\prime}(q_{1},d_{1},1)$. Thus it will suffice to get suitable bounds on $\Sigma^{\prime}$.

Since $F_{R}(\theta)\geq F_{V}(\theta)$ for $R\leq V$, we may replace $F_{V}$ with $F_{R}$ where $R=10^{r}$ is the largest power of 10 less than $\min(V,d_{1}d_{2}Q_{1}Q_{2}^{2})$. Since $R\leq V$ and $D^{\prime}EV/Y\ll 1/V$, we see all quantities $\gamma$ occurring in the supremum are of size at most $O(1/R)$. Given any choice of reals $\eta_{a,q_{2}}\ll 1/R$ for $a\leq d_{1}d_{2}q_{1}q_{2}$ and $q_{2}\sim Q_{2}$ with $(a,d_{1}d_{2}q_{1}q_{2})=1$, the numbers $a/d_{1}d_{2}q_{1}q_{2}+\eta_{a,q_{2}}$ can be arranged into $O(d_{1}d_{2}Q_{1}Q_{2}^{2}/R)$ sets such that all numbers in any set are separated by $\gg 1/R$. (Recall that $r$ is chosen such that $R\leq d_{1}d_{2}Q_{1}Q_{2}^{2}$.) Thus, as in the proof of Lemma 10.5 (specifically the argument leading up to (10.8)), we find that

$$\begin{aligned}\Sigma^{\prime}&\leq\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\sum_{\begin{subarray}{c}a<d_{1}d_{2}q_{1}q_{2}\\
(a,d_{1}d_{2}q_{1}q_{2})=1\end{subarray}}\sup_{|\eta|\ll 1/R}F_{R}\Bigl(\frac{a}{d_{1}d_{2}q_{1}q_{2}}+\eta\Bigr)^{2}\\ &\ll d_{1}d_{2}Q_{1}Q_{2}^{2}\int_{0}^{1}F_{R}(t)^{2}dt+\frac{d_{1}d_{2}Q_{1}Q_{2}^{2}}{R}\int_{0}^{1}|F_{R}^{\prime}(t)|F_{R}(t)dt.\end{aligned}$$

By Parseval we have

$$\int_{0}^{1}F_{R}(t)^{2}dt=\frac{1}{9^{2r}}\sum_{\begin{subarray}{c}a\in\mathcal{A}\\
a\leq R\end{subarray}}1=\frac{1}{9^{r}},$$

and

$$\int_{0}^{1}F_{R}^{\prime}(t)^{2}dt=\frac{1}{9^{2r}}\sum_{\begin{subarray}{c}a\in\mathcal{A}_{1}\\
a\leq R\end{subarray}}4\pi^{2}a^{2}\ll\frac{10^{2r}}{9^{r}}.$$

Using Cauchy-Schwarz and the above bounds, we obtain

$$\int_{0}^{1}|F_{R}^{\prime}(t)|F_{R}(t)dt\ll\Bigl(\int_{0}^{1}F_{R}^{\prime}(t)^{2}dt\Bigr)^{1/2}\Bigl(\int_{0}^{1}F_{R}(t)^{2}dt\Bigr)\ll\frac{R}{9^{r}}.$$

Putting this together gives

$$\Sigma^{\prime}\ll\frac{d_{1}d_{2}Q_{1}Q_{2}^{2}}{9^{r}}.$$

We recall that $R=10^{r}\sim\min(V,d_{1}d_{2}Q_{1}Q_{2}^{2})$ and $V\asymp(Y/DE)^{1/2}$, and note that $20/21<\log{9}/\log{10}$. This gives

$$\Sigma^{\prime}\ll(d_{1}d_{2}Q_{1}Q_{2}^{2})^{1/21}+d_{1}d_{2}Q_{1}Q_{2}^{2}\Bigl(\frac{Y}{DE}\Bigr)^{-10/21}. \tag{10.16}$$

This gives a bound for $\Sigma_{3}^{\prime}$ since $\Sigma_{3}^{\prime}\leq\Sigma^{\prime}$, and we obtain an analogous bound for $\Sigma_{5}^{\prime}$ with $d_{2}$ replaced by 1. Combining (10.16) with our earlier bounds (10.13), (10.14) and (10.15) and substituting these into (10.12) gives

$$\begin{aligned}\sum_{\begin{subarray}{c}q_{2}\sim Q_{2}\\
(q_{2},10)=1\end{subarray}}\,\sum_{\begin{subarray}{c}a<dq_{1}q_{2}\\
(a,dq_{1}q_{2})=1\end{subarray}}\,&\sum_{\begin{subarray}{c}|\eta|\leq E/Y\\
(\eta+a/dq_{1}q_{2})Y\in\mathbb{Z}\end{subarray}}F_{Y}\Bigl(\frac{a}{q_{1}q_{2}d}+\frac{b}{d}+\eta\Bigr)\\ &\ll E^{27/77}\Bigl(D^{27/77}(Q_{1}Q_{2}^{2})^{1/21}+Q_{1}Q_{2}^{2}D\Bigl(\frac{Y}{DE}\Bigr)^{-10/21}\Bigr).\end{aligned}$$

Simplifying the exponents by noting $1+10/21<3/2$ and $27/77+10/21<5/6$ then gives the result.

The second statement of the lemma is simply the case when $Q_{2}=1$ and $q=dq_{1}$. ∎

We see that Lemma 8.1 follows immediately from Lemma 10.5, and Lemma 8.2 is the same as Lemma 10.1. Thus we are left to establish Proposition 9.1, Proposition 9.2 and Proposition 9.3, which we do over the next few sections.

## 11. Major arcs

In this section we establish Proposition 9.1 using the prime number theorem in arithmetic progressions and short intervals, making use of Lemma 10.1.

*Proof of Proposition 9.1.* We split $\mathcal{M}$ up as three disjoint sets

$$\mathcal{M}=\mathcal{M}_{1}\cup\mathcal{M}_{2}\cup\mathcal{M}_{3},$$

where

$$\begin{aligned}\mathcal{M}_{1}&=\Bigl\{a\in\mathcal{M}:\Bigl|\frac{a}{X}-\frac{b}{q}\Bigr|\leq\frac{(\log{X})^{C}}{X}\text{ for some }\,b,\,q\leq(\log{X})^{C},\,q\nmid X\Bigr\},\\ \mathcal{M}_{2}&=\Bigl\{a\in\mathcal{M}:\frac{a}{X}=\frac{b}{q}+\nu\text{ for some }\,b,\,q\leq(\log{X})^{C},\,q|X,\,0<|\nu|\leq\frac{(\log{X})^{C}}{X}\Bigr\},\\ \mathcal{M}_{3}&=\Bigl\{a\in\mathcal{M}:\frac{a}{X}=\frac{b}{q}\text{ for some }\,b,\,q\leq(\log{X})^{C},\,q|X\Bigr\}.\end{aligned}$$

By Lemma 10.1 and recalling $X$ is a power of 10, we have

$$\sup_{a\in\mathcal{M}_{1}}\Bigl|S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)\Bigr|=\#\mathcal{A}\sup_{a\in\mathcal{M}_{1}}F_{X}\Bigl(\frac{a}{X}\Bigr)\ll\#\mathcal{A}\exp(-\sqrt{\log{X}}).$$

Using the trivial bound $S_{\mathcal{R}_{X}}(\theta)\ll X(\log{X})^{\ell}$, where $\ell\leq 2/\eta$ and noting $\#\mathcal{M}_{1}\ll(\log{X})^{3C}$, we obtain

$$\frac{1}{X}\sum_{a\in\mathcal{M}_{1}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-a}{X}\Bigr)\ll_{C,\eta}\frac{\#\mathcal{A}}{(\log{X})^{C}}. \tag{11.1}$$

This gives the result for $\mathcal{M}_{1}$.

We now consider $\mathcal{M}_{2}$. Recalling the definition of $\mathcal{R}_{X}$, we have that for $n<X$

$$\Lambda_{\mathcal{R}_{X}}(n)=\sum_{\begin{subarray}{c}n=p_{1}\cdots p_{\ell}\\
p_{j}\in(X^{a_{j}},X^{a_{j}+\delta}]\,\text{for $j<\ell$}\\
p_{\ell}\geq X^{\eta/4},X^{1-\sum_{i}a_{i}-\ell\delta}\end{subarray}}\prod_{i=1}^{\ell}\log{p_{i}}=\sum_{\begin{subarray}{c}n=mp\\
p\geq X^{\eta/4}\\
p\geq X^{1-\sum_{i}a_{i}-\ell\delta}\end{subarray}}\Lambda_{\mathcal{C}}(m)\log{p}, \tag{11.2}$$

where $\mathcal{C}=(a_{1},a_{1}+\delta]\times\dots\times(a_{\ell-1},a_{\ell-1}+\delta]$ is the projection of $\mathcal{R}_{X}$ onto the first $\ell-1$ coordinates. We note the crude bound

$$\sum_{m<X}\frac{\Lambda_{\mathcal{C}}(m)}{m}\leq\Bigl(\sum_{p\leq X}\frac{\log{p}}{p}\Bigr)^{\ell-1}\ll(\log{X})^{\ell-1}. \tag{11.3}$$

Let $\Delta=\lceil\log{X}\rceil^{-10C-10\ell}$. We note that if $a\in\mathcal{M}_{2}$ then $a/X=b/q+c/X$ for some integers $b,q,|c|\leq(\log{X})^{C}$ ($c$ is an integer since $q|X$ for the set $\mathcal{M}_{2}$). We separate the sum $S_{\mathcal{R}_{X}}(a/X)$ by putting the prime variable $p$ occurring in (11.2) in short intervals of length $\Delta x/m$ and in arithmetic progressions $\ (\mathrm{mod}\ q)$. We note that $\Lambda_{\mathcal{C}}$ is supported on $m\leq X^{\sum_{i}a_{i}+(\ell-1)\delta}<X^{1-\eta/3}$, so we can drop the constraints $p\geq X^{\eta/4},X^{1-\sum_{i}a_{i}-\ell\delta}$ at the cost of some terms with $mp<X^{1-\eta/12}+X^{1-\delta}$. Thus we have

$$\begin{aligned}\sup_{a\in\mathcal{M}_{2}}S_{\mathcal{R}_{X}}\Bigl(\frac{a}{X}\Bigr)&=\sup_{a\in\mathcal{M}_{2}}\sum_{m<X^{1-\eta/3}}\Lambda_{\mathcal{C}}(m)\sum_{p<X/m}(\log{p})e\Bigl(\frac{amp}{X}\Bigr)\\ &\qquad+O_{\ell}\Bigl(\sum_{pm<X^{1-\eta/12}+X^{1-\delta}}(\log{X})^{\ell}\Bigr)\\ &=O_{C,\eta}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr)+\sup_{\begin{subarray}{c}1\leq b\leq q\\
q\leq(\log{X})^{C}\\
0<|c|\leq(\log{X})^{C}\end{subarray}}\sum_{m<X^{1-\eta/3}}\Lambda_{\mathcal{C}}(m)\sum_{r=0}^{q-1}\sum_{0\leq j<\Delta^{-1}}\\ &\qquad\times\sum_{\begin{subarray}{c}p\in[j\Delta X/m,(j+1)\Delta X/m)\\
p\equiv r\ (\mathrm{mod}\ q)\end{subarray}}(\log{p})e\Bigl(mp\Bigl(\frac{b}{q}+\frac{c}{X}\Bigr)\Bigr).\end{aligned}$$

If $mp=j\Delta X+O(\Delta X)$ and $p\equiv r\ (\mathrm{mod}\ q)$ we have

$$e\Bigl(mp\Bigl(\frac{b}{q}+\frac{c}{X}\Bigr)\Bigr)=e\Bigl(\frac{brm}{q}\Bigr)e(jc\Delta)+O(\Delta(\log{X})^{C}).$$

By the prime number theorem in short intervals and arithmetic progressions (5.1), for $m<X^{1-\eta/3}$ and $(r,q)=1$ we have

$$\sum_{\begin{subarray}{c}p\in[j\Delta X/m,(j+1)\Delta X/m)\\
p\equiv r\ (\mathrm{mod}\ q)\end{subarray}}\log{p}=\frac{\Delta X}{m\phi(q)}+O_{C,\eta}\Bigl(\frac{\Delta^{2}X}{m\phi(q)}\Bigr)$$

Thus

$$\begin{aligned}\sup_{a\in\mathcal{M}_{2}}S_{\mathcal{R}_{X}}\Bigl(\frac{a}{X}\Bigr)&=\Delta X\sup_{\begin{subarray}{c}b\leq q\\
q\leq(\log{X})^{C}\\
c\leq(\log{X})^{C}\end{subarray}}\sum_{m<X^{1-\eta/3}}\frac{\Lambda_{\mathcal{C}}(m)}{m\phi(q)}\sum_{\begin{subarray}{c}1\leq r<q\\
(r,q)=1\end{subarray}}e\Bigl(\frac{brm}{q}\Bigr)\sum_{1\leq j<\Delta^{-1}}e(j\Delta c)\\ &\qquad+O_{C,\eta}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr).\end{aligned}$$

Finally, since $c\in\mathbb{Z}$ and $c\neq 0$ and $\Delta^{-1}\in\mathbb{Z}$, we have

$$\sum_{1\leq j<\Delta^{-1}}e(j\Delta c)=-e(c)=-1=O(1).$$

Using (11.3), this gives

$$\begin{align*}\sup_{a\in\mathcal{M}_{2}}S_{\mathcal{R}_{X}}\Bigl(\frac{a}{X}\Bigr)&\ll\Delta X(\log{X})^{C}\sum_{m<X^{1-\eta/3}}\frac{\Lambda_{\mathcal{C}}(m)}{m}+O_{C,\eta}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr)\\ &\ll_{C,\eta}\frac{X}{(\log{X})^{4C}}. \tag{11.4}\end{align*}$$

Note that in the above argument for us to be able to save an arbitrary power of log it was important that we are counting elements with weight $\Lambda_{\mathcal{R}_{X}}(n)$ rather than $\mathbf{1}_{\mathcal{R}_{X}}(n)$, and that $X\nu\in\mathbb{Z}$ for $a\in\mathcal{M}_{2}$.

Using the trivial bounds $S_{\mathcal{A}}(\theta)\leq\#\mathcal{A}$ and $\#\mathcal{M}_{2}\ll(\log{X})^{3C}$ along with (11.4), we obtain

$$\frac{1}{X}\sum_{a\in\mathcal{M}_{2}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-a}{X}\Bigr)\ll_{C,\eta}\frac{\#\mathcal{A}}{(\log{X})^{C}}. \tag{11.5}$$

Finally, we consider $\mathcal{M}_{3}$. By the prime number theorem in arithmetic progressions as above, we have for $(r,q)=1$ and $q\leq(\log{X})^{C}$ that

$$\begin{aligned}\sum_{\begin{subarray}{c}n<X\\
n\equiv r\ (\mathrm{mod}\ q)\end{subarray}}\Lambda_{\mathcal{R}_{X}}(n)&=\frac{X}{\phi(q)}\sum_{m<X^{1-\eta/3}}\frac{\Lambda_{\mathcal{C}}(m)}{m}+O_{\eta,C}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr)\\ &=\frac{1}{\phi(q)}\sum_{n<X}\Lambda_{\mathcal{R}_{X}}(n)+O_{\eta,C}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr).\end{aligned}$$

Thus, for $(a,q)=1$

$$\begin{aligned}S_{\mathcal{R}_{X}}\Bigl(\frac{a}{q}\Bigr)&=\sum_{0\leq r<q}e\Bigl(\frac{ar}{q}\Bigr)\sum_{\begin{subarray}{c}n<X\\
n\equiv r\ (\mathrm{mod}\ q)\end{subarray}}\Lambda_{\mathcal{R}_{X}}(n)\\ &=\frac{1}{\phi(q)}\Bigl(\sum_{n<X}\Lambda_{\mathcal{R}_{X}}(n)\Bigr)\Bigl(\sum_{\begin{subarray}{c}0\leq r<q\\
(r,q)=1\end{subarray}}e\Bigl(\frac{ar}{q}\Bigr)\Bigr)+O_{\eta,C}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr)\\ &=\frac{\mu(q)}{\phi(q)}\sum_{n<X}\Lambda_{\mathcal{R}_{X}}(n)+O_{\eta,C}\Bigl(\frac{X}{(\log{X})^{4C}}\Bigr).\end{aligned}$$

Since $\mu(q)=0$ for $q|10^{k}=X$ unless $q\in\{1,2,5,10\}$, using the trivial bounds $\#\mathcal{M}_{3}\ll(\log{X})^{2C}$ and $|S_{\mathcal{A}}(a/X)|\leq\#\mathcal{A}$, we obtain

$$\begin{align*}\frac{1}{X}\sum_{a\in\mathcal{M}_{3}}&S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-a}{X}\Bigr)=\frac{1}{X}\sum_{0\leq b<10}S_{\mathcal{A}}\Bigl(\frac{b}{10}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-b}{10}\Bigr)+O_{C,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{C}}\Bigr)\\ &=\frac{10}{X}\sum_{m\in\mathcal{A}}\sum_{\begin{subarray}{c}n<X\\
n\equiv m\ (\mathrm{mod}\ 10)\end{subarray}}\Lambda_{\mathcal{R}_{X}}(n)+O_{C,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{C}}\Bigr)\\ &=\frac{10}{\phi(10)}\Bigl(\frac{1}{X}\sum_{n<X}\Lambda_{\mathcal{R}_{X}}(n)\Bigr)\#\{m\in\mathcal{A}:(m,10)=1\}+O_{C,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{C}}\Bigr)\\ &=\kappa_{\mathcal{A}}\frac{\#\mathcal{A}}{X}\sum_{n<X}\Lambda_{\mathcal{R}_{X}}(n)+O_{C,\eta}\Bigl(\frac{\#\mathcal{A}}{(\log{X})^{C}}\Bigr). \tag{11.6}\end{align*}$$

Thus (11.1), (11.5) and (11.6) gives the result. ∎

**Remark.** We have only needed to use the prime number theorem in arithmetic progressions when the modulus is a small divisor of $X$, and so has no large prime factors. This means that our implied constants can be taken to be effectively computable since for such moduli we do not need to appeal to Siegel’s theorem.

## 12. Generic minor arcs

In this section we establish Proposition 9.2 and obtain some bounds on the exceptional set $\mathcal{E}$ by using the distributional estimates of Lemma 10.4.

**Lemma 12.1 ($\ell^{2}$ bound for primes).** We have that

$$\#\Bigl\{0\leq a<X:\,\Bigl|S_{\mathcal{R}}\Bigl(\frac{a}{X}\Bigr)\Bigr|\sim\frac{X}{C}\Bigr\}\ll C^{2}(\log{X})^{O_{\eta}(1)}.$$

*Proof.* This follows from the $\ell^{2}$ bound coming from Parseval’s identity.

$$\begin{aligned}\#\Bigl\{0\leq a<X:\Bigl|S_{\mathcal{R}}\Bigl(\frac{a}{X}\Bigr)\Bigr|\geq\frac{X}{10C}\Bigr\}&\ll\frac{C^{2}}{X^{2}}\sum_{a<X}\Bigl|S_{\mathcal{R}}\Bigl(\frac{a}{X}\Bigr)\Bigr|^{2}\\ &=\frac{C^{2}}{X}\sum_{n<X}\Lambda_{\mathcal{R}}(n)^{2}\\ &\ll C^{2}(\log{X})^{O_{\eta}(1)}.\qed\end{aligned}$$

**Lemma 12.2 (Generic frequency bounds).** Let

$$\mathcal{E}=\Bigl\{0\leq a<X:\,F_{X}\Bigl(\frac{a}{X}\Bigr)\geq\frac{1}{X^{23/80}}\Bigr\}.$$

Then

$$\begin{aligned}\#\mathcal{E}&\ll X^{23/40-\epsilon},\\ \sum_{a\in\mathcal{E}}F_{X}\Bigl(\frac{a}{X}\Bigr)&\ll X^{23/80-\epsilon},\end{aligned}$$

and

$$\frac{1}{X}\sum_{\begin{subarray}{c}a<X\\
a\notin\mathcal{E}\end{subarray}}\Bigl|F_{X}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}}\Bigl(\frac{-a}{X}\Bigr)\Bigr|\ll_{\eta}\frac{1}{X^{\epsilon}}.$$

*Proof.* The first bound on the size of $\mathcal{E}$ follows from using Lemma 10.4 with $B=X^{23/80}$ and verifying that $(23\times 235)/(80\times 154)+59/433<23/40$. For the second bound we see from Lemma 10.4 that

$$\begin{aligned}\sum_{a\in\mathcal{E}}F_{X}\Bigl(\frac{a}{X}\Bigr)&\ll\sum_{\begin{subarray}{c}j\geq 0\\
2^{j}\leq X^{23/80}\end{subarray}}\#\Bigl\{0\leq a<X:\,F_{X}\Bigl(\frac{a}{X}\Bigr)\sim 2^{-j}\Bigr\}\\ &\ll\sum_{\begin{subarray}{c}j\geq 0\\
2^{j}\leq X^{23/80}\end{subarray}}2^{(235/154-1)j}X^{59/433}\\ &\ll X^{59/433+23\times 235/(80\times 154)-23/80},\end{aligned}$$

and so the calculation above gives the result.

It remains to bound the sum over $a\notin\mathcal{E}$. We divide the sum into $O(\log{X})^{2}$ subsums where we restrict to those $a$ such that $F_{X}(a/X)\sim 1/B$ and $|S_{\mathcal{R}}(a/X)|\sim X/C$ for some $B\geq X^{23/80}$ and $C\leq X^{2}$ (terms with $C>X^{2}$ makes a contribution $O(1/X)$). This gives

$$\begin{aligned}\frac{1}{X}\sum_{\begin{subarray}{c}a<X\\
a\notin\mathcal{E}\end{subarray}}&\Bigl|F_{X}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}}\Bigl(\frac{-a}{X}\Bigr)\Bigr|\\ &\ll\sup_{\begin{subarray}{c}X^{23/80}\leq B\\
1\leq C\leq X^{2}\end{subarray}}\frac{(\log{X})^{2}}{X}\sum_{\begin{subarray}{c}a<X\\
F_{X}(a/X)\sim 1/B\\
S_{\mathcal{R}}(-a/X)\sim X/C\end{subarray}}\Bigl|F_{X}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}}\Bigl(\frac{-a}{X}\Bigr)\Bigr|+\frac{1}{X^{2}}.\end{aligned}$$

We concentrate on the inner sum. Using Lemmas 10.4 and 12.1 we see that the sum contributes

$$\begin{aligned}&\ll\frac{X}{BC}\#\Bigl\{a:F_{X}\Bigl(\frac{a}{X}\Bigr)\sim\frac{1}{B},\,\Bigl|S_{\mathcal{R}}\Bigl(\frac{-a}{X}\Bigr)\Bigr|\sim\frac{X}{C}\Bigr\}\\ &\ll\frac{X(\log{X})^{O_{\eta}(1)}}{BC}\min\Bigl(C^{2},\,B^{235/154}X^{59/433}\Bigr)\\ &\ll_{\eta}X^{1+\epsilon}\frac{X^{59/866}}{B^{73/308}}.\end{aligned}$$

Here we used the bound $\min(x,y)\leq x^{1/2}y^{1/2}$ in the last line. In particular, we see this is $O_{\eta}(X^{1-2\epsilon})$ if $B\geq X^{23/80}$ on verifying that $23/80\times 73/308>59/866$. Substituting this into our bound above gives the result. ∎

## 13. Exceptional minor arcs

In this section we reduce Proposition 9.3 to the task of establishing Proposition 13.3 and Proposition 13.4, given below. We do this by making use of the bilinear structure of $\Lambda_{\mathcal{R}_{X}}(n)$ which is supported on integers of the form $n_{1}n_{2}$ with $n_{1}$ of convenient size, and then showing that if these resulting bilinear expressions are large then the Fourier frequencies must lie in a smaller additively structured set. Propositions 13.3 and 13.4 then show that we have superior Fourier distributional estimates inside such sets. Thus we conclude that the bilinear sums are always small. To make the bilinear bound explicit, we establish the following lemma, from which Proposition 9.3 follows quickly.

**Lemma 13.1 (Bilinear sum bound).** Let $N,M,Q\geq 1$ and $E$ satisfy $X^{9/25}\leq N\leq X^{17/40}$, $Q\leq X^{1/2}$, $NM\leq 1000X$ and $E\leq 100X^{1/2}/Q$, and either $E\geq 1/X$ or $E=0$. Let $\mathcal{F}=\mathcal{F}(Q,E)$ be given by

$$\mathcal{F}=\Bigl\{a<X:\,\frac{a}{X}=\frac{b}{q}+\nu\text{ for some }(b,q)=1\text{ with }q\sim Q,\,\nu\sim E/X\Bigr\}.$$

Then for any complex 1-bounded complex sequences $\alpha_{n},\beta_{m},\gamma_{a}$ we have

$$\sum_{a\in\mathcal{F}\cap\mathcal{E}}\sum_{\begin{subarray}{c}n\sim N\\
m\sim M\end{subarray}}F_{X}\Bigl(\frac{a}{X}\Bigr)\alpha_{n}\beta_{m}\gamma_{a}e\Bigl(\frac{-anm}{X}\Bigr)\ll\frac{X(\log{X})^{O(1)}}{(Q+E)^{\epsilon/10}}.$$

*Proof of Proposition 9.3 assuming Lemma 13.1.* By symmetry, we may assume that $\mathcal{I}=\{1,\dots,\ell_{1}\}$ for some $\ell_{1}<\ell$. By Dirichlet’s theorem on Diophantine approximation, any $a\in[0,X)$ has a representation

$$\frac{a}{X}=\frac{b}{q}+\nu$$

for some integers $(b,q)=1$ with $q\leq X^{1/2}$ and some real $|\nu|\leq 1/X^{1/2}q$. Thus we can divide $[0,X)$ into $O(\log{X})^{2}$ sets $\mathcal{F}(Q,E)$ as defined by Lemma 13.1 for different parameters $Q$, $E$ satisfying $1\leq Q\leq X^{1/2}$ and $E=0$ or $1/X\leq E\leq 100X^{1/2}/Q$. Moreover, if $a\notin\mathcal{M}$ then $a\in\mathcal{F}=\mathcal{F}(Q,E)$ for some $Q$, $E$, with $Q+E\geq(\log{X})^{C}$. Thus, provided $C$ is sufficiently large compared with $A$ and $\eta$, we see it is sufficient to show that

$$\frac{1}{X}\Bigl|\sum_{a\in\mathcal{F}\cap\mathcal{E}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)S_{\mathcal{R}_{X}}\Bigl(\frac{-a}{X}\Bigr)\Bigr|\ll\frac{\#\mathcal{A}}{(Q+E)^{\epsilon/20}}. \tag{13.1}$$

From the definition (9.1) of $\Lambda_{\mathcal{R}_{X}}$ and shape of $\mathcal{R}_{X}$ given by Proposition 9.3, we have that for $n<X$

$$\Lambda_{\mathcal{R}_{X}}(n)=\sum_{\begin{subarray}{c}n_{1}n_{2}p=n\\
X^{\eta/4},X^{1-\sum_{i}a_{i}-\ell\delta}\leq p\end{subarray}}\Lambda_{\mathcal{R}_{1}}(n_{1})\Lambda_{\mathcal{R}_{2}}(n_{2})\log{p},$$

where $\mathcal{R}_{1}$ is the projection of $\mathcal{R}_{X}$ onto the first $\ell_{1}$ coordinates, and $\mathcal{R}_{2}$ is the projection onto the subsequent $\ell-\ell_{1}-1$ coordinates.

Since $n_{1}$, $n_{2}$, $p$ and $X$ are integers, $|\log{((X-1/2)/n_{1}n_{2}p)}|\gg 1/X$. Thus, by Perron’s formula (see, for example, [10, Chapter 17]), we have for $n_{1},n_{2},p<X$

$$\frac{1}{(2\pi i)^{2}}\int_{1/\log{X}-iX^{4}}^{1/\log{X}+iX^{4}}\Bigl(\frac{X-1/2}{n_{1}n_{2}p}\Bigr)^{s}\frac{ds}{s}=\begin{cases}1+O(X^{-2}),\qquad&\text{if $n_{1}n_{2}p<X$,}\\
O(X^{-2}),&\text{otherwise.}\end{cases}$$

We will use this to remove the constraint $n=n_{1}n_{2}p<X$ in $S_{\mathcal{R}_{X}}(-a/X)$. We first put $n_{1},n_{2},p$ into one of $O(\log{X})^{3}$ intervals of the form $(Y/10,Y]$, and then apply the above estimate. The $O(X^{-2})$ error term trivially makes a negligible contribution to (13.1). Thus, we see that for $C$ sufficiently large, it suffices to show uniformly over all $s$ with $\Re(s)=1/\log{X}$ and all choices of $N_{1},N_{2},P$ with $N_{1}N_{2}P\leq 1000X$ and $P\geq X^{1-\sum_{i=1}^{\ell-1}a_{i}-\ell\delta}$ that

$$\frac{1}{X}\sum_{a\in\mathcal{F}\cap\mathcal{E}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)\sum_{\begin{subarray}{c}n_{1}\sim N_{1}\\
n_{2}\sim N_{2}\\
p\sim P\end{subarray}}\frac{\Lambda_{\mathcal{R}_{1}}(n_{1})\Lambda_{\mathcal{R}_{2}}(n_{2})c_{p}}{n_{1}^{s}n_{2}^{s}p^{s}}e\Bigl(\frac{-anmp}{X}\Bigr)\ll\frac{\#\mathcal{A}}{(Q+E)^{\epsilon/15}},$$

where $c_{p}=\log{p}$ if $p\geq X^{\eta/4},X^{1-\sum_{i}a_{i}-\ell\delta}$ and 0 otherwise. (The integral over $s$ and the choices of $N_{1},N_{2},P$ contribute a factor of $O(\log{X})^{4}$, which is acceptable for establishing (13.1) if $C$ is sufficiently large.)

Since $\Lambda_{\mathcal{R}_{1}}(n_{1})$ is supported on $n_{1}\in[X^{\sum_{i=1}^{\ell_{1}}a_{i}},X^{\sum_{i=1}^{\ell_{1}}a_{i}+\ell\delta}]$ and $\Lambda_{\mathcal{R}_{2}}(n_{2})$ is supported on $n_{2}\geq X^{\sum_{\ell_{1}+1}^{\ell-1}a_{i}}$, we only need to consider $N_{1}N_{2}P\geq X^{1-\ell\delta}$ and $N_{1}\in[X^{\sum_{i=1}^{\ell_{1}}a_{i}},X^{\sum_{i=1}^{\ell_{1}}a_{i}+\epsilon/6}]$. But, by assumption,

$$\sum_{i=1}^{\ell_{1}}a_{i}\in\Bigl[\frac{9}{25}+\frac{\epsilon}{2},\frac{17}{40}-\frac{\epsilon}{2}\Bigr]\cup\Bigl[\frac{23}{40}+\frac{\epsilon}{2},\frac{16}{25}-\frac{\epsilon}{2}\Bigr],$$

so either $N_{1}$ or $N_{2}P$ lie in $[X^{9/25},X^{17/40}]$. Since $\Lambda_{\mathcal{R}_{1}}(n_{1}),\Lambda_{\mathcal{R}_{2}}(n_{2}),\log{p}\ll_{\ell}(\log{X})^{\ell-1}$,

$$\frac{1}{X}\sum_{a\in\mathcal{F}\cap\mathcal{E}}S_{\mathcal{A}}\Bigl(\frac{a}{X}\Bigr)\sum_{n\sim N}\alpha_{n}\sum_{m\sim M}\beta_{m}e\Bigl(\frac{-anm}{X}\Bigr)\ll\frac{\#\mathcal{A}}{(Q+E)^{\epsilon/12}} \tag{13.2}$$

uniformly over all choices of $N\in[X^{9/25},X^{17/40}]$ and $M\leq 1000X/N$ and uniformly over all 1-bounded complex sequences $\alpha_{n},\beta_{m}$. (Setting $\alpha_{n}=\Lambda_{\mathcal{R}_{1}}(n)/(\log{X})^{\ell}$ and $\beta_{m}=\sum_{pn_{2}=m,p\sim P,n_{2}\sim N_{2}}\Lambda_{\mathcal{R}_{2}}(n_{2})c_{p}/(\log{X})^{\ell}$ gives the bound when $\sum_{i=1}^{\ell_{1}}a_{i}\in[9/25+\epsilon/2,17/40-\epsilon/2]$; the other case is analogous with $\alpha_{n}$ and $\beta_{m}$ swapped.)

Finally, let $\gamma_{a}$ be the 1-bounded sequence satisfying $S_{\mathcal{A}}(a/X)=\#\mathcal{A}\gamma_{a}F_{X}(a/X)$. After substituting this expression for $S_{\mathcal{A}}$, we see that (13.2) follows immediately from Lemma 13.1 for $C$ sufficiently large in terms of $\eta$, thus giving the result. ∎

Thus it remains to establish Lemma 13.1. The key estimate constraining Fourier frequencies to additively structured sets is the following lemma.

**Lemma 13.2 (Geometry of numbers).** Let $K_{0}$ be a sufficiently large constant, let $\mathbf{t}\in\mathbb{R}^{3}$ with $\|\mathbf{t}\|_{2}=1$ and let $N>1>\delta>0$. Let

$$\mathcal{R}=\{\mathbf{v}\in\mathbb{R}^{3}:\,\|\mathbf{v}\|_{2}\leq N,\,|\mathbf{v}\cdot\mathbf{t}|\leq\delta\}$$

satisfy $\#\mathcal{R}\cap\mathbb{Z}^{3}\geq\delta KN^{2}$ for some $K>K_{0}$. Then there exists a lattice $\Lambda\subset\mathbb{Z}^{3}$ of rank at most 2 such that

$$\#\{\mathbf{v}\in\Lambda\cap\mathcal{R}\}\geq\frac{\delta KN^{2}}{2}.$$

If a cuboid $\mathcal{R}\subseteq\mathbb{R}^{3}$ of volume $V$ lies in a the region $|z|\leq\epsilon$, then it can easily contain rather more than $V$ lattice points from the plane $z=0$. Lemma 13.2 says that such a situation is essentially the only way a cuboid can contain many lattice points; if any cuboid has substantially more than $V$ lattice points in $\mathcal{R}\cap\mathbb{Z}^{3}$, then these lattice points must come from some lower dimensional linear subspace. The region $\mathcal{R}$ which we are interested in is a slightly thickened disc through the origin in the plane orthogonal to $\mathbf{t}$.

*Proof of Lemma 13.2.* Let $\phi:\mathbb{R}^{3}\rightarrow\mathbb{R}^{3}$ be the linear map which is a dilation by a factor $N/\delta$ in the $\mathbf{t}$-direction (i.e. $\phi(\mathbf{v})=\mathbf{v}+\mathbf{t}(N/\delta-1)(\mathbf{v}\cdot\mathbf{t})$.) Let $\Lambda_{1}=\phi(\mathbb{Z}^{3})\subset\mathbb{R}^{3}$ be the lattice which is the image of $\mathbb{Z}^{3}$ under $\phi$. Since the determinant of a lattice is the volume of the fundamental parallelepiped, we see that $\det(\Lambda_{1})=N/\delta$.

Let $\{\mathbf{v}_{1},\mathbf{v}_{2},\mathbf{v}_{3}\}$ be a Minkowski-reduced basis of $\Lambda_{1}$. We recall that this means that any $\mathbf{v}\in\Lambda_{1}$ can be written uniquely as $n_{1}\mathbf{v}_{1}+n_{2}\mathbf{v}_{2}+n_{3}\mathbf{v}_{3}$ for some $n_{1},n_{2},n_{3}\in\mathbb{Z}$, and for any $n_{1},n_{2},n_{3}\in\mathbb{Z}$ we have

$$\|n_{1}\mathbf{v}_{1}+n_{2}\mathbf{v}_{2}+n_{3}\mathbf{v}_{3}\|_{2}\asymp\sum_{i=1}^{3}\|n_{i}\mathbf{v}_{i}\|_{2},$$

and that $\|\mathbf{v}_{1}\|_{2}\|\mathbf{v}_{2}\|_{2}\|\mathbf{v}_{3}\|_{2}\asymp\det(\Lambda_{1})=N/\delta$. Without loss of generality let $\|\mathbf{v}_{1}\|_{2}\leq\|\mathbf{v}_{2}\|_{2}\leq\|\mathbf{v}_{3}\|_{2}$.

We now notice that any element of $\mathcal{R}\cap\mathbb{Z}^{3}$ is mapped injectively by $\phi$ to an element of $\{\mathbf{x}\in\Lambda_{1}:\,\|\mathbf{x}\|_{2}\leq 2N\}$. Thus for a sufficiently large constant $C$, we have

$$\begin{aligned}\Bigl\{\mathbf{n}\in\mathbb{Z}^{3}:\,\sum_{i=1}^{3}n_{i}\mathbf{v}_{i}\in\phi(\mathcal{R})\Bigr\}&\subseteq\Bigl\{\mathbf{n}\in\mathbb{Z}^{3}:\,\Bigl\|\sum_{i=1}^{3}n_{i}\mathbf{v}_{i}\Bigr\|_{2}\leq 2N\Bigr\}\\ &\subseteq\Bigl\{\mathbf{n}\in\mathbb{Z}^{3}:\,|n_{i}|\leq C\frac{N}{\|\mathbf{v}_{i}\|_{2}}\Bigr\}.\end{aligned}$$

If $\|\mathbf{v}_{3}\|_{2}>CN$, then there are no $\mathbf{n}\in\mathbb{Z}^{3}$ counted above with $n_{3}\neq 0$. If instead $\|\mathbf{v}_{3}\|_{2}\leq CN$ then since $\|\mathbf{v}_{1}\|_{2}\leq\|\mathbf{v}_{2}\|_{2}\leq\|\mathbf{v}_{3}\|_{2}$, the number of $\mathbf{n}$ is

$$\ll\frac{C^{3}N^{3}}{\prod_{i=1}^{3}\|\mathbf{v}_{i}\|_{2}}\ll\frac{N^{3}}{\det(\Lambda_{1})}\ll\delta N^{2}.$$

Thus in either case there are $O(\delta N^{2})$ points with $n_{3}\neq 0$. However, by assumption of the lemma we have that $K$ is sufficiently large and

$$\delta KN^{2}\leq\#\{\mathbf{x}\in\mathbb{Z}^{3}\cap\mathcal{R}\}=\#\{\mathbf{x}\in\Lambda_{1}:\,\mathbf{x}\in\phi(\mathcal{R})\}.$$

This means that most of the contribution must come from terms with $n_{3}=0$. Indeed, we have

$$\begin{aligned}\#\{(n_{1},n_{2})\in\mathbb{Z}^{2}:\,n_{1}\mathbf{v}_{1}+n_{2}\mathbf{v}_{2}\in\phi(\mathcal{R})\}&=\#\{\mathbf{x}\in\Lambda_{1}:\,\phi(x)\in\mathcal{R}\}-O(\delta N^{2})\\ &\geq\delta KN^{2}-O(\delta N^{2}).\end{aligned}$$

We may choose $K_{0}$ such that if $K\geq K_{0}$ then the right hand side is at least $\delta KN^{2}/2$. Thus, we see if $\Lambda$ is the lattice $\phi^{-1}(\mathbf{v}_{1})\mathbb{Z}+\phi^{-1}(\mathbf{v}_{2})\mathbb{Z}$ then $\Lambda\subseteq\mathbb{Z}^{3}$ and

$$\#\{\mathbf{v}\in\Lambda\cap\mathcal{R}\}\geq\delta KN^{2}/2.\qed$$

We establish Lemma 13.1 assuming two key propositions, Proposition 13.3 and Proposition 13.4, given below. These propositions will be proven over the next two sections.

**Proposition 13.3 (Bound for angles generating lattices).** Let $X,K,N,Q\geq 1$ and $\delta>0$, $E\geq 0$ satisfy $X^{17/40}\leq NK$, $\delta\geq N/X$, $E\leq 100X^{1/2}/Q$ and $Q\leq X^{1/2}$. Let $\mathcal{B}_{1}=\mathcal{B}_{1}(N,K,\delta)\subseteq[0,X)^{2}$ be the set of pairs $(a_{1},a_{2})\in\mathbb{Z}^{2}$ such that there is a lattice $\Lambda\subseteq\mathbb{Z}^{3}$ of rank 2 such that

$$\#\{\mathbf{n}\in\Lambda:\,|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X,\,\|\mathbf{n}\|_{2}\leq N\}\geq\delta KN^{2},$$

and not all of these points lie on a line through the origin. Let $\mathcal{F}=\mathcal{F}(Q,E)$ be given by

$$\mathcal{F}=\Bigl\{a<X:\,\frac{a}{X}=\frac{b}{q}+\nu\text{ for some }(b,q)=1\text{ with }q\sim Q,\,|\nu|\sim E/X\Bigr\}.$$

Then we have

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{(\log{X})^{5}}{(Q+E)^{\epsilon/4}}\frac{X}{NK}.$$

**Proposition 13.4 (Bound for angles generating lines).** Let $N\geq X^{9/25}$, $\delta\geq N/X$ and $K\geq 1$. Let $\mathcal{B}_{2}=\mathcal{B}_{2}(N,K,\delta)\subseteq[0,X)^{2}$ be the set of pairs $(a_{1},a_{2})\in\mathbb{Z}^{2}$ such that there exists a line $L$ through the origin such that

$$\#\{\mathbf{n}\in L\cap\mathbb{Z}^{3}:|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X,\,\|\mathbf{n}\|_{2}\leq N\}\geq\delta N^{2}K.$$

Given $B\leq X^{23/80}$, let $\mathcal{E}^{\prime}=\mathcal{E}^{\prime}(B)$ be given by

$$\mathcal{E}^{\prime}=\Bigl\{a<X:\,F_{X}\Bigl(\frac{a}{X}\Bigr)\sim\frac{1}{B}\Bigr\}.$$

Then we have

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{2}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}^{\prime}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{X^{1-\epsilon}}{NK}.$$

*Proof of Lemma 13.1 assuming Propositions 13.3 and 13.4.* We split $\mathcal{E}$ into $O(\log{X})$ subsets of the form

$$\mathcal{E}^{\prime}=\mathcal{E}^{\prime}(B)=\Bigl\{a\in[0,X):\,F_{X}\Bigl(\frac{a}{X}\Bigr)\sim\frac{1}{B}\Bigr\}$$

for some $B\in[1,X^{23/80}]$. By Cauchy-Schwarz, we have

$$\sum_{a\in\mathcal{F}\cap\mathcal{E}^{\prime}}\sum_{\begin{subarray}{c}n\sim N\\
m\sim M\end{subarray}}F_{X}\Bigl(\frac{a}{X}\Bigr)\alpha_{n}\beta_{m}\gamma_{a}e\Bigl(\frac{-anm}{X}\Bigr) \ll\Sigma_{1}^{1/2}\Sigma_{2}^{1/2},$$

where

$$\begin{aligned}\Sigma_{1}&=\sum_{m\ll X/N}|\beta_{m}|^{2}\ll\frac{X}{N},\\ \Sigma_{2}&=\sum_{m\ll X/N}\Bigl|\sum_{a\in\mathcal{F}\cap\mathcal{E}^{\prime}}\sum_{n\sim N}\alpha_{n}\gamma_{a}F_{X}\Bigl(\frac{a}{X}\Bigr)e\Bigl(\frac{-anm}{X}\Bigr)\Bigr|^{2}\\ &=\sum_{a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}^{\prime}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\sum_{n_{1},n_{2}\sim N}\alpha_{n_{1}}\overline{\alpha_{n_{2}}}\gamma_{a_{1}}\overline{\gamma_{a_{2}}}\sum_{m\ll X/N}e\Bigl(\frac{m(a_{1}n_{1}-a_{2}n_{2})}{X}\Bigr)\\ &\ll\sum_{a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}^{\prime}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\sum_{n_{1},n_{2}\sim N}\min\Bigl(\frac{X}{N},\Bigl\|\frac{a_{1}n_{1}-a_{2}n_{2}}{X}\Bigr\|^{-1}\Bigr).\end{aligned}$$

Thus it suffices to show

$$\sum_{a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}^{\prime}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\sum_{n_{1},n_{2}\leq N}\min\Bigl(\frac{X}{N},\Bigl\|\frac{a_{1}n_{1}-a_{2}n_{2}}{X}\Bigr\|^{-1}\Bigr)\ll\frac{NX(\log{X})^{O(1)}}{(Q+E)^{\epsilon/5}},$$

provided $X^{9/25}\leq N\leq X^{17/40}$, $Q\leq X^{1/2}$ and $E\leq 100X^{1/2}/Q$.

Let $\mathcal{G}(K)$ denote the set of pairs $(a_{1},a_{2})\in\mathcal{F}\cap\mathcal{E}^{\prime}$ such that

$$\sum_{n_{1},n_{2}\leq N}\min\Bigl(\frac{X}{N},\Bigl\|\frac{n_{1}a_{1}-n_{2}a_{2}}{X}\Bigr\|^{-1}\Bigr)\sim N^{2}K.$$

We consider $1\leq K\leq X/N$ taking values which are integral powers of 10, and split the contribution of our sum according to these sets. We see it is therefore sufficient to show that for each $K$

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{G}(K)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}^{\prime}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{X(\log{X})^{O(1)}}{(Q+E)^{\epsilon/5}NK}.$$

Let $\mathcal{G}(K,\delta)$ denote the set of pairs $(a_{1},a_{2})\in\mathcal{F}\cap\mathcal{E}^{\prime}$ such that

$$\#\Bigl\{\mathbf{n}\in\mathbb{Z}^{3}:\,\Bigl|\frac{n_{1}a_{1}-n_{2}a_{2}-n_{3}X}{X}\Bigr|\leq\delta,\,\|\mathbf{n}\|_{2}\leq 10N\Bigr\}\geq\delta N^{2}K.$$

By considering $\delta=2^{-j}$ and using the pigeonhole principle, we see that if

$$\sum_{n_{1},n_{2}\leq N}\min\Bigl(\frac{X}{N},\Bigl\|\frac{n_{1}a_{1}-n_{2}a_{2}}{X}\Bigr\|^{-1}\Bigr)\sim N^{2}K,$$

then there is some $\delta\geq N/X$ and some $K/\log{X}\ll K^{\prime}\leq K$ such that

$$(a_{1},a_{2})\in\mathcal{G}(K^{\prime},\delta).$$

Thus is suffices to show for all $K^{\prime},\delta$ that

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{G}(K^{\prime},\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}^{\prime}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{X(\log{X})^{O(1)}}{(Q+E)^{\epsilon/5}NK^{\prime}}. \tag{13.3}$$

From Lemma 12.2, we have the bound

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{G}(K^{\prime},\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}^{\prime}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\Bigl(\sum_{a_{1}\in\mathcal{E}^{\prime}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)\Bigr)^{2}\ll X^{23/40-2\epsilon},$$

which gives (13.3) in the case when $NK^{\prime}\ll X^{17/40+\epsilon}$. Thus we may assume that $NK^{\prime}\gg X^{17/40+\epsilon}$. By assumption, we also have that $N\leq X^{17/40}$, so we only consider $K^{\prime}\gg X^{\epsilon}$. In particular, we may use Lemma 13.2 to conclude that either there is a rank 2 lattice $\Lambda\subseteq\mathbb{Z}^{3}$ such that

$$\#\{\mathbf{n}\in\Lambda:\,\|\mathbf{n}\|_{2}\leq 10N,\,|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X\}\geq\delta K^{\prime}N^{2}/2,$$

and not all of these points lie on a line through the origin, or there is a line $L\subseteq\mathbb{Z}^{3}$ such that

$$\#\{\mathbf{n}\in L:\,\|\mathbf{n}\|_{2}\leq 10N,\,|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X\}\geq\delta K^{\prime}N^{2}/2.$$

In either case (13.3) follows from Proposition 13.3 or Proposition 13.4 (taking ‘$N$’ and ‘$K$’ in the propositions to be $10N$ and $K^{\prime}/1000\geq 1$ in our notation here). ∎

Thus it remains to establish Proposition 13.3 and Proposition 13.4.

## 14. Lattice Estimates

In this section we establish Proposition 13.3, which controls the contribution from pairs of angles which cause a large contribution to the bilinear sums considered in Section 13 to come from a lattice. A low height lattice $\Lambda$ makes a significant contribution only if $(a_{1},a_{2},X)$ is approximately orthogonal to the plane of the lattice, and so only if $(a_{1},a_{2},X)$ lies close to the line through the origin orthogonal to this lattice. We note that we only make small use of the fact that these angles lie in a small set, but it is vital that the angles lie outside the major arcs.

**Lemma 14.1 (Lattice generating angles have simultaneous approximation).** Let $\delta>0$ and $X,N,K\geq 1$ be such that $\delta\geq N/X$. Let $\mathcal{B}_{1}=\mathcal{B}_{1}(N,K,\delta)\subseteq[0,X)^{2}$ be the set of pairs $(a_{1},a_{2})\in\mathbb{Z}^{2}$ such that there is a lattice $\Lambda\subseteq\mathbb{Z}^{3}$ of rank 2 such that

$$\#\{\mathbf{n}\in\Lambda:\,|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X,\,\|\mathbf{n}\|_{2}\leq N\}\geq\delta KN^{2},$$

and moreover the points counted above do not all lie on a line through the origin.

Then all pairs $(a_{1},a_{2})\in\mathcal{B}_{1}$ have the simultaneous rational approximations

$$\begin{aligned}\frac{a_{1}}{X}&=\frac{b_{1}}{q}+O\Bigl(\frac{1}{NKq}\Bigr),\\ \frac{a_{2}}{X}&=\frac{b_{2}}{q}+O\Bigl(\frac{1}{NKq}\Bigr),\end{aligned}$$

for some integer $q\ll X/NK$.

We see Lemma 14.1 restricts the pair $(a_{1},a_{2})$ to lie in a set of size $O(X/NK)^{3}$, which is noticeably smaller than $X^{2}$ for the range of $NK$ under consideration. This allows us to obtain superior bounds for the sum over $a_{1},a_{2}$, by exploiting the estimates of Lemma 10.6 which show $F$ is not abnormally large on such a set.

*Proof.* Clearly we may assume that $NK$ is sufficiently large, since otherwise the result is trivial. By assumption of the lemma, for any pair $(a_{1},a_{2})\in\mathcal{B}_{1}$ there is a rank 2 lattice $\Lambda=\Lambda_{a_{1},a_{2}}$ such that $\#(\Lambda\cap\mathcal{H})\geq\delta KN^{2}$ where

$$\mathcal{H}=\{\mathbf{x}\in\mathbb{R}^{3}:\,|x_{1}a_{1}+x_{2}a_{2}+x_{3}X|\leq\delta X,\,\|\mathbf{x}\|_{2}\leq N\}.$$

Moreover, not all the points in $\Lambda\cap\mathcal{H}$ lie in a line through the origin. Let $\mathbf{a}=(a_{1},a_{2},X)$, and let $\phi:\mathbb{R}^{3}\rightarrow\mathbb{R}^{3}$ be a dilation by a factor $N/\delta$ in the $\mathbf{a}$-direction, and let $\Lambda^{\prime}=\phi(\Lambda)$. Then we see that

$$\phi(\Lambda\cap\mathcal{H})\subseteq\{\mathbf{x}\in\Lambda^{\prime}:\,\|\mathbf{x}\|_{2}\leq 2N\}.$$

Moreover, not all the points on the right hand hand side lie in a line through the origin, since $\phi^{-1}$ preserves lines through the origin. Let $\Lambda^{\prime}$ have a Minkowski-reduced basis $\{\mathbf{v}_{1},\mathbf{v}_{2}\}$, and let $V_{1}=\|\mathbf{v}_{1}\|_{2}$ and $V_{2}=\|\mathbf{v}_{2}\|_{2}$. Since $\|m_{1}\mathbf{v}_{1}+m_{2}\mathbf{v}_{2}\|_{2}\asymp|m_{1}|V_{1}+|m_{2}|V_{2}$, for a suitably large constant $C$ we have

$$\{\mathbf{x}\in\Lambda^{\prime}:\,\|\mathbf{x}\|_{2}\leq 2N\} \subseteq\Bigl\{m_{1}\mathbf{v}_{1}+m_{2}\mathbf{v}_{2}:\,|m_{1}|\leq\frac{CN}{V_{1}},\,|m_{2}|\leq\frac{CN}{V_{2}}\Bigr\}.$$

Since not all of the points in the final set lie in a line through the origin, we see that $V_{1},V_{2}\leq CN$. Thus

$$\delta KN^{2}\leq\#(\Lambda\cap\mathcal{H})=\#(\Lambda^{\prime}\cap\phi(\mathcal{H}))\ll\frac{N^{2}}{V_{1}V_{2}}.$$

In particular, $V_{1}V_{2}\ll 1/\delta K$.

Let $\mathbf{w}_{1}=\phi^{-1}(\mathbf{v}_{1})$ and $\mathbf{w}_{2}=\phi^{-1}(\mathbf{v}_{2})$, so $\mathbf{w}_{1}$ and $\mathbf{w}_{2}$ are linearly independent vectors in $\Lambda\subseteq\mathbb{Z}^{3}$. Since $\phi$ can only increase the length of vectors, $\|\mathbf{w}_{1}\|_{2}\leq V_{1}$ and $\|\mathbf{w}_{2}\|_{2}\leq V_{2}$. Let $\epsilon_{1}=|\mathbf{w}_{1}\cdot\mathbf{a}|$ and $\epsilon_{2}=|\mathbf{w}_{2}\cdot\mathbf{a}|$. Trivially we have $|\mathbf{v}_{1}\cdot\mathbf{a}|\ll V_{1}X$ and $|\mathbf{v}_{2}\cdot\mathbf{a}|\ll V_{2}X$, and so recalling that $\phi$ is a dilation by a factor $N/\delta$ in the $\mathbf{a}$-direction, we see that $\epsilon_{1}\ll\delta XV_{1}/N$ and $\epsilon_{2}\ll\delta XV_{2}/N$.

Putting this together, we see that for any pair $(a_{1},a_{2})\in\mathcal{B}_{1}$ there are linearly independent vectors $\mathbf{w}_{1},\mathbf{w}_{2}\in\mathbb{Z}^{3}$ and quantities $V_{1},V_{2}$ such that

$$\begin{aligned}V_{1}V_{2}\ll\frac{1}{\delta K},\qquad\|\mathbf{w}_{1}\|_{2}\leq V_{1},\qquad\|\mathbf{w}_{2}\|_{2}\leq V_{2},\\ |\mathbf{a}\cdot\mathbf{w}_{1}|\ll\frac{\delta XV_{1}}{N},\qquad|\mathbf{a}\cdot\mathbf{w}_{2}|\ll\frac{\delta XV_{2}}{N}.\end{aligned}$$

This puts considerable constraints on the possibilities for $(a_{1},a_{2})$, since it must lie in an infinite cylinder with axis parallel to $\mathbf{w}_{1}\times\mathbf{w}_{2}$ with short radius, for some low height vectors $\mathbf{w}_{1},\mathbf{w}_{2}$. (Here $\times$ is the standard cross product on $\mathbb{R}^{3}$.) Explicitly, let $\mathbf{e}_{1},\mathbf{e}_{2},\mathbf{e}_{3}$ be an orthonormal basis of $\mathbb{R}^{3}$ with $\mathbf{e}_{1}$ orthogonal to $\mathbf{w}_{1}$ and $\mathbf{w}_{2}$, and with $\mathbf{e}_{2}$ orthogonal to $w_{2}$. Then we see that $\mathbf{e}_{1}\propto\mathbf{w}_{1}\times\mathbf{w}_{2}$, $\mathbf{e}_{2}\propto\mathbf{w}_{2}\times\mathbf{e}_{1}$ and $\mathbf{e}_{3}\propto\mathbf{w}_{2}$. In particular, we have that $|\mathbf{e}_{3}\cdot\mathbf{w}_{2}|=\|\mathbf{w}_{2}\|_{2}$, and

$$|\mathbf{e}_{2}\cdot\mathbf{w}_{1}|=\frac{|\mathbf{w}_{1}\cdot(\mathbf{w}_{2}\times(\mathbf{w}_{1}\times\mathbf{w}_{2}))|}{\|\mathbf{w}_{2}\|_{2}\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}=\frac{\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}{\|\mathbf{w}_{2}\|_{2}}.$$

(Here we used the identity $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})=\mathbf{c}\cdot(\mathbf{a}\times\mathbf{b})$.) Thus, if $\mathbf{x}=x_{1}\mathbf{e}_{1}+x_{2}\mathbf{e}_{2}+x_{3}\mathbf{e}_{3}$ has $|\mathbf{x}\cdot\mathbf{w}_{1}|\ll\delta XV_{1}/N$ and $|\mathbf{x}\cdot\mathbf{w}_{2}|\ll\delta XV_{2}/N$, then

$$\begin{aligned}\frac{\delta XV_{2}}{N}&\gg|\mathbf{x}\cdot\mathbf{w}_{2}|=|x_{3}|\,\|\mathbf{w}_{2}\|_{2},\\ \frac{\delta XV_{1}}{N}&\gg|\mathbf{x}\cdot\mathbf{w}_{1}|=\frac{|x_{2}|\,\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}{\|\mathbf{w}_{2}\|_{2}}+O\Bigl(|x_{3}|\,\|\mathbf{w}_{1}\|_{2}\Bigr).\end{aligned}$$

Since $\|\mathbf{w}_{1}\|_{2}\ll V_{1}$, $\|\mathbf{w}_{2}\|_{2}\ll V_{2}$ and $\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}\leq\|\mathbf{w}_{1}\|_{2}\|\mathbf{w}_{2}\|_{2}$, this implies that

$$\begin{aligned}|x_{3}|&\ll\frac{\delta XV_{2}}{N\|\mathbf{w}_{2}\|_{2}}\ll\frac{\delta XV_{1}V_{2}}{N\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}},\\ |x_{2}|&\ll\frac{\delta XV_{1}V_{2}}{N\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}+\frac{|x_{3}|\,\|\mathbf{w}_{1}\|_{2}\,\|\mathbf{w}_{2}\|_{2}}{\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}\ll\frac{\delta XV_{1}V_{2}}{N\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}.\end{aligned}$$

Thus, since $V_{1}V_{2}\ll 1/\delta K$, we see that any vector $\mathbf{x}$ with $|\mathbf{x}\cdot\mathbf{w}_{1}|\ll\delta XV_{1}/N$ and $|\mathbf{x}\cdot\mathbf{w}_{2}|\ll\delta XV_{2}/N$ satisfies

$$\mathbf{x}=\lambda(\mathbf{w}_{1}\times\mathbf{w}_{2})+O\Bigl(\frac{X}{NK\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}}\Bigr)$$

for some $\lambda\in\mathbb{R}$. We note that the error term is $o(X)$ since $\mathbf{w}_{1},\mathbf{w}_{2}$ are linearly independent integer vectors and $NK$ is assumed sufficiently large. Let the components of $\mathbf{w}_{1}\times\mathbf{w}_{2}$ be $c_{1},c_{2},c_{3}$ (with respect to the standard basis of $\mathbb{R}^{3}$). Since $\mathbf{w}_{1},\mathbf{w}_{2}\in\mathbb{Z}^{3}$, we have $c_{1},c_{2},c_{3}\in\mathbb{Z}$. Thus if $\mathbf{a}$ is of the above form we must have $\mathbf{a}=\lambda(\mathbf{w}_{1}\times\mathbf{w}_{2})+o(X)$ for some $\lambda$. Since $\|\mathbf{a}\|_{2}\geq X$ and $a_{1},a_{2}\leq a_{3}=X$, we must have that $|c_{1}|,|c_{2}|\ll|c_{3}|$. In particular, $|c_{3}|\asymp\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}$. Dividing through by $X=\lambda c_{3}+O(X/NK|c_{3}|)$ then gives

$$\Bigl\|\begin{pmatrix}a_{1}/X\\
a_{2}/X\end{pmatrix}-\begin{pmatrix}c_{1}/c_{3}\\
c_{2}/c_{3}\end{pmatrix}\Bigr\|_{2}\ll\frac{1}{NK|c_{3}|}. \tag{14.1}$$

Finally, we note that since $\delta\geq N/X$ and $V_{1}V_{2}\ll 1/\delta K$ we have

$$c_{1},c_{2},c_{3}\leq\|\mathbf{w}_{1}\times\mathbf{w}_{2}\|_{2}\leq\|\mathbf{w}_{1}\|_{2}\|\mathbf{w}_{2}\|_{2}\leq V_{1}V_{2}\ll\frac{1}{\delta K}\ll\frac{X}{NK}.$$

Thus, we see that for any pair $(a_{1},a_{2})\in\mathcal{B}_{1}$ there must be integers $c_{1},c_{2},c_{3}\ll X/NK$ such that (14.1) holds. This gives the result. ∎

**Lemma 14.2 (Size of rational approximations).** Let $\mathcal{B}_{1}(N,K,\delta)$ and $\mathcal{F}=\mathcal{F}(Q,E)$ be as in Proposition 13.3. If $\mathcal{B}_{1}(N,K,\delta)\cap\mathcal{F}^{2}\neq\emptyset$ then

$$Q+E\ll\Bigl(\frac{X}{NK}\Bigr)^{2}.$$

*Proof.* By Lemma 14.1, if $(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)$ then

$$\begin{aligned}\frac{a_{1}}{X}&=\frac{b_{1}}{q}+\nu_{1},\\ \frac{a_{2}}{X}&=\frac{b_{2}}{q}+\nu_{2},\end{aligned}$$

for some $q\ll X/NK$ and $|\nu_{1}|,|\nu_{2}|\ll 1/NKq$. By clearing common factors we may assume that $(b_{1},b_{2},q)=1$.

If $NK>X^{2/3}$ (and $X$ is sufficiently large) then we see that $b_{1}/q$ and $b_{2}/q$ are the best rational approximations to $a_{1}/X$ and $a_{2}/X$ with denominator $O(X^{1/3})$, since the error in the approximation is $O(1/(qX^{2/3}))$. Thus if we also have $a_{1},a_{2}\in\mathcal{F}(Q,E)$ then we must have $q\gg Q$ and $|\nu_{1}|,|\nu_{2}|\sim E/X$. In particular, we must have $Q+E\ll X/NK$. If instead $NK\leq X^{2/3}$ then since $Q+E\ll X^{1/2}$ we have $Q+E\ll(X/NK)^{2}$. Thus in either case we have that there are no such pairs $(a_{1},a_{2})$ in both $\mathcal{B}_{1}(N,K,\delta)$ and in $\mathcal{F}\times\mathcal{F}$ unless $Q+E\ll(X/NK)^{2}$. ∎

**Lemma 14.3.** Let $NK\geq X^{17/40}$, and let $\mathcal{B}_{1}(N,K,\delta)$, $\mathcal{F}=\mathcal{F}(Q,E)$ and $\mathcal{E}$ be as in Proposition 13.3. Then we have

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}\min(S_{1}S_{2},S_{1}S_{3}),$$

where $\mathcal{V}=\{2^{u}5^{v}:u,v\in\mathbb{Z}_{\geq 0}\}$, the supremum is over all choices of $Q_{1},G_{1},G_{2},D_{0},D_{1},E_{0}\geq 1$ which are powers of 10 and satisfy $Q_{1}G_{1}G_{2}D_{0}D_{1}E_{0}\ll X/NK$ and $G_{1}\ll G_{2}$, and $S_{1},S_{2},S_{3}$ are given by

$$\begin{aligned}S_{1}&=\sup_{\begin{subarray}{c}q^{\prime}\sim Q_{1}\\
(q^{\prime},10)=1\end{subarray}}\sum_{\begin{subarray}{c}g_{1}^{\prime}\sim G_{1}\\
(g_{1}^{\prime},10)=1\end{subarray}}\sum_{\begin{subarray}{c}b_{2}^{\prime}<d_{0}d_{1}q^{\prime}g_{1}^{\prime}\\
(b_{2}^{\prime},d_{0}d_{1}q^{\prime}g_{1}^{\prime})=1\end{subarray}}\sum_{\begin{subarray}{c}|\nu_{2}|\leq E_{0}/X\\
X(b_{2}^{\prime}/d_{0}d_{1}q^{\prime}g_{1}^{\prime}+\nu_{2})\in\mathbb{Z}\end{subarray}}F_{X}\Bigl(\frac{b_{2}^{\prime}}{d_{0}d_{1}q^{\prime}g_{1}^{\prime}}+\nu_{2}\Bigr),\\ S_{2}&=\sum_{\begin{subarray}{c}q^{\prime}\sim Q_{1}\\
(q^{\prime},10)=1\end{subarray}}\sum_{g_{2}\sim G_{2}}\sum_{\begin{subarray}{c}b_{1}^{\prime}<d_{0}q^{\prime}g_{2}\\
(b_{1}^{\prime},d_{0}q^{\prime}g_{2})=1\end{subarray}}\sum_{\begin{subarray}{c}|\nu_{1}|\leq E_{0}/X\\
X(b_{1}^{\prime}/d_{0}q^{\prime}g_{2}+\nu_{1})\in\mathbb{Z}\end{subarray}}F_{X}\Bigl(\frac{b_{1}^{\prime}}{d_{0}q^{\prime}g_{2}}+\nu_{1}\Bigr),\\ S_{3}&=\sum_{a_{1}\in\mathcal{E}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)N(a_{1},d_{0}),\\ N(a,d)&=\#\Bigl\{q\sim Q_{1}:\exists b,g\text{ s.t. }\Bigl|\frac{a}{X}-\frac{b}{qdg}\Bigr|\leq\frac{E_{0}}{X},\,(b,dqg)=1,\,g\sim G_{2}\Bigr\}.\end{aligned}$$

*Proof.* By Lemma 14.1 we are considering pairs $(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)$ such that

$$\begin{aligned}\frac{a_{1}}{X}&=\frac{b_{1}}{q}+\nu_{1},\\ \frac{a_{2}}{X}&=\frac{b_{2}}{q}+\nu_{2},\end{aligned}$$

for some $q\ll X/NK$ and $|\nu_{1}|,|\nu_{2}|\ll 1/NKq$.

By clearing common factors we may assume that $(b_{1},b_{2},q)=1$. We let $g_{1}=(b_{1},q)$ and $g_{2}=(b_{2},q)$. By symmetry we may assume that $g_{1}\leq g_{2}$. We let $d_{1}$ be the part of $g_{1}$ not coprime to $10$ (i.e. $d_{1}|10^{u}$ for some integer $u$, and $g_{1}=g_{1}^{\prime}d_{1}$ for some $(g_{1}^{\prime},10)=1$). Similarly we let $d_{0}$ be the part of $q/g_{1}g_{2}$ which is not coprime to $10$. To ease notation we let $b_{1}^{\prime}=b_{1}/g_{1}$, $b_{2}^{\prime}=b_{2}/g_{2}$, $q^{\prime}=q/g_{1}g_{2}d_{0}$ and $g_{1}^{\prime}=g_{1}/d_{1}$. Thus $q=g_{1}^{\prime}g_{2}d_{0}d_{1}q^{\prime}$, $b_{1}=b_{1}^{\prime}d_{1}g_{1}^{\prime}$ and $b_{2}=b_{2}^{\prime}g_{2}$ with $(b_{1}^{\prime},d_{0}q^{\prime}g_{2})=(b_{2}^{\prime},d_{0}d_{1}q^{\prime}g_{1}^{\prime})=1$ and $(q^{\prime},10)=(g_{1}^{\prime},10)=1$.

We split the contribution of pairs $(a_{1},a_{2})\in\mathcal{B}_{1}$ into $O(\log{X})^{5}$ subsets. We consider terms where we have the restrictions $q^{\prime}\sim Q_{1}$, $g_{1}^{\prime}\sim G_{1}$, $g_{2}\sim G_{2}$, $d_{0}\sim D_{0}$ and $d_{1}\sim D_{1}$ for some $Q_{1},G_{1},G_{2},D_{0},D_{1}\geq 1$ all integer powers of 10 with $Q_{0}:=Q_{1}G_{1}G_{2}D_{0}D_{1}\ll X/NK$. Since $g_{1}=g_{1}^{\prime}d_{1}\leq g_{2}$ we have $G_{1}D_{1}\ll G_{2}$. We relax the restriction $|\nu_{1}|,|\nu_{2}|\ll 1/NKq$ to $|\nu_{1}|,|\nu_{2}|\leq E_{0}/X$ for a suitable power of 10 $E_{0}\asymp X/NKQ_{0}$ with $E_{0}\geq 1$. We see there are $O(\log{X})^{5}$ sets with such restrictions which cover all possible $(b_{1},b_{2},q,\nu_{1},\nu_{2})$ and hence all $(a_{1},a_{2})\in\mathcal{B}_{1}$. For simplicity, the reader might like to consider the special case $G_{1}=G_{2}=D_{0}=D_{1}=1$ on a first reading.

To ease notation we let $\mathcal{V}=\{2^{u}5^{v}:\,u,v\in\mathbb{Z}_{\geq 0}\}$, and note that we have $d_{0},d_{1}\in\mathcal{V}$. By summing over all possibilities of $q^{\prime},g_{1}^{\prime},g_{2},d_{0},d_{1},b_{1}^{\prime},b_{2}^{\prime}$, we see that

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}S_{0},$$

where the supremum is over all choices of $Q_{1},G_{1},G_{2},D_{0},D_{1},E_{0}\geq 1$ which are powers of 10 and satisfy $Q_{1}G_{1}G_{2}D_{0}D_{1}E_{0}\ll X/NK$ and $G_{1}D_{1}\ll G_{2}$ and $S_{0}$ is given by

$$S_{0} =\sum^{\prime}_{\begin{subarray}{c}q^{\prime}\sim Q_{1}\\
g_{1}^{\prime}\sim G_{1}\\
g_{2}\sim G_{2}\end{subarray}}\sum^{\prime}_{\begin{subarray}{c}b_{1}^{\prime}<d_{0}q^{\prime}g_{2}\\
b_{2}^{\prime}<d_{0}d_{1}q^{\prime}g_{1}^{\prime}\end{subarray}}\sum^{\prime}_{\begin{subarray}{c}|\nu_{1}|\leq E_{0}/X\\
|\nu_{2}|\leq E_{0}/X\end{subarray}}F_{X}\Bigl(\frac{b_{1}^{\prime}}{d_{0}q^{\prime}g_{2}}+\nu_{1}\Bigr)F_{X}\Bigl(\frac{b_{2}^{\prime}}{d_{0}d_{1}q^{\prime}g_{1}^{\prime}}+\nu_{2}\Bigr).$$

In $S_{0}$, we have used $\sum^{\prime}$ to indicate that the summation is further constrained by the conditions

$$\begin{aligned}(q^{\prime},10)=(g_{1}^{\prime},10)=(b_{1}^{\prime},d_{0}q^{\prime}g_{2})=(b_{2}^{\prime},d_{0}d_{1}q^{\prime}g_{1}^{\prime})=1,\\ X(b_{1}^{\prime}/d_{0}q^{\prime}g_{2}+\nu_{1})\in\mathbb{Z},\qquad X(b_{2}^{\prime}/d_{0}d_{1}q^{\prime}g_{1}^{\prime}+\nu_{2})\in\mathbb{Z},\end{aligned}$$

which we suppressed for notational simplicity. We see that $g_{1}^{\prime},g_{2},b_{1}^{\prime},b_{2}^{\prime},\nu_{1},\nu_{2}$ each occur in only one of the two $F_{X}$ terms, and so given $d_{0},d_{1},q^{\prime}$ the remaining summation in $S_{0}$ factors into a product of two sums. Taking a supremum over all choices of $q^{\prime}$ in the first of these then gives

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{F}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}S_{1}S_{2}, \tag{14.2}$$

where

$$\begin{align*}S_{1}&=\sup_{\begin{subarray}{c}q^{\prime}\sim Q_{1}\\
(q^{\prime},10)=1\end{subarray}}\sum_{\begin{subarray}{c}g_{1}^{\prime}\sim G_{1}\\
(g_{1}^{\prime},10)=1\end{subarray}}\sum_{\begin{subarray}{c}b_{2}^{\prime}<d_{0}d_{1}q^{\prime}g_{1}^{\prime}\\
(b_{2}^{\prime},d_{0}d_{1}q^{\prime}g_{1}^{\prime})=1\end{subarray}}\sum_{\begin{subarray}{c}|\nu_{2}|\leq E_{0}/X\\
X(b_{2}^{\prime}/d_{0}d_{1}q^{\prime}g_{1}^{\prime}+\nu_{2})\in\mathbb{Z}\end{subarray}}F_{X}\Bigl(\frac{b_{2}^{\prime}}{d_{0}d_{1}q^{\prime}g_{1}^{\prime}}+\nu_{2}\Bigr), \tag{14.3}\\ S_{2}&=\sum_{\begin{subarray}{c}q^{\prime}\sim Q_{1}\\
(q^{\prime},10)=1\end{subarray}}\sum_{g_{2}\sim G_{2}}\sum_{\begin{subarray}{c}b_{1}^{\prime}<d_{0}q^{\prime}g_{2}\\
(b_{1}^{\prime},d_{0}q^{\prime}g_{2})=1\end{subarray}}\sum_{\begin{subarray}{c}|\nu_{1}|\leq E_{0}/X\\
X(b_{1}^{\prime}/d_{0}q^{\prime}g_{2}+\nu_{1})\in\mathbb{Z}\end{subarray}}F_{X}\Bigl(\frac{b_{1}^{\prime}}{d_{0}q^{\prime}g_{2}}+\nu_{1}\Bigr). \tag{14.4}\end{align*}$$

The bound (14.2) will be useful when $Q_{0}$ is small, but when $Q_{0}$ is large it is wasteful to sum over all these possibilities since we have not made use of the fact that $a_{1},a_{2}\in\mathcal{E}$, a small set. To obtain an alternative bound we first sum over all $a_{1}\in\mathcal{E}$, then all possibilities of $q$, $b_{2}$, $\nu_{2}$. This shows that

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}S_{0}^{\prime}, \tag{14.5}$$

where the supremum has the same constraints as before, and $S_{0}^{\prime}$ is given by

$$S_{0}^{\prime}=\sum^{\prime}_{a_{1}\in\mathcal{E}}\sum^{\prime}_{q^{\prime}\sim Q_{1}}\sum_{g_{1}^{\prime}\sim G_{1}}^{\prime}\sum^{\prime}_{\begin{subarray}{c}b_{2}^{\prime}<d_{0}d_{1}q^{\prime}g_{1}^{\prime}\end{subarray}}\sum^{\prime}_{|\nu_{2}|\leq E_{0}/X}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{b_{2}^{\prime}}{d_{0}d_{1}q^{\prime}g_{1}^{\prime}}+\nu_{2}\Bigr).$$

Here the summation in $S_{0}^{\prime}$ is constrained by

$$\begin{aligned}&(q^{\prime},10)=(g_{1}^{\prime},10)=(b_{2}^{\prime},d_{0}d_{1}q^{\prime}g_{1}^{\prime})=1,\\ &X(b_{2}^{\prime}/d_{0}d_{1}q^{\prime}g_{1}^{\prime}+\nu_{2})\in\mathbb{Z},\\ &\exists\,b_{1}^{\prime},g_{2}\text{ s.t. }\Bigl|\frac{a_{1}}{X}-\frac{b_{1}^{\prime}}{q^{\prime}d_{0}g_{2}}\Bigr|\leq\frac{E_{0}}{X},\,(b_{1}^{\prime},d_{0}q^{\prime}g_{2})=1,\,g_{2}\sim G_{2}.\end{aligned}$$

Again, taking a supremum over $q^{\prime}$ and factorizing the summation, we find that

$$S_{0}^{\prime}\ll S_{1}S_{3}, \tag{14.6}$$

where $S_{1}$ is as given by (14.3) above, and $S_{3}$ is given by

$$S_{3}=\sum_{a_{1}\in\mathcal{E}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)N(a_{1},d_{0}), \tag{14.7}$$

where

$$N(a_{1},d_{0})=\#\Bigl\{q^{\prime}\sim Q_{1}:\exists\,b_{1}^{\prime},g_{2}\text{ s.t. }\Bigl|\frac{a_{1}}{X}-\frac{b_{1}^{\prime}}{q^{\prime}d_{0}g_{2}}\Bigr|\leq\frac{E_{0}}{X},\,(b_{1}^{\prime},d_{0}q^{\prime}g_{2})=1,\,g_{2}\sim G_{2}\Bigr\}.$$

Putting together (14.2), (14.5), (14.6) we obtain

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}\min(S_{1}S_{2},S_{1}S_{3}),$$

as required. ∎

**Lemma 14.4.** Let $NK\geq X^{17/40}$ and let $S_{1},S_{2},S_{3}$ be as in Lemma 14.3. Let $Q_{1},G_{1},G_{2},D_{0},D_{1},E_{0}\geq 1$ be powers of 10 which satisfy $Q_{1}G_{1}G_{2}D_{0}D_{1}E_{0}\ll X/NK$ and $G_{1}\ll G_{2}$. Then we have

$$\min(S_{1}S_{2},S_{1}S_{3})\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon},$$

where $Q_{0}=Q_{1}G_{1}G_{2}D_{0}D_{1}$.

*Proof.* We first bound $S_{1},S_{2},S_{3}$ individually using Lemma 12.2, Lemma 10.6 and Lemma 10.7. We will then combine these bounds to give the desired result.

We first consider the quantity $N(a_{1},d_{0})$ occurring in $S_{3}$. If $q$ and $q^{\prime}$ are both counted by $N(a,d)$ then there exists $b,g$ and $b^{\prime},g^{\prime}$ such that $(b,qdg)=(b^{\prime},q^{\prime}dg^{\prime})=1$ and

$$\frac{a}{X}=\frac{b}{qdg}+O\Bigl(\frac{1}{NKQ_{0}}\Bigr)=\frac{b^{\prime}}{q^{\prime}dg^{\prime}}+O\Bigl(\frac{1}{NKQ_{0}}\Bigr).$$

Here we used the fact that $E_{0}/X\ll 1/NKQ_{0}$. The variables we consider satisfy $q,q^{\prime}\sim Q_{1}\ll Q_{0}/G_{1}G_{2}D_{0}D_{1}$ and $g,g^{\prime}\sim G_{2}$ and $d\sim D_{0}$. Thus

$$bq^{\prime}g^{\prime}-b^{\prime}qg\ll\frac{Q_{0}}{D_{0}D_{1}^{2}G_{1}^{2}NK}\ll\frac{Q_{0}}{D_{0}D_{1}NK}.$$

Let $h\ll Q_{0}/D_{0}D_{1}NK$ be such that $bq^{\prime}g^{\prime}-b^{\prime}qg=h$. There are $O(1+Q_{0}/D_{0}D_{1}NK)$ such choices of $h$. Given $q,g,b,h$ with $(qg,b)=1$, we then see

$$\begin{aligned}q^{\prime}g^{\prime}\equiv hb^{-1}\ (\mathrm{mod}\ qg),\\ b^{\prime}\equiv h(qg)^{-1}\ (\mathrm{mod}\ b).\end{aligned}$$

Since $q^{\prime}g^{\prime}\asymp qg$ and $b^{\prime}\asymp b$, there are $O(1)$ choices of $b^{\prime}$ and $q^{\prime}g^{\prime}$. Thus there are $O(Q_{0}^{\epsilon})$ such choices of $q^{\prime},g^{\prime},b^{\prime}$ by the divisor bound. Thus we find that

$$N(a_{1},d_{0})\ll Q_{0}^{\epsilon}+\frac{Q_{0}^{1+\epsilon}}{D_{0}D_{1}NK}.$$

Combining this with Lemma 12.2 gives the bound

$$S_{3}\ll X^{23/80}+\frac{Q_{0}X^{23/80}}{D_{0}D_{1}NK}. \tag{14.8}$$

We recall $Q_{0}=Q_{1}G_{1}G_{2}D_{0}D_{1}$ is the approximate size of $q$ and that $G_{1}\ll G_{2}$, $E_{0}Q_{0}\ll X/NK\ll X$. By Lemma 10.6 we have

$$\begin{align*}S_{1}&\ll(E_{0}D_{0}D_{1}Q_{1}G_{1}^{2})^{27/77}+\frac{E_{0}D_{0}D_{1}Q_{1}G_{1}^{2}}{X^{50/77}}\\ &\ll Q_{0}^{27/77}E_{0}^{27/77}, \tag{14.9}\\ S_{2}&\ll(E_{0}D_{0}Q_{1}^{2}G_{2}^{2})^{27/77}+\frac{Q_{1}^{2}G_{2}^{2}E_{0}D_{0}}{X^{50/77}}\\ &\ll\Bigl(\frac{Q_{0}^{2}E_{0}}{D_{0}D_{1}^{2}G_{1}^{2}}\Bigr)^{27/77}+\frac{Q_{0}^{2}E_{0}}{X^{50/77}D_{0}D_{1}G_{1}}. \tag{14.10}\end{align*}$$

Alternatively, we may bound $S_{1}$ using Lemma 10.7, which gives

$$\begin{align*}S_{1}&\ll(D_{0}D_{1}E_{0})^{27/77}(Q_{1}G_{1}^{2})^{1/21}+\frac{Q_{1}G_{1}^{2}(D_{0}D_{1})^{3/2}E_{0}^{5/6}}{X^{10/21}}\\ &\ll Q_{0}^{1/21}(D_{0}D_{1}E_{0})^{27/77}+\frac{Q_{0}G_{1}(D_{0}D_{1})^{1/2}E_{0}^{5/6}}{G_{2}X^{10/21}}. \tag{14.11}\end{align*}$$

If the first term in (14.11) dominates, then since $E_{0}\ll X/NKQ_{0}$, the bounds (14.11) and (14.10) give

$$\begin{aligned}S_{1}S_{2}&\ll E_{0}^{54/77}Q_{0}^{54/77+1/21}+\frac{Q_{0}^{2+1/21}E_{0}^{2}}{X^{50/77}}\\ &\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}\Bigl(1+\frac{1}{X^{50/77}}\Bigl(\frac{X}{NK}\Bigr)^{1+1/21+\epsilon}\Bigr).\end{aligned}$$

This shows $S_{1}S_{2}\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}$ in this case by recalling that $NK\gg X^{17/40}$ and verifying that $22/21\times 23/40<50/77$.

If instead the second term in (14.11) dominates, then by (14.9) and (14.11) (using $G_{1}\ll G_{2}$ and replacing $E_{0}^{5/6}$ with $E_{0}$ to simplify the expression), we have

$$S_{1}\ll\min\Bigl((Q_{0}E_{0})^{27/77},\frac{Q_{0}E_{0}(D_{0}D_{1})^{1/2}}{X^{10/21}}\Bigr). \tag{14.12}$$

Combining this with (14.10), we obtain

$$\begin{aligned}S_{1}S_{2}&\ll\Bigl(\frac{E_{0}Q_{0}^{2}}{G_{1}^{2}D_{0}D_{1}^{2}}\Bigr)^{27/77}\Bigl((E_{0}Q_{0})^{27/77}\Bigr)^{1/3}\Bigl(\frac{Q_{0}E_{0}(D_{0}D_{1})^{1/2}}{X^{10/21}}\Bigr)^{2/3}\\ &\qquad+\frac{Q_{0}^{2}E_{0}}{X^{50/77}D_{0}D_{1}G_{1}}\frac{Q_{0}E_{0}(D_{0}D_{1})^{1/2}}{X^{10/21}}\\ &\ll\frac{Q_{0}^{3/2}E_{0}^{6/5}}{X^{3/10}}+\frac{Q_{0}^{3}E_{0}^{2}}{X^{9/8}}.\end{aligned}$$

Here we have simplified the exponents appearing for an upper bound. We recall that $Q_{0}E_{0}\ll X/NK$ and (by assumption of the lemma) $NK\gg X^{17/40}$. These give

$$\frac{Q_{0}^{3/2}E_{0}^{6/5}}{X^{3/10}}\ll\frac{Q_{0}E_{0}}{X^{3/10}}(X^{23/40})^{1/2}\ll\frac{Q_{0}E_{0}}{X^{1/80}}.$$

Thus this term is $O(Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon})$, and so

$$S_{1}S_{2}\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}+\frac{Q_{0}^{3}E_{0}^{2}}{X^{9/8}}. \tag{14.13}$$

Similarly, we find that combining (14.12) and (14.8) gives

$$\begin{aligned}S_{1}S_{3}&\ll X^{23/80}(Q_{0}E_{0})^{27/77}+\frac{Q_{0}E_{0}(D_{0}D_{1})^{1/2}}{X^{10/21}}\frac{X^{23/80}Q_{0}}{D_{0}D_{1}NK}\\ &\ll X^{23/80}(Q_{0}E_{0})^{27/77}+\frac{Q_{0}^{2}E_{0}}{X^{3/16}NK}.\end{aligned}$$

Here we used $10/21-23/80>3/16$. Since $Q_{0}E_{0}\ll X/NK$ and $NK\gg X^{17/40}\gg X^{13/32+\epsilon}$, we see that

$$\frac{Q_{0}^{2}E_{0}}{X^{3/16}NK}\ll Q_{0}\frac{X^{13/16}}{(NK)^{2}}\ll Q_{0}^{1-\epsilon}\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}.$$

Thus we have

$$S_{1}S_{3}\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}+X^{23/80}(Q_{0}E_{0})^{27/77}. \tag{14.14}$$

Combining (14.13) and (14.14), we obtain

$$\min(S_{1}S_{2},S_{1}S_{3})\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}+\min\Bigl(X^{23/80}(Q_{0}E_{0})^{27/77},\frac{Q_{0}^{3}E_{0}^{2}}{X^{9/8}}\Bigr).$$

We find that

$$\begin{aligned}\min\Bigl(X^{23/80}(Q_{0}E_{0})^{27/77},\frac{Q_{0}^{3}E_{0}^{2}}{X^{9/8}}\Bigr)&\ll\Bigl(X^{23/80}(Q_{0}E_{0})^{27/77}\Bigr)^{77/100}\Bigl(\frac{Q_{0}^{3}E_{0}^{2}}{X^{9/8}}\Bigr)^{23/100}\\ &=\frac{Q_{0}^{96/100}E_{0}^{73/100}}{X^{(90-77)\times 23/8000}}\\ &\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}.\end{aligned}$$

Thus we have $\min(S_{1}S_{2},S_{3}S_{2})\ll Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}$ in all cases, as desired. ∎

Having established the technical Lemma 14.3 and Lemma 14.4, we are now in a position to prove Proposition 13.3.

*Proof of Proposition 13.3.* We wish to show that

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{(\log{X})^{5}}{(Q+E)^{\epsilon/4}}\frac{X}{NK}$$

in the region $X^{17/40}\leq NK$. Since $\mathcal{B}_{1}(N,K,\delta)\cap\mathcal{F}^{2}=\emptyset$ unless $Q+E\ll(X/NK)^{2}$ by Lemma 14.2, we may assume that $Q+E\ll(X/NK)^{2}$.

By Lemma 14.3 and Lemma 14.4 we have

$$\begin{aligned}\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)&\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}\min(S_{1}S_{2},S_{1}S_{3})\\ &\ll(\log{X})^{5}\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}\sum_{\begin{subarray}{c}d_{0},d_{1}\in\mathcal{V}\\
d_{0}\sim D_{0}\\
d_{1}\sim D_{1}\end{subarray}}Q_{0}^{1-\epsilon}E_{0}^{1-\epsilon}.\end{aligned}$$

There are $O(Q_{0}^{\epsilon/2})$ elements $d_{0},d_{1}\in\mathcal{V}$ with $d_{0},d_{1}\ll Q_{0}$. Thus, recalling that $Q_{0}E_{0}\ll X/NK$, we have

$$\begin{aligned}\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)&\ll\sup_{\begin{subarray}{c}Q_{1},G_{1},G_{2}\\
D_{0},D_{1},E_{0}\end{subarray}}(\log{X})^{5}Q_{0}^{1-\epsilon/2}E_{0}^{1-\epsilon}\\ &\ll(\log{X})^{5}\Bigl(\frac{X}{NK}\Bigr)^{1-\epsilon/2}.\end{aligned}$$

We recall that $Q+E\ll(X/NK)^{2}$, and so this gives

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{1}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{F}\cap\mathcal{E}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{(\log{X})^{5}X}{(Q+E)^{\epsilon/4}NK},$$

as required. ∎

## 15. Line Estimates

In this section we establish Proposition 13.4, which controls the contribution from pairs of angles which cause a large contribution to the bilinear sums considered in Section 13 to come from a line. If a line $L$ makes a large contribution, then $(a_{1},a_{2},X)$ must lie close to the low height plane orthogonal to this line. We note that we do not make use of the fact that these angles lie outside the major arcs, but it is vital that the angles are restricted to the small set $\mathcal{E}$.

**Lemma 15.1 (Line angles lie in low height plane).** Let $0<\delta<1$ and $K,N,X>1$ be reals with $\delta\geq N/X$ and $NK\geq X^{17/40}$. Let $\mathcal{B}_{2}=\mathcal{B}_{2}(N,K,\delta)$ be the set of integer pairs $(a_{1},a_{2})\in[0,X)^{2}$ such that there is a line $L$ through the origin such that

$$\#\{\mathbf{n}\in L\cap\mathbb{Z}^{3}:|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X,\,\|\mathbf{n}\|_{2}\leq N\}\gg\delta N^{2}K.$$

Then all pairs $(a_{1},a_{2})\in\mathcal{B}_{2}$ satisfy

$$v_{1}a_{1}+v_{2}a_{2}+v_{3}X+v_{4}=0$$

for some integers $v_{1},v_{2},v_{3},v_{4}\ll X/N^{2}K$ not all zero.

*Proof.* Let $\mathbf{v}=(v_{1},v_{2},v_{3})$ be a non-zero element of $\mathbb{Z}^{3}\cap L$ of smallest norm, and let $V=\|\mathbf{v}\|_{2}$ and $\epsilon_{1}=|v_{1}a_{1}+v_{2}a_{2}+v_{3}X|$. Then all of $\mathbb{Z}^{3}\cap L$ is generated by $\mathbf{v}$, and so

$$\#\{\mathbf{n}\in L\cap\mathbb{Z}^{3}:|n_{1}a_{1}+n_{2}a_{2}+n_{3}X|\leq\delta X,\,\|\mathbf{n}\|_{2}\leq N\}\ll\min\Bigl(\frac{N}{V},\frac{\delta X}{\epsilon_{1}}\Bigr).$$

By assumption, this is also $\gg\delta N^{2}K$, and so we obtain

$$V\ll\frac{1}{NK\delta}\ll\frac{X}{N^{2}K},\qquad\epsilon_{1}\ll\frac{X}{N^{2}K}.$$

Letting $v_{4}=-(v_{1}a_{1}+v_{2}a_{2}+v_{3}X)\in\{\pm\epsilon_{1}\}$ gives the result. ∎

**Lemma 15.2 (Sparse sets restricted to low height planes).** Let $\mathcal{C}\subseteq[0,X)$ be a set of integers. Then we have for any $V\geq 1$

$$\begin{split}\#\Bigl\{(a_{1},a_{2})\in\mathcal{C}^{2}:\exists(v_{1},v_{2},v_{3},v_{4})\in[-V,V]^{4}\backslash\{\mathbf{0}\}\text{ s.t. }v_{1}a_{1}+v_{2}a_{2}+v_{3}X+v_{4}=0\Bigr\}\\
\ll X^{o(1)}\Bigl(\#\mathcal{C}^{5/4}V^{2}+\frac{\#\mathcal{C}^{3/2}V^{3}}{X^{1/2}}\Bigr).\end{split}$$

*Proof.* Trivially there are $O(\#\mathcal{C}^{2})$ choices of $a_{1},a_{2}\in\mathcal{C}$, which gives the required bound if $V>\#\mathcal{C}^{3/8}$. In particular, we may assume that $V<\#\mathcal{C}\leq X$. There are $O(\#\mathcal{C})$ points with $a_{1}=0$ or $a_{2}=0$, so we may assume that $a_{1},a_{2}\neq 0$.

We first claim that there are

$$O(\#\mathcal{C}V^{2}X^{o(1)}) \tag{15.1}$$

choices of $v_{1}$, $v_{2}$, $v_{3}$, $v_{4}$, $a_{1}$, and $a_{2}$ satisfying $v_{1}a_{1}+v_{2}a_{2}+v_{3}X+v_{4}=0$ with at least one of $v_{1},v_{2},v_{3},v_{4}$ equal to $0$ and at least one of $v_{1},v_{2},v_{3},v_{4}$ non-zero. For example, if $v_{1}=0$ then there are $O(\#\mathcal{C}V^{2})$ choices of $a_{1},v_{3},v_{4}$, which then determines $v_{2}a_{2}$. Since there are no non-zero solutions to $v_{3}X+v_{4}=0$, this is non-zero and so there are $O(X^{\epsilon})$ choices of $v_{2},a_{2}$. The other cases are entirely analogous. Thus it suffices to consider pairs $(a_{1},a_{2})$ such that $v_{1}a_{1}+v_{2}a_{2}+v_{3}X+v_{4}=0$ for some $v_{1},v_{2},v_{3},v_{4}$ all non-zero. We let $\mathcal{C}_{2}$ denote the set of such pairs.

Given $a\in\mathbb{Z}$, let $M_{a}$ be the smallest value of $(c_{1}^{2}+c_{2}^{2})^{1/2}$ over all non-zero integers $c_{1},c_{2}$ such that $c_{1}\equiv c_{2}X\ (\mathrm{mod}\ a)$. We divide $\mathcal{C}$ into $O(\log{X})^{2}$ subsets localizing the size of $a<X$ and $M_{a}<X$ by considering the sets

$$\mathcal{C}(A,M)=\{a\in\mathcal{C}:\,a\sim A,\,M_{a}\sim M\}.$$

There are $O(M^{2})$ choices of $c_{1},c_{2}$ with $(c_{1}^{2}+c_{2}^{2})^{1/2}\leq M$, and given any such choice with $M<X$ there are $X^{o(1)}$ choices of $a|c_{1}-c_{2}X$ from the divisor bound (noting that this must be non-zero). Thus we have that

$$\#\mathcal{C}(A,M)\leq X^{o(1)}\min(\#\mathcal{C},M^{2}).$$

By Cauchy-Schwarz we have

$$\begin{align*}\sum_{(a_{1},a_{2})\in\mathcal{C}_{2}}1&\ll X^{o(1)}\#\mathcal{C}^{1/2}\sup_{A,M}\Bigl(\sum_{a_{1}\in\mathcal{C}}\Bigl(\sum_{\begin{subarray}{c}a_{2}\in\mathcal{C}(A,M)\\
(a_{1},a_{2})\in\mathcal{C}_{2}\end{subarray}}1\Bigr)^{2}\Bigr)^{1/2}\\ &\leq X^{o(1)}\#\mathcal{C}^{1/2}\sup_{A,M}N_{2}^{1/2}, \tag{15.2}\end{align*}$$

where

$$\begin{aligned}N_{2}&=\#\Bigl\{(a_{2},a_{2}^{\prime},a_{1})\in\mathcal{C}(A,M)^{2}\times\mathcal{C}:\,a_{1}=\frac{v_{2}a_{2}}{v_{1}X}+\frac{v_{3}}{v_{1}}+\frac{v_{4}}{v_{1}X}=\frac{v_{2}^{\prime}a_{2}^{\prime}}{v_{1}^{\prime}X}+\frac{v_{3}^{\prime}}{v_{1}^{\prime}}+\frac{v_{4}^{\prime}}{v_{1}^{\prime}X},\\ &\qquad\text{ for some integers }0<|v_{1}|,|v_{1}^{\prime}|,|v_{2}|,|v_{2}^{\prime}|,|v_{3}|,|v_{3}^{\prime}|,|v_{4}|,|v_{4}^{\prime}|\leq V,\,a_{1}a_{2}a_{2}^{\prime}\neq 0\Bigr\}.\end{aligned}$$

We wish to bound $N_{2}$. Given $v_{1},v_{1}^{\prime}$, let $d=\gcd(v_{1},v_{1}^{\prime})$ and $v_{1}=d\tilde{v}_{1}$, $v_{1}^{\prime}=d\tilde{v}_{1}^{\prime}$ so $\gcd(\tilde{v}_{1},\tilde{v}_{1}^{\prime})=1$. We split the count $N_{2}$ by considering $\max(\tilde{v}_{1},\tilde{v}_{1}^{\prime})\sim V_{1}$ for different choices of $V_{1}$. Since $V<X$, there are $O(\log{X})$ choices of $V_{1}$ we need to consider. This gives

$$N_{2}\ll(\log{X})\sup_{V_{1}}N_{3}(V_{1}), \tag{15.3}$$

where

$$\begin{aligned}&N_{3}(V_{1})=\#\Bigl\{(a_{2},a_{2}^{\prime},a_{1},d,\tilde{v}_{1},\tilde{v}_{1}^{\prime},v_{2},v_{3},v_{4},v_{2}^{\prime},v_{3}^{\prime},v_{4}^{\prime}):\,0<d\leq V/V_{1},a_{1}\in\mathcal{C}\backslash\{0\},\\ &\quad a_{1}d\tilde{v}_{1}\tilde{v}_{1}^{\prime}=\Bigl(\frac{v_{2}a_{2}}{X}+v_{3}+\frac{v_{4}}{X}\Bigr)\tilde{v}_{1}^{\prime}=\Bigl(\frac{v_{2}^{\prime}a_{2}^{\prime}}{X}+v_{3}^{\prime}+\frac{v_{4}^{\prime}}{X}\Bigr)\tilde{v}_{1},\,a_{2},a_{2}^{\prime}\in\mathcal{C}(A,M)\backslash\{0\},\\ &\quad 0<|\tilde{v}_{1}|,|\tilde{v}_{1}^{\prime}|,|v_{2}|,|v_{2}^{\prime}|,|v_{3}|,|v_{3}^{\prime}|,|v_{4}|,|v_{4}^{\prime}|\leq V,\,\max(|\tilde{v}_{1}|,|\tilde{v}_{1}^{\prime}|)\sim V_{1},\,\gcd(\tilde{v}_{1},\tilde{v}_{1}^{\prime})=1\Bigr\}.\end{aligned}$$

We wish to show that $N_{3}(V_{1})\ll X^{o(1)}(\#\mathcal{C}^{3/2}V^{4}+\#\mathcal{C}^{2}V^{6}/X)$ for any choice of $0<V_{1}<V$. By symmetry we may assume $|\tilde{v}_{1}|\geq|\tilde{v}_{1}^{\prime}|$, so $|\tilde{v}_{1}|\sim V_{1}$. Let $b_{1}=\tilde{v}_{1}^{\prime}v_{2}$, $b_{2}=-\tilde{v}_{1}v_{2}^{\prime}$, $b_{3}=\tilde{v}_{1}^{\prime}v_{3}-\tilde{v}_{1}v_{3}^{\prime}$ and $b_{4}=\tilde{v}_{1}^{\prime}v_{4}-\tilde{v}_{1}v_{4}^{\prime}$. We see that any solution counted by $N_{3}(V_{1})$ must give a solution to

$$b_{1}a_{2}+b_{2}a_{2}^{\prime}+b_{3}X+b_{4}=0$$

with $0\leq|b_{1}|,|b_{2}|,|b_{3}|,|b_{4}|\leq 2V_{1}V$ and $b_{1},b_{2}\neq 0$.

There are $O(V_{1}^{3}V^{3})$ choices of $b_{2},b_{3},b_{4}$ and $O(\#\mathcal{C})$ choices of $a_{2}^{\prime}$. Given such a choice of $b_{2},b_{3},b_{4},a_{2}^{\prime}$, there are $O(X^{o(1)})$ choices of $b_{1}$ and $a_{2}$ by the divisor bound, since $b_{1}a_{2}=-b_{2}a_{2}^{\prime}-b_{3}X-b_{4}$ and $b_{1}a_{2}$ is non-zero. Given $b_{1},b_{2}$ there are $O(X^{o(1)})$ choices of $\tilde{v}_{1},\tilde{v}_{1}^{\prime},v_{2},v_{2}^{\prime}$ by the divisor bound (recall $b_{1},b_{2}\neq 0$). Given $\tilde{v}_{1},\tilde{v}_{1}^{\prime}$ and $b_{3}$ we see that

$$v_{3}\equiv b_{3}\tilde{v}_{1}^{\prime}{}^{-1}\ (\mathrm{mod}\ \tilde{v}_{1}).$$

Thus there are $O(V/V_{1})$ choices of $v_{3}$ (here we use the fact that $\gcd(\tilde{v}_{1},\tilde{v}_{1}^{\prime})=1$). Given $v_{1},\tilde{v}_{1},b_{3}$ and such a choice of $v_{3}$ there is just one choice of $v_{3}^{\prime}$. Similarly, there are $O(V/V_{1})$ choices of $v_{4},v_{4}^{\prime}$ given $\tilde{v}_{1},\tilde{v}_{1}^{\prime}$ and $b_{4}$. Given $\tilde{v}_{1},v_{2},v_{3},v_{4},a_{2}$, there are $O(X^{o(1)})$ choices of $d,a_{1}$ since $da_{1}\tilde{v}_{1}X=v_{2}a_{2}+v_{3}X+v_{4}$ and $da_{1}\tilde{v}_{1}X\neq 0$. Putting this all together, we have

$$N_{3}(V_{1})\ll X^{o(1)}\#\mathcal{C}V_{1}V^{5}. \tag{15.4}$$

This bound will be good for us if $V_{1}$ is small, but we need a different argument if $V_{1}$ is large.

We note that

$$b_{3}=-\frac{b_{1}a_{2}+b_{2}a_{2}^{\prime}+b_{4}}{X}\ll\frac{VV_{1}A}{X}.$$

We make a choice of $a_{2},a_{2}^{\prime},b_{1}$, for which there are $\ll VV_{1}X^{o(1)}\min(M^{4},\#\mathcal{C}^{2})$ possibilities counted by $N_{3}(V_{1})$. We see that $b_{3},b_{4}$ satisfy

$$b_{3}X+b_{4}\equiv b_{1}a_{2}\ (\mathrm{mod}\ a_{2}^{\prime}).$$

Let $b_{3,0},b_{4,0}$ be a solution to this congruence with $b_{3,0}^{2}+b_{4,0}^{2}$ minimal. We may assume that $b_{3,0}\ll VV_{1}A/X$ and $b_{4,0}\ll VV_{1}$ since otherwise there are no possible $b_{3},b_{4}$. All pairs $b_{3},b_{4}$ satisfying the congruence are then of the form $(b_{3},b_{4})=(b_{3,0}+b_{3}^{\prime},b_{4,0}+b_{4}^{\prime})$ for some integers $b_{3}^{\prime},b_{4}^{\prime}$ satisfying $b_{3}^{\prime}X+b_{4}^{\prime}\equiv 0\ (\mathrm{mod}\ a_{2}^{\prime})$ and $b_{3}^{\prime}\ll VV_{1}A/X$, $b_{4}^{\prime}\ll VV_{1}$. This forces $b_{3}^{\prime}\mathbf{e}_{1}+b_{4}^{\prime}\mathbf{e}_{2}$ to lie in a lattice $\Lambda\subset\mathbb{Z}^{2}$ of determinant $a_{2}^{\prime}$, where $\mathbf{e}_{1},\mathbf{e}_{2}$ are the standard basis vector of $\mathbb{Z}^{2}$. Let $\phi:\mathbb{R}^{2}\rightarrow\mathbb{R}^{2}$ be the linear map which is a dilation by a factor $X/A$ in the $\mathbf{e}_{1}$ direction, and $\Lambda^{\prime}=\phi(\Lambda)$, a lattice in $\mathbb{R}^{2}$ of determinant $a_{2}X/A\asymp X$.

Let $\Lambda^{\prime}$ have a Minkowski-reduced basis $\{\mathbf{v}_{1},\mathbf{v}_{2}\}$. We recall this means that $\|\mathbf{v}_{1}\|_{2}\cdot\|\mathbf{v}_{2}\|_{2}\asymp\det(\Lambda)=a_{2}^{\prime}X/A\asymp X$ and $\|n_{1}\mathbf{v}_{1}+n_{2}\mathbf{v}_{2}\|_{2}\asymp\|n_{1}\mathbf{v}_{1}\|_{2}+\|n_{2}\mathbf{v}_{2}\|_{2}$. From the definition of $M_{a}$, we see that the smallest non-zero vector in $\Lambda$ has length at least $M/10$, and so since $\phi$ can only increase the length of vectors we have $\|\mathbf{v}_{1}\|_{2},\|\mathbf{v}_{2}\|_{2}\geq M/10$.

The set of vectors $b_{3}^{\prime}\mathbf{e}_{1}+b_{4}^{\prime}\mathbf{e}_{2}$ in $\Lambda$ inside the bounded region $|b_{3}^{\prime}|\ll VV_{1}A/X$, $|b_{4}^{\prime}|\ll VV_{1}$ can be injected by $\phi$ into the set $\{\mathbf{x}\in\Lambda^{\prime}:\,\|\mathbf{x}\|_{2}\leq CVV_{1}\}$ for some suitably large constant $C$. Thus, provided $C$ is sufficiently large so that we also have $\|n_{1}\mathbf{v}_{1}+n_{2}\mathbf{v}_{2}\|_{2}\geq\max_{i}\|n_{i}\mathbf{v}_{i}\|_{2}/C$, we see that the number of pairs $(b_{3}^{\prime},b_{4}^{\prime})$ is bounded by

$$\begin{aligned}\#\{\mathbf{x}\in\Lambda^{\prime}:\|\mathbf{x}\|_{2}\leq CVV_{1}\}&=\#\Bigl\{(n_{1},n_{2})\in\mathbb{Z}^{2}:\,\|n_{1}\mathbf{v}_{1}+n_{2}\mathbf{v}_{2}\|_{2}\leq CVV_{1}\}\\ &\leq\#\Bigl\{(n_{1},n_{2})\in\mathbb{Z}^{2}:\,|n_{1}|\leq C^{2}\frac{VV_{1}}{\|\mathbf{v}_{1}\|_{2}},|n_{2}|\leq C^{2}\frac{VV_{1}}{\|\mathbf{v}_{2}\|_{2}}\Bigr\}\\ &\ll\Bigl(1+\frac{VV_{1}}{\|\mathbf{v}_{1}\|_{2}}\Bigr)\Bigl(1+\frac{VV_{1}}{\|\mathbf{v}_{2}\|_{2}}\Bigr)\\ &\ll 1+\frac{VV_{1}}{M}+\frac{V^{2}V_{1}^{2}}{\det(\Lambda^{\prime})}\\ &\ll 1+\frac{VV_{1}}{M}+\frac{V^{2}V_{1}^{2}}{X}.\end{aligned}$$

Here we used the fact that $\|\mathbf{v}_{1}\|_{2},\|\mathbf{v}_{2}\|_{2}\gg M$ and $\|\mathbf{v}_{1}\|_{2}\cdot\|\mathbf{v}_{2}\|_{2}\asymp\det(\Lambda^{\prime})$ in the penultimate line, and $\det(\Lambda^{\prime})\asymp X$ in the final line.

Given any choice of $a_{2},a_{2}^{\prime},b_{1},b_{3},b_{4}$, we see that $b_{2}$ is then determined uniquely by $b_{1}a_{2}+b_{2}a_{2}^{\prime}=b_{3}X+b_{4}$, since we have already chosen all the other terms. As before, given $a_{2}$, $a_{2}^{\prime}$, $b_{1}$, $b_{2}$, $b_{3}$, $b_{4}$ there are $O(X^{o(1)}V^{2}/V_{1}^{2})$ choices of $\tilde{v}_{1}$, $\tilde{v}_{1}^{\prime}$, $v_{2}$, $v_{3}$, $v_{4}$, $v_{2}^{\prime}$, $v_{3}^{\prime}$, $v_{4}^{\prime}$, $d$, $a_{1}$. Putting this all together, we obtain the bound

$$N_{3}(V_{1})\ll X^{o(1)}\frac{V^{3}}{V_{1}}\min(M^{4},\#\mathcal{C}^{2})\Bigl(1+\frac{VV_{1}}{M}+\frac{V^{2}V_{1}^{2}}{X}\Bigr).$$

Since $\min(M^{4},\#\mathcal{C}^{2})\leq\min(M\#\mathcal{C}^{3/2},\#\mathcal{C}^{2})$ this gives

$$N_{3}(V_{1})\ll\Bigl(\#\mathcal{C}^{2}\frac{V^{3}}{V_{1}}+\#\mathcal{C}^{3/2}V^{4}+\frac{\#\mathcal{C}^{2}V^{6}}{X}\Bigr)X^{o(1)}. \tag{15.5}$$

Combining (15.4) and (15.5), we obtain

$$\begin{align*}N_{3}(V_{1})&\ll X^{o(1)}\min\Bigl(\#\mathcal{C}V_{1}V^{5},\#\mathcal{C}^{2}\frac{V^{3}}{V_{1}}+\#\mathcal{C}^{3/2}V^{4}+\frac{\#\mathcal{C}^{2}V^{6}}{X}\Bigr)\\ &\ll X^{o(1)}\Bigl(\Bigl(\#\mathcal{C}V_{1}V^{5}\Bigr)^{1/2}\Bigl(\#\mathcal{C}^{2}\frac{V^{3}}{V_{1}}\Bigr)^{1/2}+\#\mathcal{C}^{3/2}V^{4}+\frac{\#\mathcal{C}^{2}V^{6}}{X}\Bigr)\\ &\ll X^{o(1)}\Bigl(\#\mathcal{C}^{3/2}V^{4}+\frac{\#\mathcal{C}^{2}V^{6}}{X}\Bigr). \tag{15.6}\end{align*}$$

We substitute (15.3) and (15.6) into (15.2), and obtain

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{C}_{2}\end{subarray}}1\ll X^{o(1)}\Bigl(\#\mathcal{C}^{5/4}V^{2}+\frac{\#\mathcal{C}^{3/2}V^{3}}{X^{1/2}}\Bigr).$$

We recall from (15.1) that terms with $v_{1}v_{2}v_{3}v_{4}a_{1}a_{2}=0$ contribute a total $O(\#\mathcal{C}V^{2}X^{o(1)})$, which is negligible compared with the $\#\mathcal{C}^{5/4}V^{2}$ term above. Thus we obtain the result. ∎

We see that Lemma 15.2 improves on the trivial bound $O(X^{o(1)}\min(V^{3}\#\mathcal{C},\#\mathcal{C}^{2}))$ if $V^{8/3+\epsilon}\ll\#\mathcal{C}\ll V^{4-\epsilon}+X^{1-\epsilon}$.

*Proof of Proposition 13.4.* We wish to show that

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{2}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}^{\prime}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\frac{X^{1-\epsilon}}{NK}$$

in the region $N\gg X^{9/25}$. We recall that

$$\mathcal{E}^{\prime}=\Bigl\{a<X:F_{X}\Bigl(\frac{a}{X}\Bigr)\sim\frac{1}{B}\Bigr\}\subseteq\mathcal{E}$$

for some $B\ll X^{23/80}$. Trivially, we have that

$$\sum_{a_{1},a_{2}\in\mathcal{E}^{\prime}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\leq\frac{(\#\mathcal{E}^{\prime})^{2}}{B^{2}}.$$

By Lemma 10.4, we have

$$\#\mathcal{E}^{\prime}\ll B^{235/154}X^{59/433}. \tag{15.7}$$

This gives

$$\sum_{a_{1},a_{2}\in\mathcal{E}^{\prime}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll B^{81/77}X^{118/433}\ll BX^{23/80-\epsilon}$$

on verifying that $4/77\times 23/80+118/433<23/80$. This gives the required bound if $NK\ll X^{57/80}/B$.

Alternatively, if $NK\gg X^{57/80}/B$, we use Lemmas 15.1 and 15.2 to bound $\#(\mathcal{B}_{2}\cap(\mathcal{E}^{\prime})^{2})$, and obtain

$$\begin{align*}\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{2}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}^{\prime}\end{subarray}}&F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\leq\frac{\#(\mathcal{B}_{2}(N,K,\delta)\cap(\mathcal{E}^{\prime})^{2})}{B^{2}}\\ &\hspace{-28.45274pt}\leq\frac{1}{B^{2}}\#\Bigl\{a_{1},a_{2}\in\mathcal{E}^{\prime}:\exists\mathbf{v}\in\mathbb{Z}^{4}\backslash\{\mathbf{0}\}\text{ s.t. }\|\mathbf{v}\|_{2}\ll\frac{X}{N^{2}K},\mathbf{v}\cdot\mathbf{a}=0\Bigr\}\\ &\hspace{-28.45274pt}\ll\frac{X^{o(1)}}{B^{2}}\Bigl((\#\mathcal{E}^{\prime})^{5/4}\Bigl(\frac{X}{N^{2}K}\Bigr)^{2}+\frac{(\#\mathcal{E}^{\prime})^{3/2}}{X^{1/2}}\Bigl(\frac{X}{N^{2}K}\Bigr)^{3}\Bigr). \tag{15.8}\end{align*}$$

Here we have written $\mathbf{a}$ for the vector $(a_{1},a_{2},X,1)\in\mathbb{Z}^{4}$.

Since $NK\gg X^{57/80}/B$, we have $X/NK\ll X^{23/80}B$. Combining this bound with (15.7), we obtain a bounds for $(\#\mathcal{E}^{\prime})^{5/4}B^{-2}X/NK$ and $(\#\mathcal{E}^{\prime})^{3/2}B^{-2}X^{-1/2}(X/NK)^{2}$ of the form $X^{a}B^{b}$ for some $b>0$. Since we are only considering $B\ll X^{23/80}$, these expressions are maximized when $B\asymp X^{23/80}$. When $B\asymp X^{23/80}$ we have $\#\mathcal{E}^{\prime}\ll X^{23/40}$ and $X/NK\ll X^{23/40}$. Thus we obtain the bounds

$$\begin{aligned}\frac{(\#\mathcal{E}^{\prime})^{5/4}}{B^{2}}\frac{X}{NK}&\ll X^{115/160}=X^{23/32},\\ \frac{(\#\mathcal{E}^{\prime})^{3/2}}{B^{2}X^{1/2}}\Bigl(\frac{X}{NK}\Bigr)^{2}&\ll X^{75/80}=X^{15/16}.\end{aligned}$$

Substituting these bounds into (15.8) gives

$$\sum_{\begin{subarray}{c}(a_{1},a_{2})\in\mathcal{B}_{2}(N,K,\delta)\\
a_{1},a_{2}\in\mathcal{E}^{\prime}\end{subarray}}F_{X}\Bigl(\frac{a_{1}}{X}\Bigr)F_{X}\Bigl(\frac{a_{2}}{X}\Bigr)\ll\Bigl(\frac{X^{23/32}}{N^{2}}+\frac{X^{15/16}}{N^{3}}\Bigr)\frac{X^{1+o(1)}}{NK}.$$

We can then verify that $2\times 9/25>23/32$ and that $3\times 9/25>15/16$, so for $N\gg X^{9/25}$ this is $O(X^{1-\epsilon}/NK)$, as required. ∎

## 16. Modifications for Theorem 1.2

Theorem 1.2 follows from essentially the same overall approach as in Theorem 1.1. We only provide a brief sketch the proof, leaving the complete details to the interested reader. When $q$ is large, there is negligible benefit from using the $235/154^{th}$ moment, so we just use $\ell^{1}$ bounds. For $Y=q^{k}$ a power of $q$, we let

$$F_{Y}(\theta)=Y^{-\log(q+s)/\log{q}}\Bigl|\sum_{n<Y}\mathbf{1}_{\mathcal{A}}(n)e(n\theta)\Bigr|=\prod_{i=0}^{k-1}\frac{1}{q-s}\Bigl|\sum_{\begin{subarray}{c}n_{i}<q\\
n_{i}\notin\mathcal{B}\end{subarray}}e(n_{i}q^{i}\theta)\Bigr|.$$

The inner sum is $\leq\min(q-s,\,s+2/\|q^{i}\theta\|)$. Thus, similarly to Lemma 10.3, we find

$$\begin{align*}\sum_{t<Y}F_{Y}\Bigl(\frac{t}{Y}\Bigr)&\ll\frac{1}{(q-s)^{k}}\prod_{i=0}^{k-1}\Bigl|\sum_{t_{i}<q}\min\Bigl(q-s,\frac{q}{t_{i}}+\frac{q}{q-t_{i}}+s\Bigr)\Bigr|\\ &=O\Bigl(\frac{q\log{q}+qs}{q-s}\Bigr)^{k}. \tag{16.1}\end{align*}$$

In particular, for $q$ large enough in terms of $\epsilon$ and $s\leq q^{23/80}$, this is $O(Y^{23/80+\epsilon})$. We can use this bound in place of Lemma 10.3 and Lemma 10.4 throughout the argument with the same (or stronger) consequences. This gives the first part of Theorem 1.2.

For the second part of Theorem 1.2, we see that in the special case $\mathcal{B}=\{0,\dots,s-1\}$ we have

$$\Bigl|\sum_{\begin{subarray}{c}n_{i}<q\\
n_{i}\notin\mathcal{B}\end{subarray}}e(n_{i}\theta)\Bigr|=\Bigl|\frac{e((q-s)\theta)-1}{e(\theta)-1}\Bigr|\leq\min\Bigl(q-s,\frac{2}{\|\theta\|}\Bigr).$$

Using this bound, get a corresponding improvement on (16.1), which gives

$$\begin{align*}\sum_{t<Y}F_{Y}\Bigl(\frac{t}{Y}\Bigr)&\ll\frac{1}{(q-s)^{k}}\prod_{i=0}^{k-1}\sum_{t_{i}<q}\min\Bigl(q-s,\frac{q}{t_{i}}+\frac{q}{q-t_{i}}\Bigr)\\ &=O\Bigl(\frac{q\log{q}+q-s}{q-s}\Bigr)^{k}. \tag{16.2}\end{align*}$$

If $s\leq q-q^{57/80}$ and $q$ is sufficiently large in terms of $\epsilon$, this gives a bound $Y^{23/80+\epsilon}$. As before, using this bound in place of Lemma 10.3 and Lemma 10.4 throughout gives the result.

For the results mentioned after Theorem 1.2, we find that in the further restricted ranges $s\leq q^{1/4-\delta}$ (or $s\leq q-q^{3/4+\delta}$ if $\mathcal{B}=\{0,\dots,s-1\}$), the bound (16.1) (or (16.2)) give an $\ell^{1}$ bound of $Y^{1/4-\delta/2}$. Following this through the argument, we obtain a wider Type II range and can estimate bilinear sums provided $N\in[X^{5/16},X^{1/2}]$ instead of $[X^{9/25},X^{17/40}]$. By symmetry, we can then also estimate terms in $N\in[X^{1/2},X^{11/16}]$. This allows us to obtain asymptotic estimates for all the terms in the right hand side of the identity

$$S(\mathcal{A},X^{1/2})=S(\mathcal{A},X^{3/8-2\epsilon})-\sum_{X^{3/8-2\epsilon}\leq p<X^{1/2}}S(\mathcal{A}_{p},p),$$

by the equivalents of Proposition 6.1 and Proposition 6.2 adapted to this larger Type II range.

## 17. Acknowledgments

We thank Ben Green for introducing the author to this problem, Xuancheng Shao for useful discussions and Fabian Karwatowski for some important corrections. We also thank the anonymous referee for many helpful suggestions and corrections. The author is supported by a Clay Research Fellowship and a Fellowship by Examination of Magdalen College, Oxford. Part of this work was performed whilst the author was visiting Stanford university, whose hospitality is gratefully acknowledged.

## References

- [1] William D. Banks, Alessandro Conflitti, and Igor E. Shparlinski. Character sums over integers with restricted $g$-ary digits. Illinois J. Math., 46(3):819–836, 2002.
- [2] William D. Banks and Igor E. Shparlinski. Arithmetic properties of numbers with restricted digits. Acta Arith., 112(4):313–332, 2004.
- [3] Jean Bourgain. Prescribing the binary digits of primes, II. Israel J. Math., 206(1):165–182, 2015.
- [4] Sylvain Col. Diviseurs des nombres ellipséphiques. Period. Math. Hungar., 58(1):1–23, 2009.
- [5] Jean Coquet. On the uniform distribution modulo one of some subsequences of polynomial sequences.  J. Number Theory, 10(3):291–296, 1978.
- [6] Jean Coquet. On the uniform distribution modulo one of subsequences of polynomial sequences. II.  J. Number Theory, 12(2):244–250, 1980.
- [7] Cécile Dartyge and Christian Mauduit. Nombres presque premiers dont l’écriture en base $r$ ne comporte pas certains chiffres.  J. Number Theory, 81(2):270–291, 2000.
- [8] Cécile Dartyge and Christian Mauduit. Ensembles de densité nulle contenant des entiers possédant au plus deux facteurs premiers.  J. Number Theory, 91(2):230–255, 2001.
- [9] Harold Davenport. Indefinite quadratic forms in many variables. II. Proc. London Math. Soc. (3), 8:109–126, 1958.
- [10] Harold Davenport. Multiplicative number theory, volume 74 of Graduate Texts in Mathematics. Springer-Verlag, New York, third edition, 2000. Revised and with a preface by Hugh L. Montgomery.
- [11] Michael Drmota and Christian Mauduit. Weyl sums over integers with affine digit restrictions.  J. Number Theory, 130(11):2404–2427, 2010.
- [12] Paul Erdős, Christian Mauduit, and András Sárközy. On arithmetic properties of integers with missing digits. I. Distribution in residue classes.  J. Number Theory, 70(2):99–120, 1998.
- [13] Paul Erdős, Christian Mauduit, and András Sárközy. On arithmetic properties of integers with missing digits. II. Prime factors. Discrete Math., 200(1-3):149–164, 1999. Paul Erdős memorial collection.
- [14] John Friedlander and Henryk Iwaniec. Opera de cribro, volume 57 of American Mathematical Society Colloquium Publications. American Mathematical Society, Providence, RI, 2010.
- [15] Glyn Harman. Prime-detecting sieves, volume 33 of London Mathematical Society Monographs Series. Princeton University Press, Princeton, NJ, 2007.
- [16] Sergei Konyagin. Arithmetic properties of integers with missing digits: distribution in residue classes. Period. Math. Hungar., 42(1-2):145–162, 2001.
- [17] Christian Mauduit and Joël Rivat. Sur un problème de Gelfond: la somme des chiffres des nombres premiers. Ann. of Math. (2), 171(3):1591–1646, 2010.
- [18] Hugh L. Montgomery and Robert C. Vaughan. Multiplicative number theory. I. Classical theory, volume 97 of Cambridge Studies in Advanced Mathematics. Cambridge University Press, Cambridge, 2007.

[^1]: A Mathematica® file detailing this computation is included with this article on arxiv.org.

[^2]: A Mathematica® file detailing this computation is included with this article on arxiv.org.

[^3]: A Mathematica® file detailing this computation is included with this article on arxiv.org.
