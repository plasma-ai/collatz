*At this point, a reader primarily interested in the proof of Theorems $A$ and $C$ can skip directly ahead to § 9 on a first reading.*

**7.7. On bypassing the Kolchin–Shidlovsky type theorems from § 3.2.** At least for our specific and qualitative applications in the present paper, it is technically possible to avoid all recourse to the — fairly technical — zero estimates we collected in § 3.2. As the general case of our abstract holonomy bounds seems somewhat awkward to approach in its full generality[^31] without using the functional bad approximability theorems, while on the other hand the Shidlovsky (or Chudnovsky–Osgood) type of input is a golden standard in the subject which — furthermore and more importantly — turns out indispensable for all quantitative refinements in our method to deriving actual Diophantine inequalities on the bad approximability of a period vector by an integer vector, we limit ourselves here to only a few brief indications on how one could technically avoid the appeal to § 3.2 or the purpose of proving certain relaxed versions of our holonomy bounds, still sufficient for all our present applications in this paper.

We recall that for all the proofs in this section, we have made the assumption that $0=u_{0}\leq u_{1}\leq\cdots\leq u_{r}<u_{r+1}=m$ in the denominators form (6.0.3), as permutation on the columns of $\mathbf{b}$ does not change the assumption on $f_i$.

**7.7.1.** *Discussion for Theorem 7.0.1.* We sketch a proof of (7.0.3) that bypasses § 3.2 under assuming the stronger positivity condition $\log|\varphi^{\prime}(0)|>\sigma_m+\max(e_i)$ in place of (7.0.2). In our application to Theorem A, and to at least some weaker form (i.e., with $10^{-6}$ replaced by a smaller explicit positive number) of Theorem C, this condition is satisfied since $\log|\varphi^{\prime}(0)|=\log\left(256\cdot\frac{5448339453535586608000000000}{8658833407565631122430056127}\right)>5.08>4+1=\sigma_m+\max_{i=1}^{m}(e_i)$ in § A.5.

Let $\overline{h}_{\infty}(\psi_{D}^{(n)}),\overline{h}_{\mathrm{fin}}(\psi_{D}^{(n)})$ denote the main terms in the bounds on the archimedean, resp. finite evaluation heights $h_{\infty}(\psi_{D}^{(n)}),h_{\mathrm{fin}}(\psi_{D}^{(n)})$ that we proved in (7.3.9), resp. (7.3.11), (7.3.12), and (7.3.13); in $\overline{h}_{\mathrm{fin}}$, we take the optimal parameters choices $y_h:=b_hu_h$ that we used at the end of our proof. Thus the global evaluation height has an upper bound with main term $\overline{h}(\psi_{D}^{(n)})=\overline{h}_{\infty}(\psi_{D}^{(n)})+\overline{h}_{\mathrm{fin}}(\psi_{D}^{(n)})$ given by

$$
\begin{aligned}
&-n\log|\varphi^{\prime}(0)|+D\left(\overline{\mathcal{O}(1)}\cdot\overline{\mathcal{O}(1)}\right)+\left(\sum_{h=1}^{r}b_h\max\{n,u_hD\}\right) \tag{7.7.2}\\
&+n\chi_{[0,\xi]}(n/D)\left(\max_{1\leq i\leq m}e_i\right)J_{\xi}(n/D),
\end{aligned}
$$

where $\xi\in[0,m]$ is our cutoff parameter from the definition of $\tau^{\sharp}$ in our estimates, and we set for $s\geq 1$

$$
J_{\xi}(s):=\left(\frac{1}{s}\sum_{j=1}^{\lfloor(s-1)/\max(1,\xi)\rfloor}1/j\right)+\left(\frac{1}{\lfloor(s+(\xi-1)^{+})/\max(1,\xi)\rfloor}-\frac{\xi}{s}\right)^{+};
$$

and for $s<1$,

$$
J_{\xi}(s):=\left(1-\frac{\xi}{s}\right)^{+}.
$$

[^31] We do not have such a proof.