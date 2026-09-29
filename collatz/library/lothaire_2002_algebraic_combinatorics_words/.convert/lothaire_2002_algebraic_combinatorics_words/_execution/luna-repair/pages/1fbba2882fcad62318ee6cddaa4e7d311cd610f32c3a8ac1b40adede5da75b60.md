**LEMMA 2.1.21.** *Let $0 < \alpha, \alpha' < 1$ be irrational numbers and let $\rho, \rho'$ be real numbers. Any of the equalities $s_{\alpha,\rho} = s_{\alpha',\rho'}$, $s_{\alpha,\rho} = s'_{\alpha',\rho'}$, or $s'_{\alpha,\rho} = s'_{\alpha',\rho'}$ implies $\alpha = \alpha'$ and $\rho \equiv \rho' \bmod 1$.*

*Proof.* Any of the equalities implies that $\alpha = \alpha'$ because equal words have the same slope. Next, $s_{\alpha,\rho} = s_{\alpha,\rho'}$ implies $\rho \equiv \rho' \bmod 1$ by the previous proposition. Finally, consider the equality $s_{\alpha,\rho} = s'_{\alpha,\rho'}$. If $\alpha n + \rho'$ is not an integer for all $n \geq 1$, then $s'_{\alpha,\rho'} = s_{\alpha,\rho'}$ and the conclusion holds. Otherwise, let $n$ be the unique integer such that $\alpha n + \rho'$ is an integer. Then $s_{\alpha,\rho+(1+n)\alpha} = s'_{\alpha,\rho'+(1+n)\alpha}$, showing again that $\rho \equiv \rho' \bmod 1$. ■

Sturmian words with intercept 0 have many interesting properties. We observed already that, for an irrational number $0 < \alpha < 1$, the words $s_{\alpha,0}$ and $s'_{\alpha,0}$ differ only by their first letter, and that

$$s_{\alpha,0} = 0c_\alpha, \quad s'_{\alpha,0} = 1c_\alpha$$

where $c_\alpha$ is the *characteristic word* of slope $\alpha$. Equivalently,

$$c_\alpha = s_{\alpha,\alpha} = s'_{\alpha,\alpha}$$

The following proposition states a combinatorial characterization of characteristic words among Sturmian words.

**PROPOSITION 2.1.22.** *For every Sturmian word $s$, either $0s$ or $1s$ is Sturmian. A Sturmian word $s$ is characteristic if and only if $0s$ and $1s$ are both Sturmian.*

*Proof.* The first claim follows from the fact that $s_{\alpha,\rho-\alpha} = as_{\alpha,\rho}$, for some $a \in \{0,1\}$.

If $s = s_{\alpha,\alpha} = s'_{\alpha,\alpha}$ is the characteristic word of slope $\alpha$, then $0s = s_{\alpha,0}$ and $1s = s'_{\alpha,0}$ are Sturmian.

Conversely, the Sturmian words $0s$ and $1s$ have same slope, say $\alpha$. Denote by $\rho$ and $\rho'$ their intercept. Then their common shift $s$ has intercept $\rho + \alpha = \rho' + \alpha$, and by Lemma 2.1.21, $\rho \equiv \rho' \bmod 1$ and we may take $0 \leq \rho = \rho' < 1$. Thus $0s = s_{\alpha,\rho}$ and $1s = s'_{\alpha,\rho}$. Assume $\rho > 0$. The first letter of $0s$ is given $0 = \lfloor\alpha+\rho\rfloor - \lfloor\rho\rfloor = \lfloor\alpha+\rho\rfloor$ and the first letter of $1s$ is $1 = \lceil\alpha+\rho\rceil - \lceil\rho\rceil = \lceil\alpha+\rho\rceil - 1$. Then $2 = \lceil\alpha+\rho\rceil$, a contradiction. Thus $\rho = 0$. ■

We are now able to describe right special factors.

**PROPOSITION 2.1.23.** *The set of right special factors of a Sturmian word is the set of reversals of the prefixes of the characteristic word of same slope.*

Call a factor $w$ of a Sturmian word $s$ *left special* if both $0w$ and $1w$ are factors of $s$. Clearly, $w$ is left special if and only if $\tilde{w}$ is right special. Thus the proposition states that the set of left special factors of a Sturmian word is the set of prefixes of the characteristic word of same slope.