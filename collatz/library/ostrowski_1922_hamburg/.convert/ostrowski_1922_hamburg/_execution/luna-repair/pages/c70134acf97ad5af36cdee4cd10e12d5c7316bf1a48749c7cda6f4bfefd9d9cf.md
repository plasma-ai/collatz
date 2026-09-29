Ist endlich $[q_i(1-\varrho)]<1$, so liegen fast alle $R(n\alpha)$ ($n\leq x$) innerhalb $I$, höchstens bis auf $2b+2$, und ebenso liegen alle $R(n\alpha)$ ($n\leq x'$) innerhalb $I$, höchstens bis auf 2. Daher gilt

$$
\begin{aligned}
N(x)&=x-\Theta_2,\quad |\Theta_2|\leq 2b+2,\quad N(x')=x'-\Theta_3,\quad |\Theta_3|\leq 2,\\
N(x)&=bq_i+N(x')-\Theta_2+\Theta_3=bq_i\varrho+N(x')+bq_i(1-\varrho)-\Theta_2+\Theta_3=\\
&=N(x)=bq_i\varrho+N(x')+\Theta_1,\qquad |\Theta_1|\leq 5b
\end{aligned}
$$

womit diese Formel in allen Fällen bewiesen ist. Nunmehr folgt

$$
N(x)=\sum_{e=0}^{e=k-1}b^{(e)}q_i\varrho+\Theta_4\sum_{e=0}^{e=k-1}b^{(e)}=x\varrho+\Theta_4\sum_{e=0}^{e=k-1}b^{(e)}.\qquad |\Theta_4|\leq 5
$$

Wollen wir nun allgemeiner die Anzahl der $R(n\alpha)$ berechnen, die in einem Intervall $\varrho_1\ldots\varrho_2$ ($0\leq\varrho_1<\varrho_2\leq1$) von der Länge $\varrho$ liegen, so ist sie offenbar gleich der Differenz der Anzahlen $N(x)$, die sich auf die Intervalle $0\ldots\varrho_1$, $0\ldots\varrho_2$ beziehen, mit einem Fehler, der absolut höchstens gleich 2 ist. Bezeichnen wir diese Anzahl wieder durch $N(x)$, so gilt

$$
N(x)=x\varrho+\Theta_5\sum_{e=0}^{e=k-1}b^{(e)}.\qquad |\Theta_5|\leq 12
$$

Für die Summe $\sum b^{(e)}$ haben wir aber bereits unter verschiedenen Annahmen über $\alpha$ Abschätzungen hergeleitet.

Sind alle $a_n$ beschränkt, $\leq A$, so gilt für die Summe der $b^{(e)}$:

$$
\sum_{e=0}^{e=k-1}b^{(e)}\leq 3A\log x\qquad (x>10)
$$

Daher ist dann

$$
N(x)=x\varrho+\Theta_6 A\log x.\qquad |\Theta_6|\leq 36
$$

Hat aber $\alpha$ die Eigenschaft, daß für ein positives festes $r$

$$
q_{i+1}=O(q_i^r),
$$

so gilt, wie wir gesehen haben, für $\sum b^{(e)}$

$$
\sum_{e=0}^{e=k-1}b^{(e)}=O\left(x^{1-\frac{1}{r}}\right).
$$

Daher gilt für solche Irrationalitäten $\alpha$ — zu ihnen gehören nach LIOUVILLE-THUE-SIEGEL alle reellen algebraischen Irrationalitäten —

$$
N(x)=x\varrho+O\left(x^{1-\frac{1}{r}}\right).
$$