By multiplying and dividing by $|x_1|_w=|\sigma_1(u)|_w$, and using the fact that the coordinates of $\mathbf{x}$ are $S$-units, we obtain the equality

$$
\prod_{v\in S}\prod_{i=1}^{n}\frac{|L_{v,i}(\mathbf{x})|_v}{\|\mathbf{x}\|_v}
=|\lambda_1\sigma_1(u)+\dots+\lambda_n\sigma_n(u)|_w|\sigma_1(u)|_w^{-1}H(\mathbf{x})^{-n}.
$$

Since $u\in\Xi$, we have

$$
|\lambda_1\sigma_1(u)+\dots+\lambda_n\sigma_n(u)|_w|\sigma_1(u)|_w^{-1}<H(u)^{-\varepsilon},
$$

and then

$$
\prod_{v\in S}\prod_{i=1}^{n}\frac{|L_{v,i}(\mathbf{x})|_v}{\|\mathbf{x}\|_v}<H(\mathbf{x})^{-n}H(u)^{-\varepsilon}.
$$

The height of the point $\mathbf{x}=(\sigma_1(u),\ldots,\sigma_d(u))$ is easily compared with the height of $u$ by the estimate

$$
H(\mathbf{x})\leq H(u)^{[K:\mathbf{Q}]}.
$$

Hence the above upper bound for the double product also gives

$$
\prod_{v\in S}\prod_{i=1}^{n}\frac{|L_{v,i}(\mathbf{x})|_v}{\|\mathbf{x}\|_v}<H(\mathbf{x})^{-n-\varepsilon/[K:\mathbf{Q}]}.
$$

Now, an application of the subspace theorem in the form given in e.g. [S, Chapter V, Theorem 1D'] gives the desired result. $\square$

Our next tool is a very special case of the so-called unit-equation theorem, proved by Evertse and van der Poorten–Schlickewei. It also rests on the subspace theorem:

**LEMMA 2.** *Let $K$, $S$ and $\sigma_1,\ldots,\sigma_n$ be as before, $\varepsilon>0$ be a real number and $a_1,\ldots,a_n$ be non-zero elements of $K$. Suppose that $\Xi\subset\mathcal{O}_S^\times$ is an infinite set of solutions to the equation*

$$
a_1\sigma_1(u)+\dots+a_n\sigma_n(u)=0.
$$

*Then there exist two distinct indices $i\ne j$, two non-zero elements $a,b\in K^\times$ and an infinite subset $\bar{\Xi}\subset\Xi$ of $\Xi$ such that for all $u\in\bar{\Xi}$,*

$$
a\sigma_i(u)+b\sigma_j(u)=0.
$$

For a proof of this lemma, see [S, Chapter IV].

Our last lemma is the key of the proof of the main theorem; its proof is once more based on the subspace theorem.