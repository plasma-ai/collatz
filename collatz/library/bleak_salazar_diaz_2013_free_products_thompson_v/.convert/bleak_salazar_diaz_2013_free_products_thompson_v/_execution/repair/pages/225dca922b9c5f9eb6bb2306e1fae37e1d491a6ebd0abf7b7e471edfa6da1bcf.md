#### 4.2.3 Improve $\gamma$ so that $\operatorname{Supp}(\gamma)\cap(I(\alpha)\cup I(\beta))=\emptyset$

This process requires a bit more care.

We may suppose immediately that $I(\gamma)\cap(I(\alpha)\cup I(\beta))=\emptyset$, or we could not have entered this subsubsection in our algorithm.

If $\operatorname{Supp}(\gamma)$ does not contain any of the important points of $\alpha$ or $\beta$, then proceed to the next subsubsection, otherwise continue in this subsection.

Suppose $x$ is an important point of $\alpha$ or $\beta$ which is in the support of $\gamma$. We must carefully consider two cases, depending on the dynamics of $\alpha$ near $y=x\gamma^{-1}$.

In the first case, $y$ is disjoint from the support of $\alpha$.

In this case, define $\theta=[\alpha,\gamma]=\alpha^{-1}\gamma^{-1}\alpha\gamma$. We observe the following.

$$x\theta=x\alpha\cdot\gamma^{-1}\alpha\gamma=x\gamma^{-1}\alpha\gamma=y\alpha\gamma=y\gamma=x$$

So $x$ is fixed by $\theta$.

If $x$ is an important point of $\alpha$, then unless $y$ is also an important point of $\alpha$, $x$ will be an important point of $\theta$ as well; the initial invocation of $\alpha^{-1}$ acts as an affine map fixing $x$ with slope not equal to one in a neighborhood of $x$, while the latter invocation of $\alpha$ acts as the identity near $y$. If $y$ is an important point of $\alpha$ as well, then $x$ will be an important point for $\theta$ only if the slope of $\alpha$ in small neighborhoods of $x$ is the same as the slope of $\alpha$ in small neighborhoods of $y$ (otherwise, $\theta$ will act as the identity in some neighborhood of $x$).

If $x$ is not an important point of $\alpha$, then $x$ is an important point of $\beta$ which must be disjoint from the component support of $\alpha$. In this case, $\alpha$ acts as the identity in a neighborhood of $x$. Therefore, $\theta$ will either have $x$ as an important point (if $y$ is an important point of $\alpha$) or act as the identity in a neighborhood of $x$.

Suppose instead that $y$ is not disjoint from the support of $\alpha$. Then either $y$ is in a common component of support $C_k$ of $\alpha$ and $\beta$, or $y$ is in a component of support $A_i$ for $\alpha$ for some index $i$. In the first case we can use Corollary 2.9 to find $p$, $q$ non-trivial integers so that $\alpha^p\beta^q$ acts trivially over $C_k$, while in the second case, take $p=0$ and $q=1$, so that again $\alpha^p\beta^q$ is trivial over $A_i$. In either case, define $\theta=[\alpha^p\beta^q,\gamma]$, and $\theta$ will have $x$ as an important point if $x$ is an important point of $\alpha^p\beta^q$, as in the previous discussion, or $\theta$ will act trivially in a neighborhood of $x$.

Now replace $\gamma$ by $\theta$. If $\gamma$ has any important points in common with the important points of $\alpha$ or $\beta$, return to the previous subsubsection. Otherwise, if there are any further important points of $\alpha$ or $\beta$ in the support of $\gamma$, then return to the beginning of this subsubsection. Finally, if none of the important points of $\alpha$ or $\beta$ are in the component support of $\gamma$, we can proceed to the next subsubsection.

Note that if we had $\operatorname{Supp}(\gamma)\cap(I(\alpha)\cup I(\beta))\neq\emptyset$ at the beginning of this subsubsection, then the cardinality of that intersection is reduced by at least one by the process here (no new points of $I(\alpha)\cup I(\beta)$ enter the support of $\gamma$ under this process by Lemma 4.4). Further, again by Lemma 4.4, this subsubsection will only force the algorithm to return to the previous subsubsection a finite number of times, and the cardinality of $\operatorname{Supp}(\gamma)\cap(I(\alpha)\cup I(\beta))$ does not increase when we apply the process of the previous section. Therefore, the algorithm given to this point eventually passes to the next subsubsection, and at that time none of the important points of $\alpha$ or $\beta$ are in the component support of $\gamma$.

#### 4.2.4 Finding torsion where none can exist

We can now assume that there is a neighborhood of the important points of $\alpha$ and $\beta$ so that $\gamma$ acts trivially over this neighborhood.

In this section, we find an element in $\langle\alpha,\beta,\gamma\rangle$, which is the $\phi$-image of a non-trivial element of $Z^2 * Z$, but where orbit dynamics show that the image element must actually either be trivial, or torsion with order two, three, or six. Thus, $\phi$ cannot actually embed $Z^2 * Z$ into $V$.

We first note the effects of conjugating $\gamma$ by powers of $\alpha$ and $\beta$, assuming the details of our current dynamical situation with respect to important points and supports.