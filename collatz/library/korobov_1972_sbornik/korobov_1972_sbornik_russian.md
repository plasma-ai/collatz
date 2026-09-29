УДК 511.13

## О распределении знаков в периодических дробях

Н. М. Коробов (Москва)

Пусть $\frac{a}{m}$ — несократимая правильная дробь и $q \geq 2$ — произвольное  
целое, взаимно простое с $m$. Известно, что при записи числа $\frac{a}{m}$ в системе  
счисления с основанием $q$ возникает бесконечная чисто периодическая дробь

$$
\frac{a}{m}=0,\gamma_1\gamma_2\ldots\gamma_x\ldots,\qquad \gamma_{x+\tau}=\gamma_x\quad (x\geq 1); \tag{1}
$$

с периодом $\tau$, равным показателю, которому $q$ принадлежит по моду-  
лю $m$.

Обозначим через $N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)$ число выполнений равенства

$$
\gamma_{x+1}\ldots\gamma_{x+n}=\delta_1\ldots\delta_n\quad (x=0,1,\ldots,P-1), \tag{2}
$$

где $P\leq\tau$, $n\geq 1$ и $\delta_1\ldots\delta_n$ — произвольное фиксированное $n$-значное число  
в $q$-ичной системе счисления. Иначе говоря, $N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)$ — число по-  
явлений заданной группы из $n$ знаков $\delta_1\ldots\delta_n$ среди первых $P$ групп

$$
\gamma_1\ldots\gamma_n,\quad \gamma_2\ldots\gamma_{n+1},\ldots,\quad \gamma_P\ldots\gamma_{P+n-1},
$$

образованных соседними знаками дроби (1).

Пусть, далее, $R_n$ — отклонение величины $N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)$ от ее сред-  
него значения:

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+P_n.
$$

Степень равномерности распределения знаков в периоде или части пе-  
риода дроби будет, очевидно, характеризоваться оценкой величины $R_n$.

В моей работе [1] для случая $n=1$ и $P=\tau$ были найдены условия,  
при которых справедлива нетривиальная оценка отклонения $R_1$, т. е.  
условия равномерности распределения отдельных знаков в полном пе-  
риоде дроби (1).

В первом параграфе настоящей работы вопрос о равномерности рас-  
пределения знаков в полном периоде дроби решается для произвольного  
$n\geq 1$ и любого выбора групп знаков $\delta_1\ldots\delta_n$. При этом выясняется (тео-  
рема 1), что полученная оценка отклонения $R_n$ не допускает дальнейше-  
го улучшения. Эта оценка зависит от характера разложения знамена-  
теля дроби на простые сомножители и при фиксированных простых может быть записана в виде

$$
N_\tau\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}\tau+O(1).
$$

Обозначим через $T_P(h_1,h_2)$ число решений сравнения

$$
aq^x\equiv y\pmod{m},\qquad 0\le x<P,\qquad h_1<y\le h_2. \tag{3}
$$

Доказательство теоремы 1 основывается на тождестве

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=T_P(h_1,h_2), \tag{4}
$$

справедливом при специальном выборе целых $h_1$ и $h_2$. Это тождество сводит вопрос о распределении знаков к вопросу о числе решений сравнения (3) и, тем самым, к вопросу об оценке тригонометрических сумм

$$
S(P)=\sum_{x=0}^{P-1}e^{2\pi i\frac{a q^x}{m}}\quad(P\le\tau). \tag{5}
$$

В теореме 2 с помощью тождества (4) устанавливается связь между числом появлений заданной группы знаков в периодах двух дробей $\frac{a}{m}$ и $\frac{a'}{m'}$, где $m$ и $m'$ имеют одинаковые простые делители и $m'<m$.

При определенных условиях для $m\equiv m'\pmod{q^n}$ эта связь выражается равенством

$$
N_\tau\left(\delta_1\ldots\delta_\nu;\frac{a}{m}\right)-\frac{1}{q^\nu}\tau
=
N_{\tau'}\left(\delta_1\ldots\delta_\nu;\frac{a'}{m'}\right)-\frac{1}{q^\nu}\tau', \tag{6}
$$

где $\tau$ и $\tau'$ — периоды дробей, $\nu$ — любое целое из интервала $1\le\nu\le n$ и $\delta_1\ldots\delta_\nu$ — произвольное $\nu$-значное число. Если $m$ возрастает, сохраняя неизмененными свои простые делители, так что величина $m'$ не меняется, то равенство (6) позволяет судить о распределении групп знаков в периодах дробей $\frac{a}{m}$ по распределению таких же групп знаков в периоде фиксированной дроби $\frac{a'}{m'}$,

Во втором параграфе исследуется вопрос о распределении знаков в части периода дроби (1). В теореме 3 с помощью несложных оценок тригонометрических сумм вида (5) показано, что при любом $\varepsilon>0$ справедливо равенство

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+O\left(m^{\frac{1}{2}+\varepsilon}\right).
$$

Из этого равенства следует, что в достаточно большой части периода $(m^{\frac{1}{2}+\varepsilon}<P<\tau)$ произвольные $n$-значные числа $\delta_1\ldots\delta_n$ распределены равномерно.

Вопрос о распределении знаков в малой части периода значительно труднее. В теореме 5 дано его решение для случая, когда знаменатель дроби равен степени простого числа. Оно основывается на полученной в теореме 4 оценке

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{aq^x}{m}}\right|<3P^{1-\frac{\gamma}{r^2}}\quad(m=p^\alpha),
$$

где $\gamma>0$ — абсолютная константа и $r$ определено условием $Pr=m$. Эта оценка нетривиальна при $P>e^{165\ln^{2/3}\tau}$, т. е. для всех $P$, начиная со значений, составляющих очень малую часть периода $\tau$. Примерно при такой же нижней границе для $P$ нетривиальна и асимптотическая формула, полученная в теореме 5:

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{p^\alpha}\right)=\frac{1}{q^n}P+O\left(rP^{1-\frac{\gamma}{r^2}}\ln P\right).
$$

#### § 1. Распределение знаков в полном периоде

Пусть $m=p_1^{\alpha_1}\ldots p_s^{\alpha_s}$ — каноническое разложение $m$ на простые сомножители, $m_0=p_1\ldots p_s$ и $\tau_0$ — показатель, которому принадлежит $q$ по модулю $m_0$. Определим величины $\beta_1,\ldots,\beta_s$ с помощью условий

$$
q^{(\mu+1)\tau_0}-1=u_0p_1^{\beta_1}\ldots p_s^{\beta_s},\quad (u_0,p_1\ldots p_s)=1,\tag{7}
$$

где $\mu=1$, если $m\equiv0\ (2)$, $\tau_0\equiv1\ (2)$ и $q\equiv3\ (4)$, и $\mu=0$ в остальных случаях. Будем для определенности считать, что те из величин $\alpha_v$, для которых выполняется неравенство $\alpha_v>\beta_v$, стоят на первых $r$ местах ($0\leq r\leq s$), так что $\alpha_v>\beta_v$ при $v\leq r$ и $\alpha_v\leq\beta_v$ при $v>r$.

Выберем

$$
m'=p_1^{\beta_1}\ldots p_r^{\beta_r}p_{r+1}^{\alpha_{r+1}}\ldots p_s^{\alpha_s},\tag{8}
$$

и обозначим через $\tau$ и $\tau'$ показатели, которым $q$ принадлежит по модулям $m$ и $m'$ соответственно. Легко показать (см., например, [1], лемма 1), что справедливы равенства

$$
q^\tau=1+um,\quad (u,p_1\ldots p_r)=1,\tag{9}
$$

$$
\tau=\frac{m}{m'}\tau',\qquad
\tau'=\begin{cases}
2\tau_0,&\text{если }\mu=1\text{ и }m\equiv0\ (4),\\
\tau_0&\text{в остальных случаях.}
\end{cases}
$$

Пусть $(a,m)=1$ и $T_P(h_1,h_2)$ — число решений сравнения

$$
aq^x\equiv y\pmod{m},\quad 0\leq x<P,\quad h_1<y\leq h_2.
$$

Если $h_2=h_1$, будем считать, что $T_P(h_1,h_2)=0$. Отметим два свойства величин $T_P(h_1,h_2)$, справедливых при $P=\tau$.

1°. Если $h_2\equiv h_1+h'\pmod{m'}$ и $h'\geq0$, то выполняется равенство

$$
T_\tau(h_1,h_2)=\frac{h_2-h_1-h'}{m}\tau+T_{\tau'}(h_1,h_1+h').\tag{10}
$$

$2^\circ$. Если $h_1 \equiv h_1' \pmod{m'}$, $h_2 \equiv h_2' \pmod{m'}$ и $h_2' \ge h_1'$, то выполняется равенство

$$
T_\tau(h_1,h_2)=\frac{h_2-h_2'-(h_1-h_1')}{m}\tau+T_{\tau'}(h_1',h_2').
$$

Доказательство первого из этих свойств, основанное на возможности точного вычисления сумм $S(\tau)$, дано в лемме 2 работы [1]. Для доказательства второго свойства рассмотрим сравнения

$$
aq^x\equiv y\pmod{m'},\qquad 0\le x<\tau',\qquad h_1<y\le h_1+h,
$$

$$
aq^x\equiv y\pmod{m'},\qquad 0\le x<\tau',\qquad h_1'<y\le h_1'+h,
$$

где $h\ge 0$ — произвольное целое число. Так как, по условию, $h_1\equiv h_1'\pmod{m'}$, то эти сравнения имеют одинаковое число решений:

$$
T_{\tau'}(h_1,h_1+h)=T_{\tau'}(h_1',h_1'+h).
$$

Отсюда, замечая, что $h_2\equiv h_1+h_2'-h_1'\pmod{m'}$, и пользуясь равенством (10), получаем утверждение $2^\circ$:

$$
\begin{aligned}
T_\tau(h_1,h_2)&=\frac{h_2-h_1-(h_2'-h_1')}{m}\tau+T_{\tau'}(h_1,h_1+h_2'-h_1')=\\
&=\frac{h_2-h_2'-(h_1-h_1')}{m}\tau+T_{\tau'}(h_1',h_2').
\end{aligned}
$$

Теорема 1. Пусть $(q,m)=1$ и $\frac{a}{m}$ — произвольная несократимая правильная дробь. Тогда при любом $n\geq 1$ и любом выборе знаков $\delta_1\ldots\delta_n$ справедливо равенство

$$
N_\tau\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}\tau+R_n,
$$

где для отклонения $R_n$ выполняется оценка

$$
|R_n|\leq\left(1-\frac{1}{q^n}\right)\tau'. \tag{11}
$$

Доказательство. Определим величины $t$, $h_1$ и $h_2$ с помощью равенств

$$
0,\delta_1\ldots\delta_n=\frac{t}{q^n},\qquad h_1=\left[\frac{tm}{q^n}\right],\qquad h_2=\left[\frac{(t+1)m}{q^n}\right]
$$

и обозначим через $h'$ наименьший неотрицательный вычет разности $h_2-h_1$ по модулю $m'$:

$$
h_2-h_1\equiv h'\pmod{m'},\qquad 0\leq h'<m'.
$$

Легко показать, что тогда

$$
\frac{h_2-h_1-h'}{m}\tau=\frac{\tau}{q^n}-\left\{\frac{m}{m'q^n}\right\}\tau'+\begin{cases}
\tau', & \text{если } h'=0 \text{ и } \left\{\frac{(t+1)m}{q^n}\right\}<\left\{\frac{tm}{q^n}\right\},\\
0 & \text{в остальных случаях.}
\end{cases}\tag{12}
$$

Действительно,

$$
h_2-h_1=\frac{m}{q^n}-\left\{\frac{(t+1)m}{q^n}\right\}+\left\{\frac{tm}{q^n}\right\}
$$

и, следовательно,

$$
\begin{aligned}
\frac{h_2-h_1-h'}{m'}&=\left[\frac{m}{m'q^n}\right]-\left[\frac{m}{m'q^n}-\frac{h_2-h_1-h'}{m'}\right]=\\
&=\left[\frac{m}{m'q^n}\right]-\left[\frac{h'}{m'}+\frac{1}{m'}\left(\left\{\frac{(t+1)m}{q^n}\right\}-\left\{\frac{tm}{q^n}\right\}\right)\right].
\end{aligned}
$$

Отсюда, пользуясь равенством $\tau'=\frac{m'}{m}\tau$, получаем

$$
\begin{aligned}
\frac{h_2-h_1-h'}{m}\tau&=\left[\frac{m}{m'q^n}\right]\tau'-\left[\frac{h'+\left\{\frac{(t+1)m}{q^n}\right\}-\left\{\frac{tm}{q^n}\right\}}{m'}\right]\tau'=\\
&=\frac{\tau}{q^n}-\left\{\frac{m}{m'q^n}\right\}\tau'-\left[\frac{h'+\left\{\frac{(t+1)m}{q^n}\right\}-\left\{\frac{tm}{q^n}\right\}}{m'}\right]\tau',
\end{aligned}
$$

что совпадает с равенством (12).

Пусть $x$ — любое решение уравнения

$$
\gamma_{x+1}\ldots\gamma_{x+n}=\delta_1\ldots\delta_n\quad(0\leq x<P). \tag{13}
$$

Тогда, согласно (1), получим

$$
\left\{\frac{aq^x}{m}\right\}=0,\gamma_{x+1}\ldots\gamma_{x+n}\gamma_{x+n+1}\ldots=0,\delta_1\ldots\delta_n+\frac{\theta(x)}{q^n}=\frac{t+\theta(x)}{q^n},
$$

где $0<\theta(x)<1$. Отсюда видно, что равенство (13) выполняется для тех и только тех $x$, для которых

$$
\frac{t}{q^n}<\left\{\frac{aq^x}{m}\right\}<\frac{t+1}{q^n},\quad 0\leq x<P,
$$

или, что то же,

$$
\frac{h_1}{m}<\left\{\frac{aq^x}{m}\right\}\leq\frac{h_2}{m},\quad 0\leq x<P.
$$

Но число решений этого неравенства равно числу решений сравнения

$$
aq^x\equiv y\pmod{m},\quad 0\leq x<P,\quad h_1<y\leq h_2,
$$

и, следовательно,

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=T_P(h_1,h_2). \tag{14}
$$

Отсюда, пользуясь свойством $1^\circ$, при $P=\tau$ получим

$$
N_\tau\left(\delta_1\ldots\delta_n,\frac{a}{m}\right)=\frac{h_2-h_1-h'}{m}\tau+T_{\tau'}(h_1,h_1+h')=\frac{\tau}{q^n}+R_n,
$$

где в силу (12)

$$
R=T_{\tau'}(h_1,h_1+h')-\left\{\frac{m}{m'q^n}\right\}\tau'
+\begin{cases}
\tau',&\text{если }h'=0\text{ и }\left\{\frac{(t+1)m}{q^n}\right\}<\left\{\frac{tm}{q^n}\right\},\\
0&\text{в остальных случаях.}
\end{cases}
\tag{15}
$$

Теперь, замечая, что

$$
m'\mid m,\quad T_{\tau'}(h_1,h_1)=0\quad\text{и}\quad 0\leq T_{\tau'}(h_1,h_1+h')\leq\tau',
$$

после очевидных выкладок получаем утверждение теоремы:

$$
|R_n|\leq\left(1-\frac{1}{q^n}\right)\tau'.
$$

Легко видеть, что оценка (11) уже не допускает существенного усиления, так как она получена путем незначительного огрубления точного равенства (15). Заметим еще, что при $\tau'=1$ из теоремы 1 следует оценка

$$
\left|N_\tau\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)-\frac{1}{q^n}\tau\right|<1.
$$

Так будет, например, при $q=4$ и $m=3^\alpha$. Вообще, для $m=p_1^{\alpha_1}\ldots p_s^{\alpha_s}$ при фиксированных $p_\nu$ и растущих $\alpha_\nu$ величина $\tau'$ будет ограничена, и, следовательно, для любого $n$-значного числа $\delta_1\ldots\delta_n$ получим

$$
N_\tau\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}\tau+O(1).
$$

Пусть $a'$ — наименьший неотрицательный вычет числа $a$ по модулю $m'$. В следующей теореме устанавливается связь между числом появлений заданной группы знаков в периодах дробей

$$
\frac{a}{m}=0,\ \gamma_1\gamma_2\ldots\gamma_x\ldots\quad(\gamma_{x+\tau}=\gamma_x)
$$

и

$$
\frac{a'}{m'}=0,\ \gamma'_1\gamma'_2\ldots\gamma'_x\ldots\quad(\gamma'_{x+\tau'}=\gamma'_x).
$$

Теорема 2. Если при некотором $n\geq1$ выполняется сравнение

$$
m\equiv m'\pmod{q^n},
$$

то при любом $\nu=1,2,\ldots,n$ и любом выборе знаков $\delta_1,\ldots,\delta_\nu$ справедливо равенство

$$
N_\tau\left(\delta_1\ldots\delta_\nu;\frac{a}{m}\right)-\frac{\tau}{q^\nu}
=
N_{\tau'}\left(\delta_1\ldots\delta_\nu;\frac{a'}{m'}\right)-\frac{\tau'}{q^\nu}.
$$

Доказательство. Определим целые $t$, $h_1$, $h'_1$, $h_2$ и $h'_2$ с помощью равенств

$$
0,\ \delta_1\ldots\delta_\nu=\frac{t}{q^\nu},\quad
h_1=\left[\frac{tm}{q^\nu}\right],\quad
h'_1=\left[\frac{tm'}{q^\nu}\right],
$$

$$
h_2=\left[\frac{(t+1)m}{q^v}\right],\qquad h'_2=\left[\frac{(t+1)m'}{q^v}\right],
$$

где $v$ — любое целое из интервала $1\leq v\leq n$.

Пользуясь сравнением $m\equiv m'\pmod{q^v}$, справедливым при $1\leq v\leq n$, получим

$$
h_1-h'_1=\frac{t(m-m')}{q^v}-\left\{\frac{tm}{q^v}\right\}+\left\{\frac{tm'}{q^v}\right\}=\frac{t(m-m')}{q^v}. \tag{16}
$$

Отсюда, так как $(q,m)=1$ и $m'\mid m$, следует, что

$$
h_1\equiv h'_1\pmod{m'}.
$$

Аналогично получаем соотношения

$$
h_2-h'_2=\frac{(t+1)(m-m')}{q^v},\qquad h_2\equiv h'_2\pmod{m'}. \tag{17}
$$

Теперь, пользуясь свойством $2^\circ$, получим

$$
T_\tau(h_1,h_2)=\frac{h_2-h'_2-(h_1-h'_1)}{m}\tau+T_{\tau'}(h'_1,h'_2).
$$

Но, в силу (16) и (17),

$$
\frac{h_2-h'_2-(h_1-h'_1)}{m}\tau=\frac{m-m'}{q^v m}\tau=\frac{\tau-\tau'}{q^v}
$$

и, следовательно,

$$
T_\tau(h_1,h_2)-\frac{\tau}{q^v}=T_{\tau'}(h'_1,h'_2)-\frac{\tau'}{q^v}.
$$

Отсюда, так как, согласно (14),

$$
N_\tau\left(\delta_1\ldots\delta_v;\frac{a}{m}\right)=T_\tau(h_1,h_2)
\quad\text{и}\quad
N_{\tau'}\left(\delta_1\ldots\delta_v;\frac{a'}{m'}\right)=T_{\tau'}(h'_1,h'_2),
$$

следует утверждение теоремы:

$$
N_\tau\left(\delta_1\ldots\delta_v;\frac{a}{m}\right)-\frac{\tau}{q^v}
=
N_{\tau'}\left(\delta_1\ldots\delta_v;\frac{a'}{m'}\right)-\frac{\tau'}{q^v}.
$$

Отметим особо случай $q=2$, $m=p^\alpha$ и $m'=p^\beta$, где $p>2$ — простое число. Пусть $k_0$ и $k$ определены из условий

$$
p-1=2^{k_0}u_0,\quad 2\nmid u_0;\qquad \alpha-\beta=2^k u,\quad 2\nmid u.
$$

Тогда легко показать, что $m\equiv m'\pmod{2^n}$, где $n$ определяется равенством

$$
n=
\begin{cases}
k+2, & \text{если } k_0=1\text{ и }k\geq1,\\
k+k_0 & \text{в остальных случаях.}
\end{cases}
\tag{18}
$$

Если, в частности, $\beta=1$, то при $\alpha>1$ и $v\leq n$ число появлений любого $v$-значного числа в периоде двоичного разложения дроби $\frac{1}{p^\alpha}$ будет на одну и ту же величину (равную $\frac{\tau-\tau'}{2^v}$) больше, чем в периоде двоичного разло-
жения дроби $\frac{1}{p}$.

Так, например, при $m=27$ получим $m'=3$, $\tau=18$, $\tau'=2$ и $n=3$. Сле-
довательно, число появлений любой группы из одного, двух или трех

*Таблица значений $N_\tau\left(\delta_1\dots\delta_v;\frac{1}{p^\alpha}\right)$*

| $\frac{1}{p^\alpha}$<br>$\delta_1\dots\delta_v$ | $\frac{1}{3}$ | $\frac{1}{9}$ | $\frac{1}{27}$ | $\frac{1}{81}$ | $\frac{1}{5}$ | $\frac{1}{25}$ | $\frac{1}{125}$ | $\frac{1}{7}$ | $\frac{1}{49}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $0$ | $1$ | $3$ | $9$ | $27$ | $2$ | $10$ | $50$ | $2$ | $11$ |
| $1$ | $1$ | $3$ | $9$ | $27$ | $2$ | $10$ | $50$ | $1$ | $10$ |
| $00$ | $0$ | $2$ | $4$ | $14$ | $1$ | $5$ | $25$ | $1$ | $6$ |
| $01$ | $1$ | $1$ | $5$ | $13$ | $1$ | $5$ | $25$ | $1$ | $5$ |
| $10$ | $1$ | $1$ | $5$ | $13$ | $1$ | $5$ | $25$ | $1$ | $5$ |
| $11$ | $0$ | $2$ | $4$ | $14$ | $1$ | $5$ | $25$ | $0$ | $5$ |
| $000$ | $0$ | $1$ | $2$ | $7$ | $0$ | $3$ | $12$ | $0$ | $3$ |
| $001$ | $0$ | $1$ | $2$ | $7$ | $1$ | $2$ | $13$ | $1$ | $3$ |
| $010$ | $1$ | $0$ | $3$ | $6$ | $0$ | $3$ | $12$ | $1$ | $3$ |
| $011$ | $0$ | $1$ | $2$ | $7$ | $1$ | $2$ | $13$ | $0$ | $2$ |
| $100$ | $0$ | $1$ | $2$ | $7$ | $1$ | $2$ | $13$ | $0$ | $3$ |
| $101$ | $1$ | $0$ | $3$ | $6$ | $0$ | $3$ | $12$ | $1$ | $2$ |
| $110$ | $0$ | $1$ | $2$ | $7$ | $1$ | $2$ | $13$ | $0$ | $2$ |
| $111$ | $0$ | $1$ | $2$ | $7$ | $0$ | $3$ | $12$ | $0$ | $3$ |

знаков в периоде дроби

$$
\frac{1}{27}=0,(000010010111101101)00\dots\dots
$$

будет соответственно на 8, 4 и 2 больше числа появлений такой же груп-
пы знаков в периоде дроби

$$
\frac{1}{3}=0,(01)01\dots\dots\quad *.
$$

Аналогично, число появлений любой группы из одного или двух зна-
ков в периоде дроби

$$
\frac{1}{25}=0,(00001010001111010111)00\dots\dots
$$

---

* Согласно (2) периоду дроби $\frac{1}{3}$ принадлежат двузначные числа 01 и 10 и трех-
значные числа 010 и 101.

соответственно на 8 и 4 больше числа появлений такой же группы знаков в периоде дроби

$$
\frac{1}{5}=0,(0011)00\ldots
$$

Для групп из трех знаков это свойство может не выполняться, так как $n$, определенное согласно (18), оказывается здесь равным 2. Из приведенной выше таблицы видно, что для трехзначных чисел это свойство действительно уже не выполняется.

§ 2. Распределение знаков в части периода

Пусть $P<\tau$, $n\geq 1$ и $\delta_1\ldots\delta_n$ — произвольное $n$-значное число в системе счисления с основанием $q\geq 2$. Вопрос о распределении групп знаков в части периода дроби $\frac{a}{m}$, т. е. вопрос о нахождении асимптотической формулы для величины $N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)$ решается по-разному в зависимости от того, будет ли $P$ больше или меньше $m^{\frac{1}{2}+\varepsilon}$, где $\varepsilon$ — произвольное малое положительное число.

Распределение знаков в большой части периода (при $P>m^{\frac{1}{2}+\varepsilon}$) исследуется сравнительно просто с помощью следующей леммы.

Лемма 2. Пусть $m\geq 2$ — произвольное целое, $m'$ определено согласно (8), $(b,m)=d$, $(q,m)=1$ и $\tau$ — показатель, которому $q$ принадлежит по модулю $m$. Тогда при $P\leq\tau$ и $d<\frac{m}{m'}$ выполняется оценка

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{bq^x}{m}}\right|<\sqrt{\frac{m}{d}}\left(1+\ln\frac{m}{d}\right). \tag{19}
$$

Доказательство. Рассмотрим сумму

$$
\sigma(a)=\sum_{x=0}^{\tau-1}e^{2\pi i\left(\frac{aq^x}{m}+\frac{cx}{\tau}\right)},
$$

где $(a,m)=1$ и $c$ — произвольное целое число. Так как, очевидно,

$$
\left\{\frac{aq^{x+\tau}}{m}+\frac{c(x+\tau)}{\tau}\right\}=\left\{\frac{aq^x}{m}+\frac{cx}{\tau}\right\},
$$

то для любого целого $y$ получим

$$
\sigma(a)=\sum_{x=0}^{\tau-1}e^{2\pi i\left[\frac{aq^{x+y}}{m}+\frac{c(x+y)}{\tau}\right]},
$$

и, следовательно,

$$
|\sigma(a)|=\left|\sum_{x=0}^{\tau-1}e^{2\pi i\left(\frac{aq^yq^x}{m}+\frac{cx}{\tau}\right)}\right|.
$$

Но тогда

$$
\tau|\sigma(a)|^2=\sum_{y=1}^{\tau}\left|\sum_{x=0}^{\tau-1}e^{2\pi i\left(\frac{aq^yq^x}{m}+\frac{cx}{\tau}\right)}\right|^2\leq\sum_{y=1}^{m}\left|\sum_{x=0}^{\tau-1}e^{2\pi i\left(\frac{yq^x}{m}+\frac{cx}{\tau}\right)}\right|^2=m\tau,
$$

$$
|\sigma(a)|\leq\sqrt m.
$$

При $(b,m)=1$ утверждение леммы получается отсюда с помощью обычного сведения оценки неполной суммы (19) к оценке полной суммы $\sigma(b)$:

$$
\sum_{x=0}^{P-1}e^{2\pi i\frac{bq^x}{m}}=\frac{1}{\tau}\sum_{c=1}^{\tau}\sum_{y=0}^{P-1}e^{-2\pi i\frac{cy}{\tau}}\sum_{x=0}^{\tau-1}e^{2\pi i\left(\frac{bq^x}{m}+\frac{cx}{\tau}\right)},
$$

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{bq^x}{m}}\right|\leq\max_{1\leq c\leq\tau}\left|\sum_{x=0}^{\tau-1}e^{2\pi i\left(\frac{bq^x}{m}+\frac{cx}{\tau}\right)}\right|(1+\ln\tau)\leq\sqrt m(1+\ln m). \tag{20}
$$

Рассмотрим случай $(b,m)=d$, где $1\leq d<\frac{m}{m'}$. Пусть $m=p_1^{\alpha_1}\cdots p_s^{\alpha_s}$ — каноническое разложение $m$ на простые сомножители и $d=p_1^{k_1}\cdots p_s^{k_s}$ $(0\leq k_\nu\leq\alpha_\nu,\ 1\leq\nu\leq s)$. Так как $d<\frac{m}{m'}$ и, согласно (8), $\frac{m}{m'}=p_1^{\alpha_1-\beta_1}\cdots p_r^{\alpha_r-\beta_r}$, то $d\not\equiv0\pmod{p_1^{\alpha_1-\beta_1}\cdots p_r^{\alpha_r-\beta_r}}$. Следовательно, хотя бы для одного $\nu$ $(1\leq\nu\leq r)$ выполняется оценка $k_\nu<\alpha_\nu-\beta_\nu$. Но, как показано в [1] (теорема 2), в этом случае справедливо равенство

$$
\sum_{x=0}^{\tau-1}e^{2\pi i\frac{bq^x}{m}}=0.
$$

Пусть $\tau_d$ — показатель, которому $q$ принадлежит по модулю $\frac{m}{d}$. Тогда, очевидно,

$$
\sum_{x=0}^{\tau_d-1}e^{2\pi i\frac{bq^x}{m}}=\frac{\tau_d}{\tau}\sum_{x=0}^{\tau-1}e^{2\pi i\frac{bq^x}{m}}=0. \tag{21}
$$

Определим $P_d$ условиями

$$
P\equiv P_d\pmod{\tau_d},\qquad 1\leq P_d\leq\tau_d.
$$

Тогда, пользуясь равенством (21) и применяя оценку (20), получим утверждение леммы:

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{bq^x}{m}}\right|=\left|\sum_{x=0}^{P_d-1}e^{2\pi i\frac{bq^x}{m}}\right|\leq\sqrt{\frac{m}{d}}\left(1+\ln\frac{m}{d}\right).
$$

Теорема 3. Пусть $m=p_1^{\alpha_1}\cdots p_s^{\alpha_s}$, $\alpha_\nu\geq2$ $(\nu=1,2,\ldots,s)$ и $P\leq\tau$. Тогда для всякого $n\geq1$ и всякого $n$-значного числа $\delta_1\ldots\delta_n$ при любом $\varepsilon>0$ справедливо равенство

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+O\left(m^{\frac{1}{2}+\varepsilon}\right),
$$

где константа в знаке $O$ зависит только от $\varepsilon$.

Доказательство. Пусть целые $t$, $h_1$ и $h_2$ определены с помощью равенств

$$
0,\delta_1 \ldots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[\frac{tm}{q^n}\right], \quad h_2 = \left[\frac{(t+1)m}{q^n}\right] \tag{22}
$$

и $T_P(h_1,h_2)$ — число решений сравнения

$$
aq^x \equiv y \pmod m,\quad 0\leq x<P,\quad h_1<y\leq h_2.
$$

Так как, согласно (14),

$$
N_P\left(\delta_1 \ldots \delta_n;\frac{a}{m}\right)=T_P(h_1,h_2),
$$

то, очевидно,

$$
N_P\left(\delta_1 \ldots \delta_n;\frac{a}{m}\right)
=\frac{1}{m}\sum_{x=0}^{P-1}\sum_{y=h_1+1}^{h_2}\sum_{z=0}^{m-1}
e^{\frac{2\pi i(aq^x-y)z}{m}}
=\frac{h_2-h_1}{m}P+R, \tag{23}
$$

где

$$
\begin{aligned}
|R|&\leq\frac{1}{m}\sum_{z=1}^{m-1}
\left|\sum_{y=h_1+1}^{h_2}e^{-\frac{2\pi i yz}{m}}\right|
\left|\sum_{x=0}^{P-1}e^{\frac{2\pi i azq^x}{m}}\right|\\
&\leq\sum_{z=1}^{m-1}\frac{1}{z}
\left|\sum_{x=0}^{P-1}e^{\frac{2\pi i azq^x}{m}}\right|
=\sum_{d\mid m}\sum_{\substack{(z,m)=d\\1\leq z<m}}\frac{1}{z}
\left|\sum_{x=0}^{P-1}e^{\frac{2\pi i azq^x}{m}}\right|.
\end{aligned}\tag{24}
$$

Но из (19) следует, что при $d<\frac{m}{m'}$

$$
\left|\sum_{x=0}^{P-1}e^{\frac{2\pi i azq^x}{m}}\right|<\sqrt{m}(1+\ln m).
$$

Пользуясь этой оценкой и применяя при $d\geq\frac{m}{m'}$ тривиальную оценку, получим

$$
\begin{aligned}
|R|&\leq\sqrt{m}(1+\ln m)
\sum_{\substack{d\mid m\\m'd<m}}
\sum_{\substack{(z,m)=d\\1\leq z<m}}\frac{1}{z}
+P\sum_{\substack{d\mid m\\m'd\geq m}}
\sum_{\substack{(z,m)=d\\1\leq z<m}}\frac{1}{z}\\
&\leq\sqrt{m}(1+\ln m)^2+\tau
\sum_{\substack{d\mid m\\m'd\geq m}}\frac{1}{d}
\sum_{1\leq z_1\leq\frac{m}{d}}\frac{1}{z_1}.
\end{aligned}
$$

Так как число делителей $m$ не превосходит $C(\varepsilon)m^{\varepsilon/2}$, то отсюда следует, что

$$
|R|\leq\sqrt{m}(1+\ln m)^2+C(\varepsilon)\tau\frac{m'}{m}(1+\ln m)m^{\varepsilon/2}. \tag{25}
$$

Но, по условию, $\alpha_v\geq2$ ($v=1,2,\ldots,s$) и, следовательно,

$$
\tau\frac{m'}{m}=\tau'<p_1\ldots p_s\leq\sqrt{m}.
$$

Подставляя эту оценку в (25), получаем

$$
|R| \leq \sqrt{m}(1+\ln m)^2+C(\varepsilon)m^{\frac{1}{2}+\frac{\varepsilon}{2}}(1+\ln m)=O\left(m^{\frac{1}{2}+\varepsilon}\right).
$$

Отсюда в силу (23) и (22) следует утверждение теоремы:

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+\left(\left\{\frac{tm}{q^n}\right\}-\left\{\frac{(t+1)m}{q^n}\right\}\right)\frac{P}{m}+R=\frac{1}{q^n}P+O\left(m^{\frac{1}{2}+\varepsilon}\right).
$$

Ясно, что равномерность распределения знаков следует из этой асимптотической формулы лишь в том случае, когда рассматривается достаточно большая часть периода и когда сам период дроби $\frac{a}{m}$ достаточно велик: $m^{\frac{1}{2}+\varepsilon}<P<\tau$. Легко показать, что нужная величина периода будет обеспечена, если потребовать, например, чтобы выполнялись неравенства $\alpha_\nu>2\beta_\nu$ ($\nu=1,2,\ldots,s$).

Действительно, пусть $\alpha=\max\limits_{1\leq\nu\leq s}\alpha_\nu$. Тогда

$$
p_1\ldots p_s\geq(p_1^{\alpha_1}\ldots p_s^{\alpha_s})^{\frac{1}{\alpha}}=m^{\frac{1}{\alpha}},
$$

$$
p_1^{\alpha_1-\beta_1}\ldots p_s^{\alpha_s-\beta_s}\geq p_1^{\frac{\alpha_1+1}{2}}\ldots p_s^{\frac{\alpha_s+1}{2}}\geq m^{\frac{1}{2}+\frac{1}{2\alpha}},
$$

И, следовательно,

$$
\tau=\tau'\frac{m}{m'}\geq p_1^{\alpha_1-\beta_1}\ldots p_s^{\alpha_s-\beta_s}\geq m^{\frac{1}{2}+\frac{1}{2\alpha}}.
$$

Перейдем теперь к вопросу о распределении знаков в малой части периода. Этот вопрос труднее предыдущего, и для его решения приходится привлекать значительно более сложные методы оценки соответствующих тригонометрических сумм.

Пусть $n\geq2$, $f(x,y)=\alpha_1xy+\ldots+\alpha_nx^ny^n$ и при $\nu=1,2,\ldots,n$ выполняются равенства

$$
\alpha_\nu=\frac{a_\nu}{q_\nu}+\frac{\theta_\nu}{q_\nu^2},\qquad (a_\nu,q_\nu)=1,\quad |\theta_\nu|\leq1.
$$

Обозначим через $S$ двойную тригонометрическую сумму:

$$
S=\sum_{x,y=1}^{P}e^{2\pi i f(x,y)}.\tag{26}
$$

Для оценки неполных сумм с показательными функциями будет нужна следующая лемма, представляющая собой следствие теоремы 1 из работы [2].

Лемма 3. Для двойной тригонометрической суммы (26) при любом натуральном $k$ выполняется оценка

$$
|S|^{2k^2}\leq(8k\sqrt{\ln 3Q})^nP^{2k(2k-1)}N_{k,n}(P)W,
$$

где $Q=\max\limits_{1\leq\nu\leq n}q_\nu$, $W$ определено равенством

$$
W=\prod_{\nu=1}^{n}\min\left(P^\nu,\frac{P^\nu}{\sqrt{q_\nu}}+\sqrt{q_\nu}\right)
$$

и $N_{k,n}(P)$ — число решений системы уравнений

$$
x_1^\nu+\dots+x_k^\nu=y_1^\nu+\dots+y_k^\nu\quad(1\leq\nu\leq n,\ 1\leq x_j,y_j\leq P).
$$

Доказательство. Согласно следствию теоремы 1 из [2] для двойной суммы

$$
S(P_1,P_2)=\sum_{x=1}^{P_1}\sum_{y=1}^{P_2}e^{\pi i f(x,y)}
$$

при любых натуральных $k_1$ и $k_2$ справедлива оценка

$$
|S(P_1,P_2)|^{4k_1k_2}\leq(32k_1k_2)^nP_1^{2k_1(2k_2-1)}P_2^{2k_2(2k_1-1)}N_{k_1,n}(P_1)N_{k_2,n}(P_2)W_1,
$$

где

$$
W_1=\prod_{\nu=1}^{n}\min\left[P_1^\nu P_2^\nu,\left(\frac{P_1^\nu}{q^\nu}+1\right)(P_2^\nu+q_\nu\ln q_\nu)\right].
$$

Выберем здесь $P_1=P_2=P$ и $k_1=k_2=k$. Тогда получим

$$
|S|^{4k^2}\leq(8k)^{2n}P^{4k(2k-1)}N_{k,n}^2(P)W_1,
$$

где

$$
W_1\leq(\ln 3Q)^n\prod_{\nu=1}^{n}\min\left[P^{2\nu},\left(\frac{P^\nu}{q^\nu}+1\right)^2q_\nu\right]\leq(\ln 3Q)^nW^2.
$$

Отсюда после очевидных преобразований следует утверждение леммы:

$$
|S|^{2k^2}\leq(8k)^nP^{2k(2k-1)}N_{k,n}(P)\sqrt{W_1}\leq(8k\sqrt{\ln 3Q})^nP^{2k(2k-1)}N_{k,n}(P)W.
$$

Всюду далее будем предполагать, что $p$ — простое, $m=p^\alpha$ и величины $\beta$, $\tau$ и $\tau'$ выбраны согласно равенствам (7) и (9).

Теорема 4. Пусть $(q,p)=1$, $(a,p)=1$, $\alpha>12\beta$, $\gamma=\frac{1}{3\cdot 10^6}$ и $r$ определено равенством $P^r=p^\alpha$. Если $1,5<r<\frac{\alpha}{8\beta}$, то справедлива оценка

$$
\left|\sum_{x=0}^{P-1}e^{\frac{2\pi i a q^x}{p^\alpha}}\right|<3P^{1-\frac{\gamma}{r^2}}.
$$

Доказательство. Так как при $P\leq e^{2^9 3^5 r^2}$ утверждение теоремы тривиально, то будем предполагать, что $P>e^{2^9 3^5 r^2}$. Определим целые $s$ и $n$ с помощью условий

$$
\frac{\alpha}{4r}-1<s\leq\frac{\alpha}{4r},\quad\frac{\alpha}{s}-1\leq n<\frac{\alpha}{s}.
$$

Легко проверить, что тогда будут выполняться оценки

$$
n>5,\quad s>\beta,\quad p^s\leq P^{\frac14},\quad(8r)^3s>n^2\alpha,\quad p^s>n^{3^5n},\quad n<s(p-1).\qquad(27)
$$

Действительно,

$$
n \geq \frac{\alpha}{2} - 1 \geq 4r - 1 > 5,\quad s > \frac{\alpha}{4r} - 1 > 2\beta - 1 \geq \beta,\quad p^s \leq p^{\frac{\alpha}{4r}} = P^{\frac14},
$$

$$
(8r)^3s \geq \left[\frac{4r(s+1)}{\alpha}\right]^3 \left(\frac{\alpha}{s}\right)^2 \alpha > n^2\alpha,\quad p^s = P^{\frac{rs}{\alpha}} > e^{3^5\frac{(8r)^3s}{\alpha}} > e^{3^5n^2} > n^{3^5n},
$$

$$
n < 3^5n\ln n < s\ln p < s(p-1).
$$

Определим целые $a_1,\dots,a_n$ с помощью равенства

$$
n!(C_x^1up^s+\dots+C_x^nu^np^{sn})=a_1p^sx+\dots+a_np^{sn}x^n \tag{28}
$$

и покажем, что при $(u,p)=1$ среди величин $a_v$ нет кратных $p^s$.

Действительно, сравнивая коэффициенты при $x^v$, получим

$$
a_vp^{sv}\equiv\frac{n!}{v!}u^sp^{sv}\pmod{p^{s(v+1)}},\quad a_v\equiv\frac{n!}{v!}u^s\pmod{p^s}.
$$

Пусть $p^{\omega_v}$ — наивысшая степень $p$, делящая $\frac{n!}{v!}$. Тогда, так как $n<s(p-1)$, получим

$$
\omega_v\leq\left[\frac{n}{p}\right]+\left[\frac{n}{p^2}\right]+\dots<\frac{n}{p-1}<s,
$$

и, следовательно,

$$
(a_v,p^s)=p^{\omega_v},\quad 0\leq\omega_v<s,\quad\omega_n=0. \tag{29}
$$

Обозначим через $\tau_s$ показатель, которому $q$ принадлежит по модулю $p^s$. Так как $s>\beta$, то, согласно (9),

$$
q^{\tau_s}=1+up^s,\quad (u,p)=1,\quad \tau_s=\tau'p^{s-\beta}<p^s. \tag{30}
$$

Но тогда, замечая, что $s(n+1)\geq\alpha$, при любом целом $x\geq0$ получим

$$
q^{\tau_sx}=(1+up^s)^x=1+C_x^1up^s+C_x^2u^2p^{2s}+\dots,
$$

$$
q^{\tau_sx}-1\equiv C_x^1up^s+\dots+C_x^nu^np^{sn}\pmod{p^\alpha}.
$$

Отсюда в силу (28), (30) и (27) следует, что

$$
\begin{aligned}
\left|\sum_{x=0}^{P-1}e^{\frac{2\pi i aq^x}{p^\alpha}}\right|
&\leq \frac{1}{p^{2s}}\sum_{x=0}^{P-1}\left|\sum_{y,z=1}^{p^s}\theta^{\frac{2\pi i aq^xq^{\tau_s yz}}{p^\alpha}}\right|+\tau_sp^{2s}\leq\\
&\leq \frac{1}{p^{2s}}\sum_{x=0}^{P-1}\left|\sum_{y,z=1}^{p^s}e^{\frac{2\pi i aq^x(C_{yz}^1up^s+\dots+C_{yz}^nu^np^{sn})}{p^\alpha}}\right|+p^{3s}\leq\\
&\leq \frac{1}{p^{2s}}\sum_{x=0}^{P-1}\left|\sum_{y,z=1}^{p^s}e^{\frac{2\pi i aq^x(a_1p^syz+\dots+a_np^{sn}y^nz^n)}{n!p^\alpha}}\right|+P^3
\end{aligned}
$$

Теперь, пользуясь соотношением (29), получим

$$
\left|\sum_{x=0}^{P-1} e^{2\pi i\frac{aq^x}{p^\alpha}}\right|
\leq \frac{1}{p^{2s}}\sum_{x=0}^{P-1}\left|\sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)}\right|+\frac{3}{P^{3/4}},\qquad (31)
$$

где

$$
f_x(y,z)=\frac{aq^x(a_1p^s yz+\ldots+a_np^{sn}y^nz^n)}{n!p^\alpha}
=\frac{b_1}{q_1}yz+\ldots+\frac{b_n}{q_n}y^nz^n,\qquad (32)
$$

$$
p^{\alpha-\nu s-\omega_\nu}\leq q_\nu\leq n!p^{\alpha-\nu s-\omega_\nu},\qquad (b_\nu,q_\nu)=1\qquad(\nu=1,2,\ldots,n).
$$

Для оценки двойной суммы, стоящей в правой части неравенства (31), воспользуемся леммой 3:

$$
\left|\sum_{y,z=1}^{p^s}e^{2\pi i f_x(y,z)}\right|^{2k^2}
\leq (8k\sqrt{\ln(n!p^\alpha)})^n p^{2sk(2k-1)}N_{k,n}(p^s)W,
$$

$$
\{W=\prod_{\nu=1}^n\min\left(p^{\nu s},\frac{p^{\nu s}}{\sqrt{q_\nu}}+\sqrt{q_\nu}\right).\qquad (33)
$$

Так как $sn<\alpha\leq s(n+1)$, то, согласно (29), при $\nu\geq\frac{n+1}{2}$ выполняются оценки

$$
q_\nu\leq n!p^{\alpha-\nu s}\leq n!p^{\nu s},\qquad q_\nu\geq p^{\alpha-\nu s-\omega_\nu}\geq\max(1,p^{(n-\nu-1)s}),
$$

и, следовательно,

$$
\begin{aligned}
W&\leq(2n!)^n\prod_{1\leq\nu\leq\frac n2}p^{\nu s}
\prod_{\frac n2<\nu<n}\frac{p^{\nu s}}{\sqrt{q_\nu}}\leq\\
&\leq(2n!)^n p^{s\frac{n(n+1)}2}
\prod_{\frac n2<\nu<n}p^{-s\frac{n-\nu-1}{2}}
\leq 2n^{n^2}p^{s\frac{n(n+1)}2-s\frac{(n-2)(n-4)}8}.
\end{aligned}\qquad (34)
$$

Но, как показано в [3] (стр. 491), из теоремы Виноградова о среднем следует, что при $n>5$, $k=5n^2$ и $P_1>n^{3^5n}$ справедлива оценка

$$
N_{k,n}(P_1)\leq(10n^2)^{10n^2}3^{50\cdot l^3}P_1^{2k-\frac{n(n+1)}2+\frac{n^2}{64}}.
$$

Так как, согласно (27), $n>5$ и $p^s>n^{3^5n}$, то отсюда при $k=5n^2$ и $P_1=p^s$ следует, что

$$
N_{k,n}(p^s)\leq 3^{59n^3}p^{2sk-s\frac{n(n+1)}2+\frac{sn^2}{64}}.\qquad (35)
$$

Теперь, пользуясь неравенством

$$
(8k\sqrt{\ln n!p^\alpha})^n<(40n^2)^n(\ln p^{2sn})^{\frac n2}<n^{n^2}p^{\frac{sn^2}{360}},
$$

из (33), (34) и (35) получим

$$
\left|\sum_{y,z=1}^{p^s}e^{2\pi i f_x(y,z)}\right|^{2k^2}
\leq 2n^2 n^2\cdot 3^{59n^3}p^{4sk^2+\frac{sn^2}{64}+\frac{sn^2}{360}-s\frac{(n-2)(n-4)}{8}},
$$

$$
\left|\sum_{y,z=1}^{p^s}e^{2\pi i f_x(y,z)}\right|
\leq 3^{\frac{30n^3}{k^2}}p^{2s-\frac{sn^2}{214k^2}}<2p^{2s-\frac{s}{5350n^2}}.
$$

Наконец, так как $(sr)^3s>n^2\alpha$, то

$$
p^{\frac{s}{n^2}}=P^{\frac{rs}{\alpha n^2}}>P^{\frac{1}{512r^2}},
$$

и из (31) получаем утверждение теоремы:

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{aq^x}{p^\alpha}}\right|
\leq 2Pp^{-\frac{s}{5350n^2}}+P^{\frac{3}{4}}<3P^{1-\frac{1}{3\cdot10^6r^2}}.
$$

Заметим, не останавливаясь на этом подробнее, что при достаточно большом $\alpha$ полученная оценка, дополненная оценкой из леммы 2, будет нетривиальна для всех $P$, начиная со значений, составляющих очень ма-
лую часть периода $\tau$. В частности, для любого фиксированного $\varepsilon\in(0,1)$ можно указать такие константы $\gamma_1>0$ и $\alpha_0=\alpha_0(\beta,\varepsilon)$, что при $\alpha>\alpha_0$ для всякого $P>\tau^\varepsilon$ будет справедлива оценка

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{aq^x}{p^\alpha}}\right|<3P^{1-\gamma_1\varepsilon^2}.
$$

Легко также проверить, что наименьшие значения $P$, начиная с которых оценка теоремы 4 может быть нетривиальной, имеют порядок $e^{M\ln\frac{2}{3}r}$, где $M\leq165$ — некоторая абсолютная константа.

Теорема 5. Пусть $(a,p)=1$, $(q,p)=1$, $\alpha>16\beta$, $\gamma=\frac{1}{3\cdot10^6}$ и $r$ опре-
делено условием $P^r=p^\alpha$. Если $2<r<\frac{\alpha}{8\beta}$, то для всякого $n\geq1$ и любого $n$-значного числа $\delta_1\ldots\delta_n$ справедливо равенство

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{p^\alpha}\right)=\frac{1}{q^n}P+O\left(rP^{1-\frac{\gamma}{r^2}}\ln P\right).
$$

Доказательство. Как и при доказательстве теоремы 3, опре-
делим целые $t$, $h_1$ и $h_2$ с помощью равенств

$$
0,\ \delta_1\ldots\delta_n=\frac{t}{q^n},\qquad h_1=\left[\frac{tp^\alpha}{q^n}\right],\qquad h_2=\left[\frac{(t+1)p^\alpha}{q^n}\right]. \tag{36}
$$

Тогда, полагая в (23) $m=p^\alpha$, получим

$$
N_P\left(\delta_1\ldots\delta_n;\frac{a}{p^\alpha}\right)=\frac{h_2-h_1}{p^\alpha}P+R, \tag{37}
$$

где, согласно (24), для $R$ выполняется оценка

$$
|R|\leq\sum_{z=1}^{p^{\alpha-1}}\frac{1}{z}\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{azq^x}{p^\alpha}}\right|=\sum_{\nu=0}^{\alpha-1}\sum_{\substack{(z,p^\alpha)=p^\nu\\1\leq z<p^\alpha}}\frac{1}{z}\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{azq^x}{p^\alpha}}\right|.
$$

Отсюда, полагая $z=p^\nu z_1$, получим

$$
|R|\leq\sum_{\nu=0}^{\alpha-1}\frac{1}{p^\nu}\sum_{\substack{(z_1,p)=1\\1\leq z_1<p^{\alpha-\nu}}}\frac{1}{z_1}\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{az_1q^x}{p^{\alpha-\nu}}}\right|.
$$

Так как, по условию, $P^r=p^\alpha$ и $2<r<\frac{\alpha}{8\beta}$, то, выбирая $r_\nu=r\frac{\alpha-\nu}{\alpha}$, при $\nu<\frac{\alpha}{4}$ получим

$$
P^{r_\nu}=p^{\alpha-\nu},\qquad 1,5<r_\nu<\frac{\alpha-\nu}{8\beta},
$$

и, следовательно, в силу теоремы 4

$$
\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{az_1q^x}{p^{\alpha-\nu}}}\right|<3P^{1-\frac{\gamma}{r_\nu^2}}<3P^{1-\frac{\gamma}{r^2}}.
$$

Пользуясь этой оценкой и применяя при $\nu\geq\frac{\alpha}{4}$ тривиальную оценку, получим

$$
\begin{aligned}
|R|&\leq3P^{1-\frac{\gamma}{r^2}}\sum_{0\leq\nu<\frac{\alpha}{4}}\frac{1}{p^\nu}\sum_{z_1=1}^{p^{\alpha-\nu}}\frac{1}{z_1}
+P\sum_{\frac{\alpha}{4}\leq\nu<\alpha}\frac{1}{p^\nu}\sum_{z_1=1}^{p^{\alpha-\nu}}\frac{1}{z_1}\leq\\
&\leq\left(6P^{1-\frac{\gamma}{r^2}}+2Pp^{-\frac{\alpha}{4}}\right)(1+\ln p^\alpha)=O\left(rP^{1-\frac{\gamma}{r^2}}\ln P\right).
\end{aligned}
$$

Отсюда в силу (36) и (37) следует утверждение теоремы:

$$
\begin{aligned}
N_P\left(\delta_1\ldots\delta_n;\frac{a}{p^\alpha}\right)&=\frac{1}{q^n}P+\left(\left\{\frac{tp^\alpha}{q^n}\right\}-\left\{\frac{(t+1)p^\alpha}{q^n}\right\}\right)\frac{P}{p^\alpha}+R=\\
&=\frac{1}{q^n}P+O\left(rP^{1-\frac{\gamma}{r^2}}\ln P\right).
\end{aligned}
$$

(Поступила в редакцию 26/V 1972 г)

---

Литература

1. Н. М. Коробов, Тригонометрические суммы с показательными функциями и рас-пределение знаков периодических дробей, Матем. заметки, 8, № 5 (1970), 641—652.
2. Н. М. Коробов, Двойные тригонометрические суммы и их приложения к оценке рациональных сумм, Матем. заметки, 6, № 1 (1969), 25—34.
3. К. Прахар, Распределение простых чисел, Москва, изд-во «Мир», 1967.
