where $\mathcal P$ runs over the set of prime ideals of $\mathbb Z_k$. Hence

$$
\mathcal B=\prod_{\mathcal P}\mathcal P^{\max\{0,m_{\mathcal P}(\alpha)\}},\qquad
\mathcal C=\prod_{\mathcal P}\mathcal P^{\max\{0,-m_{\mathcal P}(\alpha)\}}.
$$

Recall that the absolute norm $\mathbb N\mathcal P$ of $\mathcal P$ is $\mathbb N\mathcal P=\operatorname{Card}(\mathbb Z_k/\mathcal P)$. If $v\in M_k$ is the ultrametric place associated to $\mathcal P$ and $d_v$ the local degree, then

$$
|\alpha|_v^{d_v}=\mathbb N\mathcal P^{-m_{\mathcal P}(\alpha)}
$$

(the product of the left hand side for all ultrametric $v$, as well as the product of the left hand side for all prime ideals $\mathcal P$, is $1/|\mathbb N(\alpha)|$, where $\mathbb N(\alpha)$ is the norm of $\alpha$) ; indeed, for $\gamma\in\mathbb Z_k$ and $m\geq 1$, we have

$$
\gamma\in\mathcal P^m\Longleftrightarrow|\gamma|_v^{d_v}\leq\mathbb N\mathcal P^{-m}.
$$

Using remark 1, we conclude

$$
\mathcal C=\{\gamma\in\mathbb Z_k\,;\,|\gamma|_v\leq|\alpha|_v^{-1}\text{ for all ultrametric }v\in M_k\}=\{\gamma\in\mathbb Z_k\,;\,\gamma\alpha\in\mathbb Z_k\}
$$

and

$$
\mathcal B=\{\gamma\alpha\,;\,\gamma\in\mathcal C\}.
$$

Further, by the multiplicativity property of $\mathbb N$, we deduce from lemma 3.10:

$$
\mathbb N\mathcal C=\prod_{\mathcal P}\mathbb N\mathcal P^{\max\{0,-m_{\mathcal P}(\alpha)\}}
=\prod_{\substack{v\\\text{ultrametric}}}\max\{1,|\alpha|_v^{-d_v}\}=a_0.
$$

**1** Usual height and size There are several other notions of heights or size (in French : “taille”) for algebraic numbers. Here are a few examples, with comparisons. Usually, a good notion of height includes the property that the set of algebraic numbers of bounded height and degree is finite. To give estimates for the number of elements of such sets is also an interesting question (see the reference to Schanuel in [L4]).

The *usual height* $H(f)$ of a polynomial $f(X)=a_0X^d+a_1X^{d-1}+\cdots+a_d\in\mathbb C[X]$ is the maximum of the complex modulus of its coefficients :

$$
H(f)=\max\{|a_0|,\ldots,|a_d|\}.
$$

The *usual height* $H(\alpha)$ of an algebraic number $\alpha$ is the usual height of its minimal polynomial over $\mathbb Z$.

The *house* of an algebraic number is the maximum of the modulus of its conjugates in $\mathbb C$ :

$$
|\alpha|=\max\{|\alpha_1|,\ldots,|\alpha_d|\}
$$

when the minimal polynomial of $\alpha$ is written in $\mathbb C[X]$ as

$$
f(X)=a_0X^d+\cdots+a_d=a_0\prod_{i=1}^d(X-\alpha_i).
$$

The *denominator* $\operatorname{den}(\alpha)$ of $\alpha$ is the positive generator of the ideal of $D\in\mathbb Z$ for which $D\alpha$ is an algebraic integer; it is a divisor of $a_0$.

Among several notions of *size*, the most frequently used is

$$
s(\alpha)=\log\max\{\operatorname{den}(\alpha)\,;\,|\alpha|\}.
$$

**Lemma 3.11.** — For $\alpha\in\overline{\mathbb Q}$ of degree $d$, we have

$$(3.12)\quad \frac{1}{d}\log H(\alpha)-\log 2\leq h(\alpha)\leq\frac{1}{d}\log H(\alpha)+\frac{1}{2d}\log(d+1)$$