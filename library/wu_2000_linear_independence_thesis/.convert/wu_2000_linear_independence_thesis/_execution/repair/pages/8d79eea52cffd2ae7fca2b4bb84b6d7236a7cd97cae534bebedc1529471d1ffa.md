où $\mu$ est donné par

$$
\mu = \frac{\sigma}{\tau} = 15,3577
$$

et $H' = \max_{1 \leq i \leq 3} \{ |q_i'| \} \geq H'_0(\varepsilon)$, $H'_0(\varepsilon)$ effectivement calculable, pour tout entier $p'$, $q_i'$ $(1 \leq i \leq 3)$.

Donc on obient

$$
\left|p' + (4q_1' - 3q_2' + q_3') \log 2 + (-q_1' + 2q_2' - 2q_3') \log 3
+ (-q_1' + q_3') \log 5\right| \geq H'^{-\mu-\varepsilon}
$$

Si on pose $p = p'$ et

$$
\begin{cases}
q_1 = 4q_1' - 3q_2' + q_3' \\
q_2 = -q_1' + 2q_2' - 2q_3' \\
q_3 = -q_1' + q_3'
\end{cases}
$$

on a

$$
\begin{vmatrix}
4 & -3 & 1 \\
-1 & 2 & -2 \\
-1 & 0 & 1
\end{vmatrix} = 1.
$$

Cela entraîne que pour tous entiers $p$, $q_i$ $(1 \leq i \leq 3)$,

$$
\left|p + q_1 \log 2 + q_2 \log 3 + q_3 \log 5\right| \geq H^{-15,3577-\varepsilon}
$$

où $H = \max_{1 \leq i \leq 3} \{ |q_i| \} \geq H_0(\varepsilon)$, $H_0(\varepsilon)$ effectivement calculable. $\square$

**Démonstration du Thérème II-2.7 :**

On pose ici la suite

$$
(\mathcal{F}_4(x))^n =
\left(
\frac{(x - 35)^{93}(x - 36)^{139}(x - 40)^{183}(x - 42)^{274}(x - 45)^{91}}
{x^{367}}
\right)^n.
$$