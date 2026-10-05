**Lemma 28** *Let $v$ be an aperiodic word such that $\underline{\lim}\;\bigl(\frac{h}{\ell}\bigr)_{\ell=1}^{\infty}=\frac{\ln(2)}{\ln(3)}=\alpha$, and let $n_\ell=h(\ell)-\lceil\ell\alpha\rceil$ be the relative height of $v$ over the Sturmian word $1c_\alpha$ at position $\ell$ such that $\bigl(\frac{2^\ell}{3^{\lceil\ell\alpha\rceil+n_\ell}}\bigr)_{\ell=1}^{\infty}\to0$.
For any non-negative integer $j$ $\max\{\ell\mid n_\ell=j\}$ exists.*

*Proof.* By applying Lemma 16, the conditions (30) are fulfilled. There is a positive integer $L$ such that $\frac{h}{\ell}>\frac{\lceil\ell\alpha\rceil}{\ell}$ for all $\ell\ge L$. Let $L$ be the smallest one with this property. Let $1c_\alpha=s_0s_1\cdots s_{L-1}s_Ls_{L+1}\cdots$ and $v=v_0v_1\cdots v_{L-1}v_Lv_{L+1}\cdots$. Since $L$ is minimal, we have $v_{L-1}=1$, $s_{L-1}=0$, and the prefix $s:=s_0\cdots s_{L-2}$ and $u:=v_0\cdots v_{L-2}$ reach the same height $\lceil(L-1)\alpha\rceil=\sum_{0}^{L-2}s_i=\sum_{0}^{L-2}v_i$. Thus $n_{L-1}=0$. From $n_\ell\to\infty$ it follows that $\max\{\ell\mid n_\ell=j\}$ exists for any non-negative integer $j$. $\Box$

Let $v=v_0v_1\cdots v_i\cdots$ be an aperiodic word such that $\underline{\lim}\;\bigl(\frac{h}{\ell}\bigr)_{\ell=1}^{\infty}=\frac{\ln(2)}{\ln(3)}$, $\bigl(\frac{2^\ell}{3^{\lceil\ell\alpha\rceil+n_\ell}}\bigr)_{\ell=1}^{\infty}\to0$ and $1c_\alpha=s_0s_1\cdots s_i\cdots$ for $\alpha=\frac{\ln(2)}{\ln(3)}$. The index $i$ in $v_i$ is related with the index $\ell$ in $n_\ell$ by $i=\ell-1$. Since $i=\max\{\ell\mid n_\ell=j\}-1$ is the largest index where $n_\ell=j$ for some fixed $j$, we have $v_{i+1}=1$ and $s_{i+1}=0$. We replace these special 0’s in $1c_\alpha$ by 1’s applying Lemma 28 and define the resulting word as follows:

**Definition 1** *Let $v=v_0v_1\cdots v_i\cdots$ be an aperiodic word such that $\underline{\lim}\;\bigl(\frac{h}{\ell}\bigr)_{\ell=1}^{\infty}=\frac{\ln(2)}{\ln(3)}=\alpha$ and $\bigl(\frac{2^\ell}{3^h}\bigr)_{\ell=1}^{\infty}\to0$. Let $\ell_j:=\max\{\ell\mid n_\ell=j\}$ and $1c_\alpha=s_0s_1\cdots s_i\cdots$.
Word $1c_v:=s'_0s'_1\cdots s'_i\cdots$—called the associated word to $v—is defined by $s'_i:=1$ if $i\in\{\ell_j\mid j=0,1,2,\ldots\}$ otherwise, $s'_i:=s_i$.*

Note that $s'_0=1$. Word $1c_v$ coincides piecewise with $1c_\alpha$, wherein infinitely many 0’s have been replaced by 1’s, depending on $v$, by means of Lemma 28.

**Lemma 29** *Let $v$ be an aperiodic word such that $\underline{\lim}\;\bigl(\frac{h}{\ell}\bigr)_{\ell=1}^{\infty}=\frac{\ln(2)}{\ln(3)}=\alpha$, and let $n_\ell=h(\ell)-\lceil\ell\alpha\rceil$ be the relative height of $v$ over the Sturmian word $1c_\alpha$ at position $\ell$ such that $\bigl(\frac{2^\ell}{3^{\lceil\ell\alpha\rceil+n_\ell}}\bigr)_{\ell=1}^{\infty}\to0$.
If $\Phi_{\mathbb{R}}(1c_v)$ exists, then limit $\Phi_{\mathbb{R}}(v)$ also exists.*

*Proof.* We write $1c_\alpha=us^{(0)}s^{(1)}\cdots s^{(j)}\cdots$ where $u=s_0s_1\cdots s_{\ell_0-1}$ is a prefix,[^11] and $s^{(0)}=0s_{\ell_0+1}\cdots s_{\ell_1-1}$, $s^{(1)}=0s_{\ell_1+1}\cdots s_{\ell_2-1}$, $s^{(j)}=0s_{\ell_j+1}\cdots s_{\ell_{j+1}-1}$ are factors with length $\ell_{j+1}-\ell_j$, having $s_{\ell_j}=0$ as its first digit. These 0’s will be replaced by 1’s to get $1c_v$ according to $\ell_j:=\max\{\ell\mid n_\ell=j\}$. Consider the words

$$
v^{(j)}:=v_{\ell_j}v_{\ell_j+1}\cdots v_{\ell_{j+1}-1}=1v_{\ell_j+1}\cdots v_{\ell_{j+1}-1};\qquad s^{\prime(j)}=s'_{\ell_j}s'_{\ell_j+1}\cdots s'_{\ell_{j+1}-1}=1s_{\ell_j+1}\cdots s_{\ell_{j+1}-1}.
$$

Note that $v_{\ell_j}$ is the $(\ell_j+1)$’th digit of $v$. Thus $n_{\ell_j}=j$ and $n_{\ell_{j+1}}=j+1$. We have $n_\ell\ge j+1$ for $\ell_j+1\le\ell\le\ell_{j+1}$, because $n_{\ell_{j+1}}=j+1$ is the last $n_\ell$ with value $j+1. Hence for the points of $G(v^{(j)}):=(\ell,h)_{\ell=1+\ell_j}^{\ell_{j+1}}$, $n_\ell\ge j+1$ and $n_{\ell_j+1}=n_{\ell_{j+1}}=j+1$ hold.

[^11]: $\ell_0-1$ is the largest index $i$ such that $n_{\ell_0}=0$ (see Lemma 28).