### 4.2. The proof of Theorem 10. Let

$$
d=(k_1-k_2,p-1)\qquad\text{and}\qquad t=(p-1)/d.
$$

If $(k_1-k_2,p-1)<p^{1-\varepsilon/2}$ then the result follows from Corollary 9. So we assume that

$$
d\geq p^{1-\varepsilon/2}.
$$

Write $x=y^tz$. For any $z\in\mathbb F_p^*$ we denote

$$
I_z=\{y\in\mathbb F_p^*:y^tz\in I\}.
$$

Then

$$
\#I=\frac{1}{p-1}\sum_{z\in\mathbb F_p^*}\#I_z. \tag{4.2}
$$

Fix $z$. Since $y^{k_1t}\equiv y^{k_2t}\pmod{p}$, the condition $x\in I$ can be written as

$$
a_jy^{k_1t}z^{k_j}\equiv l_j+n_j\pmod{p},\quad n_j\in[1,N_j],\quad j=1,2. \tag{4.3}
$$

Now we denote

$$
\mathcal{Z}=\{z\in\mathbb F_p^*:\|a_2z^{k_2-k_1}/a_1\|>\Delta\}.
$$

To get a lower estimate for $\#I$ we take a sum over only $z\in Z$. First we estimate $\#\mathcal{Z}$. The multiset $\{z^{k_1-k_2}\}$ is the subgroup $G$ of $\mathbb F_p^*$ of order $t$, and each element of $G$ has multiplicity $d$. Therefore,

$$
\#\mathcal{Z}=\left(1-t^{-1}|V(\Delta,t,a_2/a_1)|\right)(p-1). \tag{4.4}
$$

Next, we estimate $\#I_z$ for $z\in\mathcal{Z}$. We note that the condition $z\in Z$ implies that

$$
\lambda_1a_1+\lambda_2a_2z^{k_2-k_1}\not\equiv0\pmod{p}
$$

for $0<\max(|\lambda_1|,|\lambda_2|)\leq\Delta$. By Lemma 8 we have

$$
\left|
\sum_{y\in\mathbb F_p^*}
\exp\left(
\frac{2\pi i}{p}
\left(
y^{k_1t}z^{k_1}
\left(\lambda_1a_1+\lambda_2a_2z^{k_2-k_1}\right)
\right)
\right)
\right|
\leq p^{1-\delta}
$$

for some $\delta>0$ that depends only on $\varepsilon$. Thus by Lemma 18, applied with $m=2$ and $L=\Delta$, we obtain

$$
\#I_z=\frac{N_1N_2}{p}+O\left(p/\Delta+p^{1-\delta}(\log\Delta)^2\right).
$$

We observe that for $\eta\leq\delta/2$ and $\Delta\leq p^\eta$ we have

$$
p^{1-\delta}(\log\Delta)^2\ll p/\Delta.
$$

Recalling (4.2) and the bound (4.4) we complete the proof.