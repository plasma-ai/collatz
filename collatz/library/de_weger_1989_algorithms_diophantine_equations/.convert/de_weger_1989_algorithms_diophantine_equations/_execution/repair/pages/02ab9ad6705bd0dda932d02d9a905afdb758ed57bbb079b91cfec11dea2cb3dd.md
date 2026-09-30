We assume that the reader is familiar with the field of $p$-adic numbers $\mathbb{Q}_p$ and the $p$-adic valuation $\operatorname{ord}_p$. Note that the ordinary $\operatorname{ord}_p$ as defined in $\mathbb{Q}_p$ coincides with the definition given in Section 2.1. We denote by $\Omega_p$ the completion of the algebraic closure of $\mathbb{Q}_p$, i.e. the field to which all $p$-adic theory is applied.

Every nonzero number $\alpha\in\mathbb{Q}_p$ has a $p$-adic expansion.

$$
\alpha=\sum_{i=k}^{\infty}u_i\cdot p^i,
$$

where $k=\operatorname{ord}_p(\alpha)$ and the $p$-adic digits $u_i$ are in $\{0,1,\ldots,p-1\}$, with $u_k\ne0$. The number $0$ can be represented in this way by taking $k=0$ and all digits equal to $0$, and $\operatorname{ord}_p(0)=\infty$ by definition. If $\operatorname{ord}_p(\alpha)\geq0$ then $\alpha$ is called a $p$-adic integer. The set of $p$-adic integers is denoted by $\mathbb{Z}_p$. A $p$-adic unit is an $\alpha\in\mathbb{Q}_p$ with $\operatorname{ord}_p(\alpha)=0$. For any $p$-adic integer $\alpha$ and any $\mu\in\mathbb{N}_0$ there exists a unique rational integer $\alpha^{(\mu)}=\sum_{i=0}^{\mu-1}u_i\cdot p^i$ satisfying

$$
\operatorname{ord}_p(\alpha-\alpha^{(\mu)})\geq\mu,\quad 0\leq\alpha^{(\mu)}\leq p^\mu-1.
$$

For $\operatorname{ord}_p(\alpha)\geq k$ we also write $\alpha\equiv0\pmod{p^k}$. The $p$-adic norm is defined by

$$
|\alpha|_p=p^{-\operatorname{ord}_p(\alpha)}.
$$

In Section 2.1 we have seen how to define $\operatorname{ord}_p$ and $\operatorname{ord}_p$ on algebraic extensions of $\mathbb{Q}$. For any $\alpha\in\Omega_p$ with $\operatorname{ord}_p(\alpha)>1/(p-1)$ we can define the $p$-adic logarithm $\log_p(1+\alpha)$ by the Taylor series

$$
\log_p(1+\alpha)=\alpha-\alpha^2/2+\alpha^3/3-\ldots.
$$

This logarithmic function has the well known properties of a logarithm, such as $\log_p(\xi_1\cdot\xi_2)=\log_p(\xi_1)+\log_p(\xi_2)$ for all $\xi_1,\xi_2$ for which it is defined. Further, $\log_p(\xi)=0$ if and only if $\xi$ is a root of unity. In $\mathbb{Q}_p$ the only roots of unity are the $(p-1)$ th roots of unity (if $p$ is odd). Using these properties, this logarithmic function can be extended to all $\xi\in\Omega_p$ with $\operatorname{ord}_p(\xi)=0$, as follows. By Fermat's theorem for algebraic number fields there is a $k\in\mathbb{N}$ such that $\operatorname{ord}_p(\xi^k-1)>1/(p-1)$. Then