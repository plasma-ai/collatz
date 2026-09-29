In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:

- from (2.6) we have

$$
\frac{b^{-1}(n)}{n\mathbf{P}(\mathcal{C}_n)}\longrightarrow\sqrt{2\pi};
$$

- from Proposition 5 we have that $\mu_n\Rightarrow\mu$;

- from Stone’s LLT (1.2) it follows that, for large $n$, $\widehat{G}_n^{x,h}(\alpha,\beta)$ is close to

$$
\mathcal{G}^{x,h}(\alpha,\beta):=h\,\frac{1}{\sqrt{1-\alpha}}\,\varphi\left(\frac{x-\beta}{\sqrt{1-\alpha}}\right), \tag{4.5}
$$

where we have used that $a_{n(1-\alpha)}\sim\sqrt{1-\alpha}\,a_n$ as $n\to\infty$, by (2.1).

In fact, the rest of this section is devoted to showing that

$$
\mathbf{P}(S_n/a_n\in x+I_h\mid\mathcal{C}_n)\overset{\star}{\sim}\sqrt{2\pi}\int_{D_1^x}\mathrm{d}\mu(\alpha,\beta)\,\mathcal{G}^{x,h}(\alpha,\beta). \tag{4.6}
$$

It may not be a priori obvious whether this coincides with our goal (4.2), that is whether

$$
\varphi^+(x)=\sqrt{2\pi}\int_{D_1^x}\mathrm{d}\mu(\alpha,\beta)\,\frac{1}{\sqrt{1-\alpha}}\,\varphi\left(\frac{x-\beta}{\sqrt{1-\alpha}}\right). \tag{4.7}
$$

Indeed this relation holds true: in fact (4.6) implies the weak convergence of $S_n/a_n$ under $\mathbf{P}(\,\cdot\,|\,\mathcal{C}_n)$ towards a limiting law with the r.h.s. of (4.7) as density, and we already know from (1.3) that $S_n/a_n$ under $\mathbf{P}(\,\cdot\,|\,\mathcal{C}_n)$ converges weakly to $\varphi^+(x)\,\mathrm{d}x$. Anyway, a more direct verification of (4.7) is also given in Appendix B.

Thus we are left with proving (4.6), or equivalently

$$
\int_{D_1^{x+h}}\mathrm{d}\mu_n(\alpha,\beta)\,\widehat{G}_n^{x,h}(\alpha,\beta)\overset{\star}{\sim}\int_{D_1^x}\mathrm{d}\mu(\alpha,\beta)\,\mathcal{G}^{x,h}(\alpha,\beta).
$$

Since $\overset{\star}{\sim}$ is an equivalence relation, this will be done through a sequence of intermediate equivalences:

$$
\int_{D_1^{x+h}}\mathrm{d}\mu_n\,\widehat{G}_n^{x,h}\overset{\star}{\sim}\ldots\overset{\star}{\sim}\ldots\overset{\star}{\sim}\ldots\overset{\star}{\sim}\int_{D_1^x}\mathrm{d}\mu\,\mathcal{G}^{x,h},
$$

and for ease of exposition the proof has been accordingly split in four steps. The idea is quite simple: we first restrict the domain from $D_1^{x+h}$ to $D_{1-\varepsilon}^{x}$ (steps 1–2), then we will be able to apply Stone’s LLT and Proposition 5 to pass from $(\widehat{G}_n^{x,h},\mu_n)$ to $(\mathcal{G}^{x,h},\mu)$ (step 3), and finally we come back to the domain $D_1^x$ (step 4).

Before proceeding, we define a slight variant $G_n^{x,h}$ of $\widehat{G}_n^{x,h}$:

$$
G_n^{x,h}(\alpha,\beta):=\mathbf{P}\left(\frac{S_{\lfloor n(1-\alpha)\rfloor}}{a_n}\in(x-\beta)+I_h\right) \tag{4.8}
$$

(notice that we have simply removed the set $[0,\infty)$, see (4.4)) and we establish a preliminary lemma.

**Lemma 6.** *For every $K>0$ there exists a positive constant $\mathtt{C}=\mathtt{C}(K)$ such that*

$$
G_n^{x,h}(\alpha,\beta)\leq\frac{\mathtt{C}}{a_{\lfloor(1-\alpha)n\rfloor}}\qquad\forall n\in\mathbb{N},\ \forall x,\beta\in\mathbb{R},\ \forall\alpha\in[0,1),\ \forall h\leq K/a_n,
$$

and the same relation holds also for $\widehat{G}_n^{x,h}(\alpha,\beta)$.