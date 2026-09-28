О распределении знаков в периодических дробях

Н. М. Коробов (Москва)

Пусть $\frac{a}{m}$ — несократимая правильная дробь и $q \geqslant 2$ — произвольное целое, взаимно простое с $m$. Известно, что при записи числа $\frac{a}{m}$ в системе числения с основанием $q$ возникает бесконечная чисто периодическая дробь

$$\frac{a}{m} = 0, \gamma_1 \gamma_2 \dots \gamma_x \dots, \gamma_{x+t} = \gamma_x (x \geqslant 1),$$

(1)

с периодом $t$, равным показателю, которое $q$ принимают по модулю $m$.

Обозначим через $N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right)$ число выполненей равенства

$$\gamma_{x+1} \dots \gamma_{x+n} = \delta_1 \dots \delta_n (x=0,1,\dots,P-1),$$

(2)

где $P \leqslant t$, $n \geqslant 1$ и $\delta_1 \dots \delta_n$ — произвольное фиксированное $n$-значное число в $q$-ичной системе численения. Иначе говоря, $N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right)$ — число появления заданной группы из $n$ знаков $\delta_1 \dots \delta_n$ среди первых $P$ групп

$$\gamma_1 \dots \gamma_n, \gamma_2 \dots \gamma_{n+1}, \dots, \gamma_P \dots \gamma_{P+n-1},$$

образованных соседними знаками дроби (1).

Пусть, далее, $R_n$ — отклонение величины $N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right)$ от ее среднего значения:

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right) = \frac{1}{q^n} P + P_n.$$

Степень равномерности распределения знаков в периоде или части периода дроби будет, очевидно, характеризовать оценкой величины $R_n$.

В моей работе [1] для случая $n=1$ и $P=\tau$ были найдены условия, при которых справедлива нетривиальная оценка отклонения $R_1$, т. е. условия равномерности распределения отдельных знаков в полном периоде дроби (1).

В первом параграфе настоящего работы вопрос о равномерности распределения знаков в полном периоде дроби решается для произвольного $n \geqslant 1$ и любого выбора группы знаков $\delta_1 \dots \delta_n$. При этом выявется (теорема 1), что полученная оценка отклонения $R_n$ не допускает дальнейшего уличшения. Эта оценка зависит от характеристики знамена-tеля дроби на простые сомножители и при фиксировании простых может быть записана в виде

$$N_{\tau} \left( \delta_{1} \dots \delta_{n}; \frac{a}{m} \right) = \frac{1}{q^{n}} \tau + O(1).$$

Обозначим через $T_P(h_1, h_2)$ число решений сравнения

$$aq^x \equiv y (\bmod m), \quad 0 \leqslant x < P, \quad h_1 < y \leqslant h_2.$$ (3)

Доказательство теоремы 1 основывает на тожестве

$$N_P \left( \delta_{1} \dots \delta_{n}; \frac{a}{m} \right) = T_P(h_1, h_2),$$ (4)

справедливом при специальном выборе целых $h_1$ и $h_2$. Это также свойит вопрос о распределении знаков к вопросы о числе решений сравнения (3) и, тем самым, к вопросу об оценке тригонометрических сумм

$$S(P) = \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{m}} \quad (P \leqslant \tau).$$ (5)

В теореме 2 с помощью точекства (4) устанавливается связь между числом появления заданной группы знаков в периодах двух дробей $\frac{a}{m}$ и $\frac{a'}{m'}$, где $m$ и $m'$ имеют одинаковые простые делители и $m' < m$.

При определениях условий для $m \equiv m'$ ($\bmod q^n$) эта связь выражается равенством

$$N_{\tau} \left( \delta_{1} \dots \delta_{v}; \frac{a}{m} \right) - \frac{1}{q^v} \tau = N_{\tau'} \left( \delta_{1} \dots \delta_{v}; \frac{a'}{m'} \right) - \frac{1}{q^v} \tau',$$ (6)

где $\tau$ и $\tau'$ — периоды дробей, $v$ — любое целое из интервала $1 \leqslant v \leqslant n$ и $\delta_{1} \dots \delta_{v}$ — произвольное $v$-значение число. Если $m$ возвращает, сохраняя неизменными свойства делителя, так что величина $m'$ не меняется, то равенство (6) позволяет судить о распределении групп знаков в периодах дробей $\frac{a}{m}$ по распределению таких же группы знаков в периоде фиксированной дроби $\frac{a'}{m'}$.

Во втором параграфе исследуется вопрос о распределении знаков в части перiodа дроби (1). В теореме 3 с помощью несложных оценок тригонометрических сумм вида (5) показано, что при любом $\varepsilon > 0$ справедливо равенство

$$N_P \left( \delta_{1} \dots \delta_{n}; \frac{a}{m} \right) = \frac{1}{q^n} P + O\left(m^{\frac{1}{2} + \varepsilon}\right).$$

Из этого равенства следует, что в достаточно большой части перiodа $(m^{\frac{1}{2} + \varepsilon} < P < \tau)$ произвольные $n$-значения $\delta_{1} \dots \delta_n$ распределены равномерно.

Вопрос о распределении знаков в малой части перiodа значительного труднее. В теореме 5 дано его решение для случая, когда значение двоби равен степени простого числа. Оно основывает на полученной в теореме 4 оценке

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq x}{m}} \right| < 3P^{1-\frac{\gamma}{r^2}} (m = p^\alpha),$$

где $\gamma > 0$ — абсцилотная константа и $r$ определяено условием $P^r = m$. Эта оценка нетривиальная при $P > e^{165 \ln^2/s\tau}$, т. е. для всех $P$, начиная со значений, составляющих очень малую часть периода $\tau$. Примерно при такой же нижней границе для $P$ нетривиальная и асимптотическая формула, полученная в теореме 5:

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{p^\alpha} \right) = \frac{1}{q^n} P + O(rP^{1-\frac{\gamma}{r^2}}\ln P).$$

§ 1. Распределение знаков в полном периоде

Пусть $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}$ — каноническое разложение $m$ на простые компоненты, $m_0 = p_1 \dots p_s$ и $\tau_0$ — показатель, которое принимает $q$ по модулю $m_0$. Определям величины $\beta_1, \dots, \beta_s$ с помощью условия

$$q^{(\mu+1)\tau_0} - 1 = u_0 p_1^{\beta_1} \dots p_s^{\beta_s}, \quad (u_0, p_1 \dots p_s) = 1,$$

где $\mu = 1$, если $m \equiv 0$ (2), $\tau_0 \equiv 1$ (2) и $q \equiv 3$ (4), и $\mu = 0$ в остальных случаях. Будем для определения считать, что те из величины $\alpha_v$, для которых выполняется неравенство $\alpha_v > \beta_v$, стоит на первых $r$ местах $(0 \leq r \leq s)$, так что $\alpha_v > \beta_v$ при $v \leq r$ и $\alpha_v \leq \beta_v$ при $v > r$.

Выберем

$$m' = p_1^{\beta_1} \dots p_r^{\beta_r} p_{r+1}^{\alpha_r+1} \dots p_s^{\alpha_s}$$

и обозначим через $\tau$ и $\tau'$ показатели, которые $q$ принадлежит по модели $m$ и $m'$ соответственно. Легко показать (см., например, [1], лемма 1), что справедливо равенства

$$q^\tau = 1 + um, \quad (u, p_1 \dots p_r) = 1,$$

$$\tau = \frac{m}{m'} \tau', \quad \tau' = \begin{cases} 2 \tau_0, & \text{если } \mu = 1 \text{ и } m \equiv 0 \\ \tau_0 & \text{в остальных случаях.} \end{cases}$$

Пусть $(a, m) = 1$ и $T_P(h_1, h_2)$ — число решений сравнения

$$aq^x \equiv y (\bmod m), \quad 0 \leq x < P, \quad h_1 < y \leq h_2.$$

Если $h_2 = h_1$, будем считать, что $T_P(h_1, h_2) = 0$. Отметим два свойства величины $T_P(h_1, h_2)$, справедливых при $P = \tau$.

1°. Если $h_2 \equiv h_1 + h'$ (mod $m'$) и $h' \geq 0$, то выполяется равенство

$$T_\tau(h_1, h_2) = \frac{h_2 - h_1 - h'}{m} \tau + T_{\tau'}(h_1, h_1 + h').$$

2°. Если $h_1 \equiv h'_1 (\bmod m')$, $h_2 \equiv h'_2 (\bmod m')$ и $h'_2 \geqslant h'_1$, то выполняется равенство

$$T_{\tau}(h_1, h_2) = \frac{h_2 - h'_2 - (h_1 - h'_1)}{m} \tau + T_{\tau'}(h'_1, h'_2).$$

Доказательство первого из этих свойств, основанное на возникторе вычисления сумм $S(\tau)$, дано в лемме 2 работы [1]. Для доказательства второго свойства рассмотрим сравнение

$$aq^x \equiv y (\bmod m'), \quad 0 \leqslant x < \tau', h_1 < y \leqslant h_1 + h,$$

$$aq^x \equiv y (\bmod m'), \quad 0 \leqslant x < \tau', h'_1 < y \leqslant h'_1 + h,$$

где $h \geqslant 0$ — произвольное целое число. Так как, по условию, $h_1 \equiv h'_1 (\bmod m')$, то эти сравнения имеют одинаковое число решения:

$$T_{\tau'}(h_1, h_1 + h) = T_{\tau'}(h'_1, h'_1 + h).$$

Отсюда, заменяя, что $h_2 \equiv h_1 + h'_2 - h'_1 (\bmod m')$, и получаем утверждение 2°:

$$T_{\tau}(h_1, h_2) = \frac{h_2 - h_1 - (h'_2 - h'_1)}{m} \tau + T_{\tau'}(h_1, h_1 + h'_2 - h'_1) =$$

$$= \frac{h_2 - h'_2 - (h_1 - h'_1)}{m} \tau + T_{\tau'}(h'_1, h'_2).$$

Теорема 1. Пусть $(q, m) = 1$ и $\frac{a}{m}$ – произвольная несократимая правильная дробь. Тогда при любом $n \geqslant 1$ и любом выборе знаков $\delta_1...\delta_n$ справедливо равенство

$$N_{\tau} \left( \delta_1 ... \delta_n; \frac{a}{m} \right) = \frac{1}{q^n} \tau + R_n,$$

еде для отклонения $R_n$ выполнется оценка

$$|R_n| \leqslant \left( 1 - \frac{1}{q^n} \right) \tau'.$$

Доказательство. Определим величины $t$, $h_1$ и $h_2$ с помощью равенств

$$0, \delta_1 ... \delta_n = \frac{t}{q^n}, \quad h_1 = \left[ \frac{tm}{q^n} \right], \quad h_2 = \left[ \frac{(t+1)m}{q^n} \right]$$

и обозначим через $h'$ наменный неоргциональный вычет разности $h_2 - h_1$ по модулю $m'$:

$$h_2 - h_1 \equiv h' (\bmod m'), \quad 0 \leqslant h' < m'.$$

Легко показать, что тогда

$$\frac{h_2 - h_1 - h'}{m} \tau = \frac{\tau}{q^n} - \left\{ \frac{m}{m' q^n} \right\} \tau' + \begin{cases} \tau', & \text{если } h' = 0 \text{ и } \left\{ \frac{(t+1)m}{q^n} \right\} < \left\{ \frac{tm}{q^n} \right\}, \\ 0 & \text{в остальных случаях.} \end{cases}$$

9 Математический сборник, т. 89(131), № 4(12)

Действительно,

$$h_2 - h_1 = \frac{m}{q^n} - \left\{\frac{(t+1)m}{q^n}\right\} + \left\{\frac{tm}{q^n}\right\}$$

и, следовательно,

$$\frac{h_2 - h_1 - h'}{m'} = \left[ \frac{m}{m'q^n} \right] - \left[ \frac{m}{m'q^n} - \frac{h_2 - h_1 - h'}{m'} \right] =$$

$$= \left[ \frac{m}{m'q^n} \right] - \left[ \frac{h'}{m'} + \frac{1}{m'} \left( \left\{\frac{(t+1)m}{q^n}\right\} - \left\{\frac{tm}{q^n}\right\} \right) \right].$$

Отсюда, пользовательно $\tau' = \frac{m'}{m} \tau$, получаем

$$\frac{h_2 - h_1 - h'}{m} \tau = \left[ \frac{m}{m'q^n} \right] \tau' - \left[ \frac{h' + \left\{\frac{(t+1)m}{q^n}\right\} - \left\{\frac{tm}{q^n}\right\}}{m'} \right] \tau' =$$

$$= \frac{\tau}{q^n} - \left\{\frac{m}{m'q^n} \right\} \tau' - \left[ \frac{h' + \left\{\frac{(t+1)m}{q^n}\right\} - \left\{\frac{tm}{q^n}\right\}}{m'} \right] \tau',$$

что совпадает с равенством (12).

Пусть $x$ — любое решение уравнения

$$\gamma_{x+1} \dots \gamma_{x+n} = \delta_1 \dots \delta_n \quad (0 \leqslant x < P).$$

Тогда, согласно (1), получим

$$\left\{\frac{aq^x}{m}\right\} = 0, \gamma_{x+1} \dots \gamma_{x+n} \gamma_{x+n+1} \dots = 0, \delta_1 \dots \delta_n + \frac{\theta(x)}{q^n} = \frac{t + \theta(x)}{q^n},$$

где $0 < \theta(x) < 1$. Отсюда видно, что равенство (13) выполняется для тех и только тех $x$, для которых

$$\frac{t}{q^n} < \left\{\frac{aq^x}{m}\right\} < \frac{t+1}{q^n}, \quad 0 \leqslant x < P,$$

или, что то же,

$$\frac{h_1}{m} < \left\{\frac{aq^x}{m}\right\} \leqslant \frac{h_2}{m}, \quad 0 \leqslant x < P.$$

Но число решений этого неравенства равно числу решений сравнений

$$aq^x \equiv y (\bmod m), \quad 0 \leqslant x < P, \quad h_1 < y \leqslant h_2,$$

и, следовательно,

$$N_P \left(\delta_1 \dots \delta_n; \frac{a}{m}\right) = T_P(h_1, h_2).$$

Отсюда, пользовательно $1^\circ$, при $P = \tau$ получим

$$N_\tau \left(\delta_1 \dots \delta_n, \frac{a}{m}\right) = \frac{h_2 - h_1 - h'}{m} \tau + T_{\tau'} \left(h_1, h_1 + h'\right) = \frac{\tau}{q^n} + R_n,$$

где в силу (12)

$$R = T_{\tau'} \left( h_1, h_1 + h' \right) - \left\{ \frac{m}{m' q^n} \right\} \tau' + \begin{cases} \tau', & \text{ если } h' = 0 \text{ и } \left\{ \frac{(t+1) m}{q^n} \right\} < \left\{ \frac{tm}{q^n} \right\}, \\ 0 & \text{ в остальных случаях.} \end{cases}$$

(15)

Теперь, замечая, что

$$m' | m, \quad T_{\tau'} \left( h_1, h_1 \right) = 0 \text{ и } 0 \leqslant T_{\tau'} \left( h_1, h_1 + h' \right) \leqslant \tau'.$$

после очередных выкладок получаем утверждение теоремы:

$$| R_n | \leqslant \left( 1 - \frac{1}{q^n} \right) \tau'.$$

Легко видеть, что оценка (11) уже не допускает существенного численния, так как она получена путем независимого отрубления точного равенства (15). Заметим еще, что при $\tau' = 1$ из теоремы 1 следует оценка

$$\left| N_\tau \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) - \frac{1}{q^n} \tau \right| < 1.$$

Так будет, например, при $q = 4$ и $m = 3^\alpha$. Вообщество, для $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}$ при фиксированных $p_v$ и растущих $a_v$ величины $\tau'$ будет ограничена, и, следовательно, для любого $n$-значного числа $\delta_1 \dots \delta_n$ получим

$$N_\tau \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = \frac{1}{q^n} \tau + O(1).$$

Пусть $a'$ — наименьший неотрицательный выбор числа $a$ по модулю $m'$. В следующей теореме устанавливается связь между числом появлений заданной группы знаков в периодах дробей

$$\frac{a}{m} = 0, \gamma_1 \gamma_2 \dots \gamma_x \dots (\gamma_{x+\tau} = \gamma_x)$$

и

$$\frac{a'}{m'} = 0, \gamma_1' \gamma_2' \dots \gamma_x' \dots (\gamma_{x+\tau}' = \gamma_x').$$

Teorema 2. Если при некотором $n \geqslant 1$ выполняется сравнение

$$m \equiv m' (\bmod q^n),$$

то при любом $v=1, 2, \ldots, n$ и любом выбorne знаков $\delta_1, \ldots, \delta_v$ справедливо

$$N_\tau \left( \delta_1 \dots \delta_v; \frac{a}{m} \right) - \frac{\tau}{q^v} = N_{\tau'} \left( \delta_1 \dots \delta_v; \frac{a'}{m'} \right) - \frac{\tau'}{q^v}.$$

Доказательство. Определим целые $t, h_1, h_1', h_2$ и $h_2'$ с помощью равенств

$$0, \delta_1 \dots \delta_v = \frac{t}{q^v}, \quad h_1 = \left[ \frac{tm}{q^v} \right], \quad h_1' = \left[ \frac{tm'}{q^v} \right],$$

$$h_2 = \left[ \frac{(t+1)m}{q^v} \right], \quad h'_2 = \left[ \frac{(t+1)m'}{q^v} \right],$$

где $v$ — любое целое из интервала $1 \leqslant v \leqslant n$.

Пользованием $m \equiv m'$ (mod $q^v$), справедливым при $1 \leqslant v \leqslant n$, получим

$$h_1 - h'_1 = \frac{t(m-m')}{q^v} - \left\{\frac{tm}{q^v}\right\} + \left\{\frac{tm'}{q^v}\right\} = \frac{t(m-m')}{q^v}. \tag{16}$$

Отсюда, так как $(q,m) = 1$ и $m'|m$, следует, что

$$h_1 \equiv h'_1 (\bmod m').$$

Аналогично получаем соответствия

$$h_2 - h'_2 = \frac{(t+1)(m-m')}{q^v}, \quad h_2 \equiv h'_2 (\bmod m'). \tag{17}$$

Теперь, пользовясь свойством $2^\circ$, получим

$$T_\tau(h_1,h_2) = \frac{h_2-h'_2-(h_1-h'_1)}{m} \tau + T_{\tau'} (h'_1,h'_2).$$

Но, в силу (16) и (17),

$$\frac{h_2-h'_2-(h_1-h'_1)}{m} \tau = \frac{m-m'}{q^vm} \tau = \frac{\tau-\tau'}{q^v}$$

и, следовательно,

$$T_\tau(h_1,h_2) - \frac{\tau}{q^v} = T_{\tau'} (h'_1,h'_2) - \frac{\tau'}{q^v}.$$

Отсюда, так как, согласно (14),

$$N_\tau\left(\delta_1 \ldots \delta_v; \frac{a}{m}\right) = T_\tau(h_1,h_2) \text{ и } N_{\tau'} \left(\delta_1 \ldots \delta_v; \frac{a'}{m'}\right) = T_{\tau'} \left(h'_1,h'_2\right),$$

следует утверждение теоремы:

$$N_\tau\left(\delta_1 \ldots \delta_v; \frac{a}{m}\right) - \frac{\tau}{q^v} = N_{\tau'} \left(\delta_1 \ldots \delta_v; \frac{a'}{m'}\right) - \frac{\tau'}{q^v}.$$

Отметим особо случай $q=2$, $m=p^\alpha$ и $m'=p^\beta$, где $p>2$ – простое число. Пусть $k_0$ и $k$ определяны из условий

$$p-1 = 2^{k_0}u_0, \quad 2 \neq u_0; \quad \alpha-\beta = 2^{k}u, \quad 2 \neq u.$$

Тогда легко показать, что $m \equiv m'$ (mod $2^n$), где $n$ определяется равенством

$$n = \begin{cases} k+2, & \text{ если } k_0 = 1 \text{ и } k \geqslant 1, \\ k+k_0 & \text{ в остальных случаях.} \end{cases} \tag{18}$$

Если, в частности, $\beta = 1$, то при $\alpha > 1$ и $v \leqslant n$ число полвленной лобого $v$-значного числа в период двойного разложения дроби $\frac{1}{p^\alpha}$ будет на одну и ту же величины $\left(\frac{\tau - \tau'}{2^v}\right)$ больше, чем в период двойного разложения дроби $\frac{1}{p}$.

Так, например, при $m=27$ получим $m'=3$, $\tau=18$, $\tau'=2$ и $n=3$. Следовательно, число появлений любой группы из одного, двух или трех

$$\text{Tаблица значений } N_{\tau} \left( \delta_1 \dots \delta_v; \frac{1}{\rho^\alpha} \right)$$

| $\frac{1}{p^\alpha}$ | $\frac{1}{3}$ | $\frac{1}{9}$ | $\frac{1}{27}$ | $\frac{1}{81}$ | $\frac{1}{5}$ | $\frac{1}{25}$ | $\frac{1}{125}$ | $\frac{1}{7}$ | $\frac{1}{49}$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | 1 | 3 | 9 | 27 | 2 | 10 | 50 | 2 | 11 |
| 1 | 1 | 3 | 9 | 27 | 2 | 10 | 50 | 1 | 10 |

| 00 | 0 | 2 | 4 | 14 | 1 | 5 | 25 | 1 | 6 |
| 01 | 1 | 1 | 5 | 13 | 1 | 5 | 25 | 1 | 5 |
| 10 | 1 | 1 | 5 | 13 | 1 | 5 | 25 | 1 | 5 |
| 11 | 0 | 2 | 4 | 14 | 1 | 5 | 25 | 0 | 5 |

| 000 | 0 | 1 | 2 | 7 | 0 | 3 | 12 | 0 | 3 |
| 001 | 0 | 1 | 2 | 7 | 1 | 2 | 13 | 1 | 3 |
| 010 | 1 | 0 | 3 | 6 | 0 | 3 | 12 | 1 | 3 |
| 011 | 0 | 1 | 2 | 7 | 1 | 2 | 13 | 0 | 2 |
| 100 | 0 | 1 | 2 | 7 | 1 | 2 | 13 | 0 | 3 |
| 101 | 1 | 0 | 3 | 6 | 0 | 3 | 12 | 1 | 2 |
| 110 | 0 | 1 | 2 | 7 | 1 | 2 | 13 | 0 | 2 |
| 111 | 0 | 1 | 2 | 7 | 0 | 3 | 12 | 0 | 3 |

знаков в период дроби

$$\frac{1}{27} = 0, (000010010111101101) 00 \dots$$

будет соответствен на 8, 4 и 2 большие числа появления такойже группы знаков в период дроби

$$\frac{1}{3} = 0, (01) 01 \dots \quad *.$$

Аналогично, число появлении любой группы из одного или двух знаков в период дроби

$$\frac{1}{25} = 0, (00001010001111010111) 00 \dots$$

* Согласно (2) периоду дроби $\frac{1}{3}$ принимается двумячные числа 01 и 10 и трехчные числа 010 и 101.

соответствие на 8 и 4 большие числа появления такой же группы знаков в периоде дроби

$$\frac{1}{5} = 0, (0011) 00 \dots$$

Для группы из трех знаков это свойство может не выполняться, так как $n$, определяенное согласно (18), оказывается здесь равным 2. Из приведенной выше таблицы видно, что для трехначных чисел это свойство действительное уже невыполняется.

§ 2. Распределение знаков в части перiodа

Пусть $P < \tau, n \geqslant 1$ и $\delta_1 \ldots \delta_n$ — произвольное $n$-значное число в системе численя с основанием $q \geqslant 2$. Вопрос о распределении группы знаков в части периода добри $\frac{a}{m}$, т. е. вопрос о находлении асимптотической формулы для величины $N_P\left(\delta_1 \ldots \delta_n; \frac{a}{m}\right)$ решается по-разному в зависимости от того, будет ли $P$ больше или меньше $m^{\frac{1}{2}} + \varepsilon$, где $\varepsilon$ — произвольное малое положительное число.

Распределение знаков в большей части периода (при $P > m^{\frac{1}{2}} + \varepsilon$) исследуется сравнительно просто с помощью следующей леммы.

Лемма 2. Пусть $m \geqslant 2$ — произвольное целое, $m'$ определяено согласно (8), $(b, m) = d, (q, m) = 1$ и $\tau$ — показатель, который $q$ принадлежит по модулю $m$. Тогда при $P \leqslant \tau$ и $d < \frac{m}{m'}$ выполняется оценка

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{bqx}{m}} \right| < \sqrt{\frac{m}{d}} \left(1 + \ln \frac{m}{d}\right).$$

Доказательство. Рассмотрим сумму

$$\sigma(a) = \sum_{x=0}^{\tau-1} e^{2\pi i \left(\frac{aqx}{m} + \frac{cx}{\tau}\right)},$$

где $(a, m) = 1$ и $c$ — произвольное целое число. Так как, очевидно,

$$\left\{ \frac{aqx+\tau}{m} + \frac{c(x+\tau)}{\tau} \right\} = \left\{ \frac{aqx}{m} + \frac{cx}{\tau} \right\},$$

то для любого целого $y$ получим

$$\sigma(a) = \sum_{x=0}^{\tau-1} e^{2\pi i \left[ \frac{aqx+y}{m} + \frac{c(x+y)}{\tau} \right]},$$

и, следовательно,

$$|\sigma(a)| = \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{aqyqx}{m} + \frac{cx}{\tau} \right)} \right|.$$

Но тогда

$$\tau | \sigma(a)|^2 = \sum_{y=1}^{\tau} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{aq y q x}{m} + \frac{c x}{\tau} \right)} \right|^2 \leqslant \sum_{y=1}^{m} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{y q x}{m} + \frac{c x}{\tau} \right)} \right|^2 = m\tau,$$
$$|\sigma(a)| \leqslant \sqrt{m}.$$

При $(b,m) = 1$ утверждение леммы получается отсюда с помощью общного сведения оценки неполной суммы (19) к оценке полной суммы $\sigma(b)$:

$$\sum_{x=0}^{P-1} e^{2\pi i \frac{bq x}{m}} = \frac{1}{\tau} \sum_{c=1}^{T} \sum_{y=0}^{P-1} e^{-2\pi i \frac{cy}{\tau}} \sum_{x=0}^{T-1} e^{2\pi i \left( \frac{bq x}{m} + \frac{c x}{\tau} \right)},$$
$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{bq x}{m}} \right| \leqslant \max_{1 \leqslant c \leqslant \tau} \left| \sum_{x=0}^{T-1} e^{2\pi i \left( \frac{bq x}{m} + \frac{c x}{\tau} \right)} \right| (1 + \ln \tau) \leqslant \sqrt{m} (1 + \ln m).$$

Рассмотрим случай $(b,m) = d$, где $1 \leqslant d < \frac{m}{m'}$. Пусть $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}$ — каноническое разложение $m$ на простые сомножители и $d = p_1^{k_1} \dots p_s^{k_s}$ ($0 \leqslant k_v \leqslant \alpha_v, 1 \leqslant v \leqslant s$). Так как $d < \frac{m}{m'}$ и, согласно (8), $\frac{m}{m'} = p_1^{\alpha_1-\beta_1} \dots p_r^{\alpha_r-\beta_r}$, то $d \neq 0$ (mod $p_1^{\alpha_1-\beta_1} \dots p_r^{\alpha_r-\beta_r}$). Следовательно, хотя бы для одного $v$ ($1 \leqslant v \leq r$) выполняется оценка $k_v < \alpha_v - \beta_v$. Но, как показано в [1] (теорема 2), в этом случае справедливо равенство

$$\sum_{x=0}^{\tau-1} e^{2\pi i \frac{bq x}{m}} = 0.$$

Пусть $\tau_d$ — показатель, которое $q$ принимает по модulo $\frac{m}{d}$. Тогда, очевидно,

$$\sum_{x=0}^{\tau_d-1} e^{2\pi i \frac{bq x}{m}} = \frac{\tau_d}{\tau} \sum_{x=0}^{\tau-1} e^{2\pi i \frac{bq x}{m}} = 0.$$

Определим $P_d$ условиями

$$P \equiv P_d (\text{mod } \tau_d), \quad 1 \leqslant P_d \leqslant \tau_d.$$

Тогда, пользоватьсяравенством (21) и применяющая оценку (20), получим утверждение леммы:

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{bq x}{m}} \right| = \left| \sum_{x=0}^{P_d-1} e^{2\pi i \frac{bq x}{m}} \right| \leqslant \sqrt{\frac{m}{d}} \left( 1 + \ln \frac{m}{d} \right).$$

Teorema 3. Пусть $m = p_1^{\alpha_1} \dots p_s^{\alpha_s}, \alpha_v \geqslant 2 (v = 1, 2, \dots, s)$ и $P \leqslant \tau$. То еда для всякого $n \geqslant 1$ и всякоzo n-значного числа $\delta_1 \dots \delta_n$ при любом $\varepsilon > 0$ справедливо равенство

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = \frac{1}{q^n} P + O\left(m^{\frac{1}{2}+\varepsilon}\right),$$

ede константа в знаке 0 зависит только от ε.

Доказательство. Пусть целые $t, h_1$ и $h_2$ определяны с помощью равенств

$$0, \delta_1 \dots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[ \frac{tm}{q^n} \right], \quad h_2 = \left[ \frac{(t+1)m}{q^n} \right]$$

и $T_P(h_1, h_2)$ — число решений сравнения

$$aq^x \equiv y (\bmod m), \quad 0 \leqslant x < P, \quad h_1 < y \leqslant h_2.$$

Так как, согласно (14),

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right) = T_P(h_1, h_2),$$

то, очевидно,

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right) = \frac{1}{m} \sum_{x=0}^{P-1} \sum_{y=h_1+1}^{h_2} \sum_{z=0}^{m-1} e^{2\pi i \left( \frac{aq^x - y}{m} \right)} = \frac{h_2 - h_1}{m} P + R,$$

где

$$|R| \leqslant \frac{1}{m} \sum_{z=1}^{m-1} \left| \sum_{y=h_1+1}^{h_2} e^{-2\pi i \frac{yz}{m}} \right| \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{m}} \right| \leqslant$$

$$\leqslant \sum_{z=1}^{m-1} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{m}} \right| = \sum_{d|m} \sum_{\substack{(z,m)=d \\ 1 \leqslant z < m}} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{m}} \right|.$$

Но из (19) следует, что при $d < \frac{m}{m'}$

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{m}} \right| < \sqrt{m}(1 + \ln m).$$

Пользовать этой оценкой и применяя при $d \geqslant \frac{m}{m'}$ тривиально оценику, получим

$$|R| \leqslant \sqrt{m}(1 + \ln m) \sum_{d|m} \sum_{\substack{(z,m)=d \\ 1 \leqslant z < m}} \frac{1}{z} + P \sum_{d|m} \sum_{\substack{(z,m)=d \\ 1 \leqslant z < m}} \frac{1}{z} \leqslant$$

$$\leqslant \sqrt{m}(1 + \ln m)^2 + \tau \sum_{d|m} \sum_{\substack{1 \leqslant z_1 \leqslant \frac{m}{d}}} \frac{1}{z_1}.$$

Так как число делителей $m$ не превыходит $C(\varepsilon)m^{\varepsilon/2}$, то отсюда следует, что

$$|R| \leqslant \sqrt{m}(1 + \ln m)^2 + C(\varepsilon)\tau \frac{m'}{m}(1 + \ln m)m^{\varepsilon/2}.$$

Но, по условиям, $\alpha_v \geqslant 2$ ($v = 1, 2, ..., s$) и, следовательно,

$$\tau \frac{m'}{m} = \tau' < p_1 \ldots p_s \leqslant \sqrt{m}.$$

Подставляя эту оценку в (25), получаем

$$|R| \leqslant \sqrt{m} (\Gamma + \ln m)^2 + C(\varepsilon) m^{\frac{1}{2}} + \frac{\varepsilon}{2} (1 + \ln m) = O\left(m^{\frac{1}{2}} + \varepsilon\right).$$

Отсюда в силу (23) и (22) следует утверждение теоремы:

$$N_P \left( \delta_1 \dots \delta_n; \frac{a}{m} \right) = \frac{1}{q^n} P + \left\{ \frac{tm}{q^n} \right\} - \left\{ \frac{(t+1)m}{q^n} \right\} \frac{P}{m} + R = \frac{1}{q^n} P + O\left(m^{\frac{1}{2}} + \varepsilon\right).$$

Ясно, что равномерность распределения знаков следует из этой асимптотической формулы лишь в том случае, когда расматривается достаточно большая часть периода и когда сам период дроби $\frac{a}{m}$ достигающего велики: $m^{\frac{1}{2}} + \varepsilon < P < \tau$. Легко показать, что нужная величина перiodа будет обеспечена, если потребовать, например, чтобы выполнялись неравенства $\alpha_v > 2\beta_v$ ($v=1, 2, ..., s$).

Действительно, пусть $\alpha = \max_{\substack{1 \leqslant v \leqslant s \\ }} \alpha_v$. Тогда

$$p_1 \dots p_s \geqslant \left(p_1^{\alpha_1} \dots p_s^{\alpha_s}\right)^{\frac{1}{\alpha}} = m^{\frac{1}{\alpha}},$$

$$p_1^{\alpha_1-\beta_1} \dots p_s^{\alpha_s-\beta_s} \geqslant p_1^{\frac{\alpha_1+1}{2}} \dots p_s^{\frac{\alpha_s+1}{2}} \geqslant m^{\frac{1}{2}} + \frac{1}{2\alpha},$$

и, следовательно,

$$\tau = \tau' \frac{m}{m'} \geqslant p_1^{\alpha_1-\beta_1} \dots p_s^{\alpha_s-\beta_s} \geqslant m^{\frac{1}{2}} + \frac{1}{2\alpha}.$$

Перейдем теперь к вопросу о распределении знаков в малой части периода. Этот вопрос труднее предыдущero, и для его решения приходится привлекать значительное более сложные методы оценки соответствующих трионометрических сумм.

Пусть $n \geqslant 2$, $f(x, y) = a_1 xy + \ldots + a_n x^n y^n$ и при $v=1, 2, ..., n$ выполняются равенства

$$\alpha_v = \frac{a_v}{q_v} + \frac{\theta_v}{q_v^2}, \quad (a_v, q_v) = 1, \mid \theta_v \mid \leqslant 1.$$

Обозначим через $S$ двойную трионометрическую сумму:

$$S = \sum_{x,y=1}^{P} e^{2\pi i f(x,y)}.$$

Для оценки неполных сумм с показательными функциями будет нужно следующего лемма, представляющая собой следующие теоремы 1 из работы [2].

Лемma 3. Для двойной трионометрической суммы (26) при любом натуральном k выполняется оценка

$$|S|^{2k^2} \leqslant (8k\sqrt{\ln 3Q})^n P^{2k(2k-1)} N_k,n(P)W,$$

еде $Q = \max_{1 \leqslant v \leqslant n} q_v$, $W$ определяено равенством

$$W = \prod_{v=1}^{n} \min \left( P^v, \frac{P}{\sqrt{q_v}} + \sqrt{q_v} \right)$$

и $N_{k,n}(P)$ — число решений системы уравнений

$$x_1^v + \ldots + x_k^v = y_1^v + \ldots + y_k^v \quad (1 \leqslant v \leqslant n, 1 \leqslant x_j, y_j \leqslant P).$$

Доказательство. Согласно следствию теоремы 1 из [2] для двойной суммы

$$S(P_1, P_2) = \sum_{x=1}^{P_1} \sum_{y=1}^{P_2} e^{\pi i f(x,y)}$$

при любых натуральных $k_1$ и $k_2$ справедлива оценка

$$|S(P_1, P_2)|^{4k_1 k_2} \leqslant (32 k_1 k_2)^n P_1^{2k_1(2k_2-1)} P_2^{2k_2(2k_1-1)} N_{k_1,n}(P_1) N_{k_2,n}(P_2) W_1,$$

где

$$W_1 = \prod_{v=1}^{n} \min \left[ P_1^v P_2^v, \left(\frac{P^v}{q^v} + 1\right) \left(P_2^v + q_v \ln q_v\right) \right].$$

Выберем здесь $P_1 = P_2 = P$ и $k_1 = k_2 = k$. Тогда получим

$$|S|^{4k^2} \leqslant (8k)^{2n} P^{4k(2k-1)} N_{k,n}^2(P) W_1,$$

где

$$W_1 \leqslant (\ln 3Q)^n \prod_{v=1}^{n} \min \left[ P^{2v}, \left(\frac{P^v}{q^v} + 1\right)^2 q_v \right] \leqslant (\ln 3Q)^n W^2.$$

Отсюда после очевидных преобразований следует утверждение леммы:

$$|S|^{2k^2} \leqslant (8k)^n P^{2k(2k-1)} N_{k,n}(P) \sqrt{W_1} \leqslant (8k \sqrt{\ln 3Q})^n P^{2k(2k-1)} N_{k,n}(P) W.$$

Всюду далее будем предполагать, что $p$ — простое, $m = p^\alpha$ и величины $\beta$, т.п $\tau'$ выбраны согласно равенствам (7) и (9).

Теорема 4. Пусть $(q,p) = 1, (a,p) = 1, \alpha > 12\beta, \gamma = \frac{1}{3 \cdot 10^6}$ и $r$ определяено равенством $P^r = p^\alpha$. Если $1,5 < r < \frac{\alpha}{8\beta}$, то справедлива оценка

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aqx}{p\alpha}} \right| < 3P^{1-\frac{\gamma}{r^2}}.$$

Доказательство. Так как при $P \leqslant e^{2^9 3^5 r^2}$ утверждение теоремы тривиально, то будем предполагать, что $P > e^{2^9 3^5 r^2}$. Определим целые $s$ и $n$ с помощью условия

$$\frac{\alpha}{4r} - 1 < s \leqslant \frac{\alpha}{4r}, \quad \frac{\alpha}{s} - 1 \leqslant n < \frac{\alpha}{s}.$$

Легко проверить, что тогда будет выполнться оценки

$$n > 5, s > \beta, p^s \leqslant P^{\frac{1}{4}}, (8r)^3 s > n^2\alpha, p^s > n^{3^5n}, n < s(p-1).$$

Действительно,

$$n \geqslant \frac{\alpha}{4r} - 1 \geqslant 4r - 1 > 5, \quad s > \frac{\alpha}{4r} - 1 > 2\beta - 1 \geqslant \beta, \quad p^s \leqslant p^{\frac{\alpha}{4r}} = P^{\frac{1}{4}},$$

$$(8r)^3 s \geqslant \left[ \frac{4r(s+1)}{\alpha} \right]^3 \left( \frac{\alpha}{s} \right)^2 \alpha > n^2 \alpha, \quad p^s = P^{\frac{rs}{\alpha}} > e^{3^5 \frac{(8r)^3 s}{\alpha}} > e^{3^5 n^2} > n^{3^5 n},$$

$$n < 3^5 n \ln n < s \ln p < s(p-1).$$

Определям целые $a_1, \ldots, a_n$ с помощью равенства

$$n! \left(C_x^1 u p^s + \ldots + C_x^n u^p s n\right) = a_1 p^s x + \ldots + a_n p^sn x^n$$

и показем, что при $(u, p) = 1$ среди величины $a_v$ нет кратных $p^s$.

Действительно, сравнивая коэффициенты при $x^v$, получим

$$a_v p^{sv} \equiv \frac{n!}{v!} u^s p^{sv} (\bmod p^{s(v+1)}), \quad a_v \equiv \frac{n!}{v!} u^s (\bmod p^s).$$

Пусть $p^{\omega v}$ — наивысшая степень $p$, делящая $\frac{n!}{v!}$. Тогда, так как $n < s(p-1)$, получим

$$\omega_v \leqslant \left[ \frac{n}{p} \right] + \left[ \frac{n}{p^2} \right] + \ldots < \frac{n}{p-1} < s,$$

и, следовательно,

$$(a_v, p^s) = p^{\omega v}, \quad 0 \leqslant \omega_v < s, \quad \omega_n = 0.$$

Обозначим через $\tau_s$ показатель, которое $q$ принимает по модулю $p^s$. Так как $s > \beta$, то, согласно (9),

$$q^{\tau_s} = 1 + u p^s, \quad (u, p) = 1, \quad \tau_s = \tau' p^{s-\beta} < p^s.$$

Но тогда, заменяя, что $s(n+1) \geqslant \alpha$, при любом целом $x \geqslant 0$ получим

$$q^{\tau_s x} = (1 + u p^s)^x = 1 + C_x^1 u p^s + C_x^2 u^p 2^{2s} + \ldots,$$

$$q^{\tau_s x} - 1 \equiv C_x^1 u p^s + \ldots + C_x^n u^p s n (\bmod p^\alpha).$$

Отсюда в силу (28), (30) и (27) следует, что

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq x}{p^\alpha}} \right| \leqslant \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{2\pi i \frac{aq x q^{\tau_s y z}}{p^\alpha}} \right| + \tau_s p^{2s} \leqslant$$

$$\leqslant \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{2\pi i \frac{aq x (C_x^1 u p^s + \ldots + C_x^n u^p s n))}{p^\alpha}} \right| + p^{3s} \leqslant$$

$$\leqslant \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{2\pi i \frac{aq x (a_1 p^s y z + \ldots + a_n p^s y n z n))}{n! p^\alpha}} \right| + P^3$$

Теперь, попытясь соответствием (29), получим

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq x}{p^\alpha}} \right| \leqslant \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right| + P^{\frac{3}{4}}.$$  

где

$$f_x(y,z) = \frac{aq^x (a_1 p^s y z + \ldots + a_n p^{sn} y^n z^n)}{n! p^\alpha} = \frac{b_1}{q_1} y z + \ldots + \frac{b_n}{q_n} y^n z^n,$$

$$p^{\alpha-vs-\omega_v} \leqslant q_v \leqslant n! p^{\alpha-vs-\omega_v}, \quad (b_v, q_v) = 1 \quad (v = 1, 2, \ldots, n).$$

Для оценки двойной суммы, стоящей в правой части неравенства (31), воспользуемся леммой 3:

$$\left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right|^{2k^2} \leqslant (8k \sqrt{\ln(n! p^\alpha)})^n p^{2sk(2k-1)} N_{k,n}(p^s) W,$$

$$W = \prod_{v=1}^{n} \min \left(p^{vs}, \frac{p^{vs}}{\sqrt{q_v}} + \sqrt{q_v}\right).$$

Так как $sn < \alpha \leqslant s(n+1)$, то, согласно (29), при $v \geqslant \frac{n+1}{2}$ выполняются оценки

$$q_v \leqslant n! p^{\alpha-vs} \leqslant n! p^{vs}, \quad q_v \geqslant p^{\alpha-vs-\omega_v} \geqslant \max(1, p^{(n-v-1)s}),$$

и, следовательно,

$$W \leqslant (2n!)^n \prod_{1 \leqslant v \leqslant \frac{n}{2}} p^{vs} \prod_{\frac{n}{2} < v \leqslant n} \frac{p^{vs}}{\sqrt{q_v}} \leqslant$$

$$\leqslant (2n!)^n p^{s \frac{n(n+1)}{2}} \prod_{\frac{n}{2} < v < n} p^{-s \frac{n-v-1}{2}} \leqslant 2n^{n^2} p^{s \frac{n(n+1)}{2}-s \frac{(n-2)(n-4)}{8}}.$$

Но, как показано в [3] (стр. 491), из теоремы Виноградова о среднем следует, что при $n > 5$, $k = 5n^2$ и $P_1 > n^{35n}$ справедлива оценка

$$N_{k,n}(P_1) \leqslant (10n^2)^{10n^2} 3^{50.13} P_1^{2k-\frac{n(n+1)}{2}+\frac{n^2}{64}}.$$

Так как, согласно (27), $n > 5$ и $p^s > n^{35n}$, то отсюда при $k = 5n^2$ и $P_1 = p^s$ следует, что

$$N_{k,n}(p^s) \leqslant 3^{59n^3} p^{2sk-s \frac{n(n+1)}{2}+\frac{sn^2}{64}}.$$

Теперь, попытясь неравенством

$$(8k \sqrt{\ln n! p^\alpha})^n < (40n^2)^n (\ln p^{2sn})^{\frac{n}{2}} < n^{n^2} p^{\frac{sn^2}{360}},$$

из (33), (34) и (35) получим

$$\left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right|^{2k^2} \leq 2n^2 n^2 \cdot 3^{59n^3} p^{4sk^2 + \frac{sn^2}{64} + \frac{sn^2}{360} - s \frac{(n-2)(n-4)}{8},$$

$$\left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right| \leq 3^{\frac{30n^3}{k^2}} p^{2s - \frac{sn^2}{214k^2}} < 2p^{2s - \frac{s}{5350n^2}}.$$

Наконец, так как $(sr)^3 s > n^2 \alpha$, то

$$p^{\frac{s}{n^2}} = P^{\frac{rs}{\alpha n^2}} > P^{\frac{1}{512r^2}},$$

и из (31) получаем утверждение теоремы:

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq x}{p^\alpha}} \right| \leq 2Pp^{-\frac{s}{5350n^2}} + P^{\frac{3}{4}} < 3P^{1 - \frac{1}{3 \cdot 10^6 r^2}}.$$

Заметим, не останавливаясь на этом подробнее, что при достаточно большом $\alpha$ полученная оценка, дополнительная оценкой из леммы 2, будет нетривиальная для всех $P$, начиная со значений, составляющих оценку часть перiodа $t$. В частности, для любого фиксированного $\varepsilon \in (0, 1)$ можно указать такие constants $\gamma_1 > 0$ и $\alpha_c = \alpha_0(\beta, \varepsilon)$, что при $\alpha > \alpha_0$ для всякого $P > \tau^\varepsilon$ будет справедливо оценка

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq x}{p^\alpha}} \right| < 3P^{1 - \gamma_1 \varepsilon^2}.$$

Легко также проверить, что нашемые значения $P$, начняя с которых оценка теоремы 4 может быть нетривиальной, имеют порядок $e^{M \ln \frac{2}{3} r}$, где $M \leq 165$ — некоторая абсциссная константа.

Теорема 5. Пусть $(a, p) = 1, (q, p) = 1, \alpha > 16\beta, \gamma = \frac{1}{3 \cdot 10^6} u r \text{ определено условием } P^r = p^\alpha$. Если $2 < r < \frac{\alpha}{8\beta}$, то для вскройного $n \geqslant 1$ и любое $n$-значное числа $\delta_1 \dots \delta_n$ справедливо равенство

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{p^\alpha}\right) = \frac{1}{q^n} P + O(rP^{1 - \frac{\gamma}{r^2}}\ln P).$$

Доказательство. Как и при доказательстве теоремы 3, определям целые $t, h_1$ и $h_2$ с помощью равенств

$$0, \delta_1 \dots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[\frac{tp^\alpha}{q^n}\right], \quad h_2 = \left[\frac{(t+1)p^\alpha}{q^n}\right].$$

Тогда, полагая в (23) $m = p^\alpha$, получим

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{p^\alpha}\right) = \frac{h_2 - h_1}{p^\alpha} P + R,$$

где, согласно (24), для $R$ выполняется оценка

$$|R| \leqslant \sum_{z=1}^{p^{\alpha}-1} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq x}{p^{\alpha}}} \right| = \sum_{v=0}^{\alpha-1} \sum_{\substack{(z, p^{\alpha})=p^v \\ 1 \leqslant z < p^{\alpha}}} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq x}{p^{\alpha}-v}} \right|.$$

Отсюда, полагая $z=p^v z_1$, получим

$$|R| \leqslant \sum_{v=0}^{\alpha-1} \frac{1}{p^v} \sum_{\substack{(z_1, p)=1 \\ 1 \leqslant z_1 < p^{\alpha}-v}} \frac{1}{z_1} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq x}{p^{\alpha}-v}} \right|.$$

Так как, по условияю, $P^r = p^{\alpha}$ и $2 < r < \frac{\alpha}{8\beta}$, то, выбирая $r_1 = r \frac{\alpha - v}{\alpha}$, при $v < \frac{\alpha}{4}$ получим

$$P^{rv} = p^{\alpha-v}, \quad 1,5 < r_v < \frac{\alpha - v}{8\beta},$$

и, следовательно, в силу теоремы 4

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq x}{p^{\alpha}-v}} \right| < 3P^{1-\frac{\gamma}{r^2}} < 3P^{1-\frac{\gamma}{r^2}}.$$

Пользовать этой оценкой и применяя при $v \geqslant \frac{\alpha}{4}$ тривильно оценку, получим

$$|R| \leqslant 3P^{1-\frac{\gamma}{r^2}} \sum_{0 \leqslant v < \frac{\alpha}{4}} \frac{1}{p^v} \sum_{z_1=1}^{p^{\alpha}-v} \frac{1}{z_1} + P \sum_{\frac{\alpha}{4} \leqslant v < \alpha} \frac{1}{p^v} \sum_{z_1=1}^{p^{\alpha}-v} \frac{1}{z_1} \leqslant$$

$$\leqslant (6P^{1-\frac{\gamma}{r^2}} + 2Pp^{-\frac{\alpha}{4}})(1 + \ln p^{\alpha}) = O(rP^{1-\frac{\gamma}{r^2}}\ln P).$$

Отсюда в силу (36) и (37) следует утверждение теоремы:

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{p^{\alpha}}\right) = \frac{1}{q^n} P + \left(\left\{\frac{tp^{\alpha}}{q^n}\right\} - \left\{\frac{(t+1)p^{\alpha}}{q^n}\right\}\right) \frac{P}{p^{\alpha}} + R =$$

$$= \frac{1}{q^n} P + O(rP^{1-\frac{\gamma}{r^2}}\ln P).$$

(Поступила в редакцию 26/V 1972 г)

Литература

1. Н. М. Коробов, Тригонометрические суммы с показательными функциями и распределение знаков периодических дробей, Матем. заметки, 8, № 5 (1970), 641—652.
2. Н. М. Коробов, Двойные тригонометрические sumмы и их приложения к оценке рациональных сумм, Матем. заметки, 6, № 1 (1969), 25—34.
3. К. Прахар, Распределение простых чисел, Москва, изд-во «Мир», 1967.

Технический редактор T. Ф. Дашкова

Сдано в набор 15/IX-1972 г. Подписано к печати 30/XI-1972 г. Тираж 1950 экз. Зак. 5205.
Формат бумаги 70×108¹/₁₆. Усл. печ. л. 11,9. Бумаг. л. 4¼. Уч.-изд. листов 10,0.
