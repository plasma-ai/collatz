Therefore,

$$
\Psi(K,q^*) \ll K\rho(w)=K\exp\left(-\tilde{u}\left(\log(\tilde{u}+1)+\log\log(\tilde{u}+2)+O(1)\right)\right).
$$

Combining this inequality with (5.43) and (5.44) we get

$$
\#\mathcal{L}_g\ll K\exp\left(-\frac{1}{2}\tilde{u}\log\log(\tilde{u}+2)\right). \tag{5.45}
$$

We now see from (5.32), (5.42), and (5.45) that

$$
\sum_{\substack{k\mid p-1,\\K/V<k\leq K}}\frac{T((p-1)/k,p)}{k}
\ll(\log p)^{-1/3}+\exp\left(-\frac{1}{2}\tilde{u}\log\log(\tilde{u}+2)\right).
$$

Taking the sum over $K=(\log p)^{\nu/100}$, $100\leq\nu\leq100(\log\log p)^6$ with $\tilde{u}=\nu/100$ and for $K=K_3$ with $\tilde{u}=(\log\log p)^6$ we conclude the proof. $\square$

### 5.7. Proof of Theorem 11.

Theorem 11 follows immediately from the equation (5.5), the asymptotic formula (5.6) and Lemmas 28, 29 and 30.

### 5.8. Lower bound.

To prove (1.14) we recall that for any $d\mid p-1$ we have

$$
T(d,p)=\frac{1}{d}\varphi\left(\frac{p-1}{d}\right)+O\left(p^{1/2+o(1)}\right),
$$

where $\varphi(k)$ is the Euler function, see [16, Proposition 4.3(a)]. Thus for any $D$, we derive from (5.1) that

$$
F(p)\geq\sum_{\substack{d\mid p-1\\d\leq D}}dT(d,p)=\sum_{\substack{d\mid p-1\\d\leq D}}\varphi\left(\frac{p-1}{d}\right)+O\left(Dp^{1/2+o(1)}\right). \tag{5.46}
$$

Using the trivial bound $\varphi(k)\leq k$ we now obtain

$$
\sum_{\substack{d\mid p-1\\d\leq D}}\varphi\left(\frac{p-1}{d}\right)=\sum_{d\mid p-1}\varphi\left(\frac{p-1}{d}\right)+O\left(p^{1+o(1)}D^{-1}\right). \tag{5.47}
$$

Also, it is known that

$$
\sum_{d\mid p-1}\varphi\left(\frac{p-1}{d}\right)=p-1. \tag{5.48}
$$

Taking $D=p^{1/4}$, we see that (5.46), (5.47) and (5.48) imply (1.14).