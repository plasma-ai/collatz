УДК 511.13

# О распределении знаков в периодических дробях

## Н. М. Коробов (Москва)

Пусть  $\frac{a}{m}$  — несократимая правильная дробь и  $q \geqslant 2$  — произвольное целое, взаимно простое с m. Известно, что при записи числа  $\frac{a}{m}$  в системе счисления с основанием q возникает бесконечная чисто периодическая дробь

$$\frac{a}{m}=0, \, \gamma_1\gamma_2\ldots\gamma_x\ldots, \quad \gamma_{x+\tau}=\gamma_x \, (x\geqslant 1), \tag{1}$$

с периодом  $\tau$ , равным показателю, которому q принадлежит по модулю m.

Обозначим через 
$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right)$$
 число выполнений равенства  $\gamma_{x+1} \dots \gamma_{x+n} = \delta_1 \dots \delta_n \quad (x=0,1,\dots,P-1),$  (2)

где  $P \leqslant \tau$ ,  $n \geqslant 1$  и  $\delta_1 \dots \delta_n$  — произвольное фиксированное n-значное число в q-ичной системе счисления. Иначе говоря,  $N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right)$  — число появлений заданной группы из n знаков  $\delta_1 \dots \delta_n$  среди первых P групп

$$\gamma_1 \ldots \gamma_n, \gamma_2 \ldots \gamma_{n+1}, \ldots, \gamma_{P} \ldots \gamma_{P+n-1},$$

образованных соседними знаками дроби (1).

Пусть, далее,  $R_n$  — отклонение величины  $N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)$  от ее среднего значения:

$$N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+P_n.$$

Степень равномерности распределения знаков в периоде или части периода дроби будет, очевидно, характеризоваться оценкой величины  $R_n$ .

В моей работе [1] для случая n=1 и  $P=\tau$  были найдены условия, при которых справедлива нетривиальная оценка отклонения  $R_1$ , т. е. условия равномерности распределения отдельных знаков в полном периоде дроби (1).

В первом параграфе настоящей работы вопрос о равномерности распределения знаков в полном периоде дроби решается для произвольного  $n \ge 1$  и любого выбора групп знаков  $\delta_1 \dots \delta_n$ . При этом выясняется (теорема 1), что полученная оценка отклонения  $R_n$  не допускает дальнейшего улучшения. Эта оценка зависит от характера разложения знаменателя дроби на простые сомножители и при фиксированных простых может быть записана в виде

$$N_{\tau}\left(\delta_{1}\ldots\delta_{n};\frac{a}{m}\right)=\frac{1}{q^{n}}\tau+O(1).$$

Обозначим через  $T_P(h_1, h_2)$  число решений сравнения

$$aq^x \equiv y \pmod{m}, \quad 0 \leqslant x < P, \ h_1 < y \leqslant h_2.$$
 (3)

Доказательство теоремы 1 основывается на тождестве

$$N_P\left(\delta_1 \ldots \delta_n; \frac{a}{m}\right) = T_P(h_1, h_2),$$
 (4)

справедливом при специальном выборе целых  $h_1$  и  $h_2$ . Это тождество сводит вопрос о распределении знаков к вопросу о числе решений сравнения (3) и, тем самым, к вопросу об оценке тригонометрических сумм

$$S(P) = \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{m}} \qquad (P \leqslant \tau).$$
 (5)

В теореме 2 с помощью тождества (4) устанавливается связь между числом появлений заданной группы знаков в периодах двух дробей  $\frac{a}{m}$  и  $\frac{a'}{m'}$ , где m и m' имеют одинаковые простые делители и m' < m.

При определенных условиях для  $m \equiv m' \pmod{q^n}$  эта связь выражается равенством

$$N_{\tau}\left(\delta_{1}\ldots\delta_{\nu};\frac{a}{m}\right)-\frac{1}{q^{\nu}}\tau=N_{\tau'}\left(\delta_{1}\ldots\delta_{\nu};\frac{a'}{m'}\right)-\frac{1}{q^{\nu}}\tau',\tag{6}$$

где  $\tau$  и  $\tau'$  — периоды дробей,  $\nu$  — любое целое из интервала  $1 \leqslant \nu \leqslant n$  и  $\delta_1 \dots \delta_{\nu}$  — произвольное  $\nu$ -значное число. Если m возрастает, сохраняя неизменными свои простые делители, так что величина m' не меняется, то равенство (6) позволяет судить о распределении групп знаков в периодах дробей  $\frac{a}{m}$  по распределению таких же групп знаков в периоде фиксированной дроби  $\frac{a'}{m'}$  5

Во втором параграфе исследуется вопрос о распределении знаков в части периода дроби (1). В теореме 3 с помощью несложных оценок тригонометрических сумм вида (5) показано, что при любом  $\varepsilon > 0$  справедливо равенство

$$N_P\left((\delta_1\ldots\delta_n;\frac{a}{m})=\frac{1}{q^n}P+O(m^{\frac{1}{2}+\varepsilon}).\right)$$

Из этого равенства следует, что в достаточно большой части периода  $(m^{\frac{1}{2}+\epsilon} < P < \tau)$  произвольные n-значные числа  $\delta_1 \dots \delta_n$  распределены равномерно.

(3)

Вопрос о распределении знаков в малой части периода значительно труднее. В теореме 5 дано его решение для случая, когда знаменатель дроби равен степени простого числа. Оно основывается на полученной в теореме 4 оценке

$$\left|\sum_{x=0}^{P-1}e^{2\pi i\frac{aq^x}{m}}\right| < 3P^{1-\frac{\gamma}{r^2}} \quad (m=p^{\alpha}),$$

где  $\gamma>0$  — абсолютная константа и r определено условием  $P^r=m$ . Эта оценка нетривиальна при  $P>e^{-165\ln^2/s_\tau}$ , т. е. для всех P, начиная со значений, составляющих очень малую часть периода  $\tau$ . Примерно при такой же нижней границе для P нетривиальна и асимптотическая формула, полученная в теореме 5:

$$N_P\left(\delta_1\ldots\delta_n;\frac{a}{p^{\alpha}}\right)=\frac{1}{q^n}P+O(rP^{1-\frac{\gamma}{r^2}}\ln P).$$

§ 1. Распределение знаков в полном периоде

Пусть  $m=p_1^{\alpha_1}\dots p_s^{\alpha_s}$  — каноническое разложение m на простые сомножители,  $m_0=p_1\dots p_s$  и  $\tau_0$  — показатель, которому принадлежит q по модулю  $m_{0^{\bullet}}$  Определим величины  $\beta_1,\dots,\beta_s$  с помощью условий

$$q^{(\mu+1)\tau_0}-1=u_0p_1^{\beta_1}\ldots p_s^{\beta_s}, \quad (u_0,p_1\ldots p_s)=1,$$
 (7)

где  $\mu=1$ , если  $m\equiv 0$  (2),  $\tau_0\equiv 1$  (2) и  $q\equiv 3$  (4), и  $\mu=0$  в остальных случаях. Будем для определенности считать, что те из величин  $\alpha_v$ , для которых выполняется неравенство  $\alpha_v > \beta_v$ , стоят на первых r местах  $(0 \leqslant r \leqslant s)$ , так что  $\alpha_v > \beta_v$  при  $v \leqslant r$  и  $\alpha_v \leqslant \beta_v$  при v > r.

Выберем

$$m' = p_1^{\beta_1} \dots p_r^{\beta_r} p_{r+1}^{\alpha_{r+1}} \dots p_s^{\alpha_s}$$
 (8)

и обозначим через  $\tau$  и  $\tau'$  показатели, которым q принадлежит по модулям m и m' соответственно. Легко показать (см., например, [1], лемма 1), что справедливы равенства

$$q^{\tau} = 1 + um$$
,  $(u, p_1 \dots p_r) = 1$ , (9)   
 $\tau = \frac{m}{m'} \tau'$ ,  $\tau' = \begin{cases} 2 \tau_0, & \text{если } \mu = 1 \text{ и } m \equiv 0 \text{ (4)}, \\ \tau_0 & \text{в остальных случаях.} \end{cases}$ 

Пусть (a, m) = 1 и  $T_P(h_1, h_2)$  — число решений сравнения

$$aq^x \equiv y \pmod{m}, \quad 0 \leqslant x < P, \ h_1 < y \leqslant h_2.$$

Если  $h_2 = h_1$ , будем считать, что  $T_P(h_1, h_2) = 0$ . Отметим два свойства величин  $T_P(h_1, h_2)$ , справедливых при  $P = \tau$ .

1°. Если  $h_2 \equiv h_1 + h' \pmod{m'}$  и  $h' \geqslant 0$ , то выполняется равенство

$$T_{\tau}(h_1, h_2) = \frac{h_2 - h_1 - h'}{m} \tau + T_{\tau'}(h_1, h_1 + h'). \tag{10}$$

 $2^{\circ}$ . Ёсли  $h_1 \equiv h_1^{'} \pmod{m'}$ ,  $h_2 \equiv h_2^{'} \pmod{m'}$  и  $h_2^{'} \geqslant h_1^{'}$ , то выполняется равенство

 $T_{\tau}(h_1, h_2) = \frac{h_2 - h'_2 - (h_1 - h'_1)}{m} \tau + T_{\tau'}(h'_1, h'_2).$ 

Доказательство первого из этих свойств, основанное на возможности точного вычисления сумм  $S(\tau)$ , дано в лемме 2 работы [1]. Для доказательства второго свойства рассмотрим сравнения

$$aq^x \equiv y \pmod{m'}, \quad 0 \leqslant x < \tau', h_1 < y \leqslant h_1 + h,$$

$$aq^x \equiv y \pmod{m'}, \quad 0 \leqslant x < \tau', h_1' < y \leqslant h_1' + h,$$

где  $h \geqslant 0$  — произвольное целое число. Так как, по условию,  $h_1 \equiv h_1' \pmod{m'}$ , то эти сравнения имеют одинаковое число решений:

$$T_{\tau'}(h_1, h_1 + h) = T_{\tau'}(h'_1, h'_1 + h).$$

Отсюда, замечая, что  $h_2 \equiv h_1 + h_2' - h_1' \pmod{m'}$ , и пользуясь равенством (10), получаем утверждение  $2^\circ$ :

$$T_{\tau}(h_{1}, h_{2}) = \frac{h_{2} - h_{1} - (h_{2}' - h_{1}')}{m} \tau + T_{\tau'}(h_{1}, h_{1} + h_{2}' - h_{1}') =$$

$$= \frac{h_{2} - h_{2}' - (h_{1} - h_{1}')}{m} \tau + T_{\tau'}(h_{1}', h_{2}').$$

Теорема 1. Пусть (q, m) = 1 и  $\frac{a}{m} - n$  роизвольная несократимая правильная дробь. Тогда при любом  $n \geqslant 1$  и любом выборе знаков  $\delta_1...\delta_n$  справедливо равенство

$$N_{\tau}\left(\delta_{1}\ldots\delta_{n};\frac{a}{m}\right)=\frac{1}{q^{n}}\tau+R_{n},$$

где для отклонения  $R_n$  выполняется оценка

$$|R_n| \leqslant \left(1 - \frac{1}{a^n}\right) \tau'. \tag{11}$$

Доказательство. Определим величины  $t,\ h_1$  и  $h_2$  с помощью равенств

$$0, \delta_1 \ldots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[\frac{tm}{q^n}\right], \quad h_2 = \left[\frac{(t+1)m}{q^n}\right]$$

и обозначим через h' наименьший неогрицательный вычет разности  $h_2$ — $h_1$  по модулю m':

$$h_2 - h_1 \equiv h' \pmod{m'}, \quad 0 \leqslant h' < m'.$$

Легко показать, что тогда

$$\frac{h_2 - h_1 - h'}{m} \tau = \frac{\tau}{q^n} - \left\{ \frac{m}{m'q^n} \right\} \tau' + \begin{cases} \tau', \text{ если } h' = 0 \text{ и } \left\{ \frac{(t+1)\,m}{q^n} \right\} < \left\{ \frac{tm}{q^n} \right\}, \\ 0 \text{ в остальных случаях.} \end{cases}$$
(12)

Действительно,

$$h_2 - h_1 = \frac{m}{q^n} - \left\{ \frac{(t+1)m}{q^n} \right\} + \left\{ \frac{tm}{q^n} \right\}$$

и, следовательно,

$$\begin{split} &\frac{h_2-h_1-h'}{m'} = \left[\frac{m}{m'q^n}\right] - \left[\frac{m}{m'q^n} - \frac{h_2-h_1-h'}{m'}\right] = \\ &= \left[\frac{m}{m'q^n}\right] - \left[\frac{h'}{m'} + \frac{1}{m'}\left(\left\{\frac{(t+1)\,m}{q^n}\right\} - \left\{\frac{tm}{q^n}\right\}\right)\right]. \end{split}$$

Отсюда, пользуясь равенством  $\tau' = \frac{m'}{m}\tau$ , получаем

$$\frac{h_2 - h_1 - h'}{m} \tau = \left[\frac{m}{m'q^n}\right] \tau' - \left[\frac{h' + \left\{\frac{(t+1)m}{q^n}\right\} - \left\{\frac{tm}{q^n}\right\}}{m'}\right] \tau' =$$

$$= \frac{\tau}{q^n} - \left\{\frac{m}{m'q^n}\right\} \tau' - \left[\frac{h' + \left\{\frac{(t+1)m}{q^n}\right\} - \left\{\frac{tm}{q^n}\right\}}{m'}\right] \tau',$$

что совпадает с равенством (12).

Пусть х — любое решение уравнения

$$\gamma_{x+1} \ldots \gamma_{x+n} = \delta_1 \ldots \delta_n \quad (0 \leq x < P).$$
 (13)

Тогда, согласно (1), получим

$$\left\{\frac{aq^{x}}{m}\right\}=0,\,\gamma_{x+1}\ldots\gamma_{x+n}\gamma_{x+n+1}\ldots=0,\,\delta_{1}\ldots\delta_{n}+\frac{\theta(x)}{q^{n}}=\frac{t+\theta(x)}{q^{n}}\,,$$

где  $0 < \theta(x) < 1$ . Отсюда видно, что равенство (13) выполняется для тех и только тех x, для которых

$$\frac{t}{q^n} < \left\{ \frac{aq^x}{m} \right\} < \frac{t+1}{q^n}, \quad 0 \leqslant x < P,$$

или, что то же,

$$\frac{h_1}{m} < \left\{ \frac{aq^x}{m} \right\} \leqslant \frac{h_2}{m}, \quad 0 \leqslant x < P.$$

Но число решений этого неравенства равно числу решений сравнения  $aq^x \equiv y \pmod{m}, \quad 0 \leqslant x < P, \ h_1 < y \leqslant h_2,$ 

и, следовательно,

$$N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=T_P\left(h_1,h_2\right). \tag{14}$$

Отсюда, пользуясь свойством  $1^{\circ}$ , при  $P = \tau$  получим

$$N_{\tau}\left(\delta_{1}\ldots\delta_{n},\frac{a}{m}\right)=\frac{h_{2}-h_{1}-h'}{m}\,\tau+T_{\tau'}\left(h_{1},h_{1}+h'\right)=\frac{\tau}{q^{n}}+R_{n},$$

где в силу (12)

$$R = T_{\tau'}(h_1, h_1 + h') - \left\{\frac{m}{m'q^n}\right\} \tau' + \begin{cases} \tau', \text{ если } h' = 0 \text{ и } \left\{\frac{(t+1)\,m}{q^n}\right\} < \left\{\frac{tm}{q^n}\right\}, \\ 0 \text{ в остальных случаях.} \end{cases}$$
 (15)

Теперь, замечая, что

$$m' \mid m$$
,  $T_{\tau'}(h_1, h_1) = 0$  is  $0 \leqslant T_{\tau'}(h_1, h_1 + h') \leqslant \tau'$ ,

после очевидных выкладок получаем утверждение теоремы:

$$|R_n| \leqslant \left(1 - \frac{1}{q^n}\right) \tau'.$$

Легко видеть, что оценка (11) уже не допускает существенного усиления, так как она получена путем незначительного огрубления точного равенства (15). Заметим еще, что при  $\tau'=1$  из теоремы 1 следует оценка

$$\left| N_{\tau} \left( \delta_{1} \ldots \delta_{n}; \frac{a}{m} \right) - \frac{1}{q^{n}} \tau \right| < 1.$$

Так будет, например, при q=4 и  $m=3^{\alpha}$ . Вообще, для  $m=p_1^{\alpha_1}\dots p_s^{\alpha_s}$  при фиксированных  $p_{\nu}$  и растущих  $\alpha_{\nu}$  величина  $\tau'$  будет ограничена, и, следовательно, для любого n-значного числа  $\delta_1\dots \delta_n$  получим

$$N_{\tau}\left(\delta_{1}\ldots\delta_{n};\frac{a}{m}\right)=\frac{1}{a^{n}}\tau+O(1).$$

Пусть a' — наименьший неотрицательный вычет числа a по модулю m'. В следующей теореме устанавливается связь между числом появлений заданной группы знаков в периодах дробей

$$\frac{a}{m}=0, \, \gamma_1\gamma_2\ldots\gamma_x\ldots \quad (\gamma_{x+\tau}=\gamma_x)$$

И

$$\frac{a'}{m'}=0, \ \gamma_1'\gamma_2'\ldots\gamma_x'\ldots \ (\gamma_{x+\tau'}'=\gamma_x').$$

T е о р е м а 2. Если при некотором  $n \geqslant 1$  выполняется сравнение  $m \equiv m' \pmod{q^n}$ ,

то при любом v=1,2,...,n и любом выборе знаков  $\delta_1,...,\delta_v$  справедливо равенство

$$N_{\tau}\left(\delta_{1}\ldots\delta_{\nu};\frac{a}{m}\right)-\frac{\tau}{q^{\nu}}=N_{\tau'}\left(\delta_{1}\ldots\delta_{\nu};\frac{a'}{m'}\right)-\frac{\tau'}{q^{\nu}}$$

Доказательство. Определим целые  $t,\,h_1,\,h_1',\,h_2$  и  $h_2'$  с помощью равенств

$$0, \delta_1 \ldots \delta_v = \frac{t}{a^v}, \quad h_1 = \left[\frac{tm}{a^v}\right], \quad h_1' = \left[\frac{tm'}{a^v}\right],$$

$$h_2 = \left[ \frac{(t+1) m}{a^{\mathrm{V}}} \right], \quad h_2^{'} = \left[ \frac{(t+1) m^{'}}{a^{\mathrm{V}}} \right],$$

где v — любое целое из интервала  $1 \leqslant v \leqslant n$ .

Пользуясь сравнением  $m \equiv m' \pmod{q^{v}}$ , справедливым при  $1 \leqslant v \leqslant n$ , получим

$$h_1 - h'_1 = \frac{t(m-m')}{q^{\nu}} - \left\{\frac{tm}{q^{\nu}}\right\} + \left\{\frac{tm'}{q^{\nu}}\right\} = \frac{t(m-m')}{q^{\nu}}.$$
 (16)

Отсюда, так как (q, m) = 1 и  $m' \mid m$ , следует, что

$$h_1 \equiv h_1' \pmod{m'}$$
.

Аналогично получаем соотношения

$$h_2 - h_2' = \frac{(t+1)(m-m')}{q^{\nu}}, \quad h_2 \equiv h_2' \pmod{m'}.$$
 (17)

Теперь, пользуясь свойством 2°, получим

$$T_{\tau}(h_1, h_2) = \frac{h_2 - h_2' - (h_1 - h_1')}{m} \tau + T_{\tau'}(h_1', h_2').$$

Но, в силу (16) и (17),

$$\frac{h_2 - h_2' - (h_1 - h_1')}{m} \tau = \frac{m - m'}{q^{\nu} m} \tau = \frac{\tau - \tau'}{q^{\nu}}$$

и, следовательно,

$$T_{\tau}(h_1, h_2) - \frac{\tau}{q^{\nu}} = T_{\tau'}(h'_1, h'_2) - \frac{\tau'}{q^{\nu}}.$$

Отсюда, так как, согласно (14),

$$N_{\tau}\left(\delta_{1}\ldots\delta_{\tau};\frac{a}{m}\right)=T_{\tau}\left(h_{1},h_{2}\right)$$
 и  $N_{\tau'}\left(\delta_{1}\ldots\delta_{\tau};\frac{r_{a'}}{m'}\right)=T_{\tau'}\left(h_{1}',h_{2}'\right),$ 

следует утверждение теоремы:

$$N_{\tau}\left(\delta_{1}\ldots\delta_{v};\frac{a}{m}\right)-\frac{\tau}{q^{v}}=N_{\tau'}\left(\delta_{1}\ldots\delta_{v};\frac{a'}{m'}\right)-\frac{\tau'}{q^{v}}$$

Отметим особо случай q=2,  $m=p^{\alpha}$  и  $m'=p^{\beta}$ , где p>2 — простое число. Пусть  $k_0$  и k определены из условий

$$p-1=2^{k_0}u_0, \ 2 \nmid u_0; \ \alpha-\beta=2^ku, \ 2 \nmid u.$$

Тогда легко показать, что  $m \equiv m' \pmod{2^n}$ , где n определяется равенством

$$n = \begin{cases} k+2, & \text{если } k_0 = 1 \text{ и } k \geqslant 1, \\ k+k_0 & \text{в остальных случаях.} \end{cases}$$
 (18)

Если, в частности,  $\beta=1$ , то при  $\alpha>1$  и  $v\leqslant n$  число появлений любого **v**-значного числа в периоде двоичного разложения дроби  $\frac{1}{p^{\alpha}}$  будет на одну и ту же величину  $\left( \text{равную} \ \frac{\tau - \tau'}{2^{\mathsf{v}}} \right)$  больше, чем в периоде двоичного разложения дроби  $\frac{1}{p}$  .

Так, например, при m=27 получим m'=3,  $\tau=18$ ,  $\tau'=2$  и n=3. Следовательно, число появлений любой группы из одного, двух или трех

|                                       | γ το παιζα σπατεπία της (στ σν., ρα) |     |     |      |      |               |      |       |               |                                         |
|---------------------------------------|--------------------------------------|-----|-----|------|------|---------------|------|-------|---------------|-----------------------------------------|
| $\delta_1 \dots \delta_{\mathcal{V}}$ | $\frac{1}{p^{\alpha}}$               | 1/3 | 1 9 | 1 27 | 1 81 | <u>1</u><br>5 | 1 25 | 1 125 | $\frac{1}{7}$ | 1 49                                    |
|                                       | 0                                    | 1   | 3.  | 9    | 27   | 2             | 10   | 50    | 2             | 11                                      |
|                                       | 1                                    | 1   | 3   | 9    | 27   | 2             | 10   | 50    | 1             | 10                                      |
|                                       | 00                                   | 10  | 1 2 | 4    | 14   | 1             | 5    | 25    | 1             | 6                                       |
|                                       | 61                                   | 1   | 1   | 5    | 13   | 1             | 5    | 25    | 1             | 5                                       |
|                                       | 10                                   | 1   | 1   | 5    | 13   | 1             | 5    | 25    | 1             | 5                                       |
|                                       | 11                                   | 0   | 2   | 4    | 14   | 1             | 5    | 25    | 0             | 5                                       |
|                                       | 000                                  | 0   | 1   | 2    | 7    | 0             | 3    | 12    | 0             | 3                                       |
|                                       | 001                                  | 0   | 1   | 2    | 7    | 1             | 2    | 13    | 1             | 3                                       |
|                                       | 010                                  | 1   | 0   | 3    | 6    | 0             | 3    | 12    | 1             | 3                                       |
|                                       | 011                                  | 0   | 1   | 2    | 7    | 1             | 2    | 13    | 0             | 2                                       |
|                                       | 100                                  | 0   | 1   | 2    | 7    | 1             | 2    | 13    | 0             | 3                                       |
|                                       | 101                                  | 1   | 0   | 3    | 6    | 0             | 3    | 12    | 0             | $\begin{array}{c c} 2 \\ 2 \end{array}$ |
|                                       | <b>11</b> 0                          | 0   | 1   | 2    | 7    | 1             | 2    | 13    | 0             |                                         |
|                                       | 111                                  | 0   | 1   | 2    | 7    | 0             | 3    | 12    | 0             | 3                                       |

$$T$$
аблица значений  $N_{\tau}$   $\left(\delta_{1}...\delta_{\vec{\varphi}}; \, \frac{1}{\sigma^{\alpha}}\right)$ 

знаков в периоде дроби

$$\frac{1}{27} = 0$$
, (000010010111101101) 00 . . . . .

будет соответственно на 8, 4 и 2 больше числа появлений такой же группы знаков в периоде дроби

$$\frac{1}{3} = 0$$
, (01) 01 .... \*.

Аналогично, число появлений любой группы из одного или двух знаков в периоде дроби

$$\frac{1}{25}$$
 = 0, (00001010001111010111) 00 ....

<sup>\*</sup> Согласно (2) периоду дроби  $\frac{1}{3}$  принадлежат двузначные числа 01 и 10 и трех-значные числа 010 и 101.

соответственно на 8 и 4 больше числа появлений такой же группы знаков в периоде дроби

$$\frac{1}{5} = 0$$
, (0011) 00 ....

Для групп из трех знаков это свойство может не выполняться, так как n, определенное согласно (18), оказывается здесь равным 2. Из приведенной выше таблицы видно, что для трехзначных чисел это свойство действительно уже не выполняется.

### § 2. Распределение знаков в части периода

Пусть  $P < \tau$ , n > 1 и  $\delta_1 \dots \delta_n$ — произвольное n-значное число в системе счисления с основанием q > 2. Вопрос о распределении групп знаков в части периода дроби  $\frac{a}{m}$ ,  $\tau$ . е. вопрос о нахождении асимптотической формулы для величины  $N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right)$  решается по-разному в зависимости от того, будет

ли P больше или меньше  $m^{\frac{1}{2}+\varepsilon}$ , где  $\varepsilon$  — произвольное малое положительное число.

Распределение знаков в большой части периода (при  $P > m^{\frac{1}{2} + \varepsilon}$ ) исследуется сравнительно просто с помощью следующей леммы.

Лемма 2. Пусть  $m \geqslant 2$  — произвольное целое, m' определено согласно (8), (b,m)=d, (q,m)=1 и  $\tau$  — показатель, которому q принадлежит по модулю m. Тогда при  $P \leqslant \tau$  и  $d < \frac{m}{m'}$  выполняется оценка

$$\left|\sum_{x=0}^{P-1} e^{2\pi i \frac{bq^x}{m}}\right| < \sqrt{\frac{m}{d}} \left(1 + \ln \frac{m}{d}\right). \tag{19}$$

Доказательство. Рассмотрим сумму

$$\sigma(a) = \sum_{x=0}^{\tau-1} e^{2\pi i \left(\frac{aq^x}{m} + \frac{cx}{\tau}\right)},$$

где (a, m) = 1 и c — произвольное целое число. Так как, очевидно,

$$\left\{\frac{aq^{x+\tau}}{m} + \frac{c(x+\tau)}{\tau}\right\} = \left\{\frac{aq^x}{m} + \frac{cx}{\tau}\right\},\,$$

то для любого целого у получим

$$\sigma(a) = \sum_{x=0}^{\tau-1} e^{2\pi i \left[\frac{aq^{x+y}}{m} + \frac{c(x+y)}{\tau}\right]},$$

и, следовательно,

$$|\sigma(a)| = \left|\sum_{x=0}^{\tau-1} e^{2\pi i \left(\frac{aq^yq^x}{m} + \frac{cx}{\tau}\right)}\right|.$$

Но тогда

$$\tau \mid \sigma(a) \mid^{2} = \sum_{y=1}^{\tau} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{aq^{y} q^{x}}{m} + \frac{cx}{\tau} \right)} \right|^{2} \leqslant \sum_{y=1}^{m} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{yq^{x}}{m} + \frac{cx}{\tau} \right)} \right|^{2} = m\tau,$$
$$|\sigma(a)| \leqslant \sqrt{m}.$$

При (b, m) = 1 утверждение леммы получается отсюда с помощью обычного сведения оценки неполной суммы (19) к оценке полной суммы (5):

$$\sum_{x=0}^{P-1} e^{2\pi i \frac{bq^{x}}{m}} = \frac{1}{\tau} \sum_{c=1}^{\tau} \sum_{y=0}^{P-1} e^{-2\pi i \frac{cy}{\tau} \sum_{x=0}^{\tau-1}} e^{2\pi i \frac{bq^{x}}{m} + \frac{cx}{\tau}},$$

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{bq^{x}}{m}} \right| \leq \max_{1 \leq c \leq \tau} \left| \sum_{x=0}^{\tau-1} e^{2\pi i \left( \frac{bq^{x}}{m} + \frac{cx}{\tau} \right)} \right| (1 + \ln \tau) \leq \sqrt{m} (1 + \ln m). \quad (20)$$

Рассмотрим случай (b,m)=d, где  $1\leqslant d<\frac{m}{m'}$ . Пусть  $m=p_1^{\alpha_1}\dots p_s^{\alpha_s}$  — каноническое разложение m на простые сомножители и  $d=p_1^{k_1}\dots p_s^{k_s}$   $(0\leqslant k_v\leqslant \alpha_v,\ 1\leqslant v\leqslant s)$ . Так как  $d<\frac{m}{m'}$  и, согласно  $(8),\frac{m}{m'}=p_1^{\alpha_1-\beta_1}\dots p_r^{\alpha_r-\beta_r},$  то  $d\not\equiv 0\ (\text{mod }p_1^{\alpha_1-\beta_1}\dots p_r^{\alpha_r-\beta_r})$ . Следовательно, хотя бы для одного  $v\ (1\leqslant v\leqslant r)$  выполняется оценка  $k_v<\alpha_v-\beta_v$ . Но, как показано в [1] (теорема 2), в этом случае справедливо равенство

$$\sum_{r=0}^{\tau-1} e^{2\pi i \frac{bq^x}{m}} = 0.$$

Пусть  $\tau_d$  — показатель, которому q принадлежит по модулю  $\frac{m}{d}$ . Тогда, очевидно,

$$\sum_{x=0}^{\tau_d-1} e^{2\pi i \frac{bq^x}{m}} = \frac{\tau_d}{\tau} \sum_{x=0}^{\tau-1} e^{2\pi i \frac{bq^x}{m}} = 0.$$
 (21)

Определим  $P_d$  условиями

$$P \equiv P_d \pmod{\tau_d}, \quad 1 \leqslant P_d \leqslant \tau_d.$$

Тогда, пользуясь равенством (21) и применяя оценку (20), получим утверждение леммы:

$$\left|\sum_{x=0}^{P-1} e^{2\pi i \frac{bq^x}{m}}\right| = \left|\sum_{x=0}^{P_d-1} e^{2\pi i \frac{bq^x}{m}}\right| \leqslant \sqrt{\frac{m}{d}} \left(1 + \ln \frac{m}{d}\right).$$

Теорема 3. Пусть  $m=p_1^{\alpha_1}\dots p_s^{\alpha_s}, \, \alpha_v\geqslant 2 \ (v=1,\,2,\,\dots,\,s)$  и  $P\leqslant \tau$ . Тогда для всякого  $n\geqslant 1$  и всякого n-значного числа  $\delta_1\dots\delta_n$  при любом  $\varepsilon>0$  справедливо равенство

$$N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+O\left(m^{\frac{1}{2}+\epsilon}\right),$$

где константа в знаке 0 зависит только от є.

Доказательство. Пусть целые  $t,\ h_1$  и  $h_2$  определены с помощью равенств

$$0, \delta_1 \dots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[\frac{tm}{q^n}\right], \quad h_2 = \left[\frac{(t+1)m}{q^n}\right]$$
 (22)

и  $T_P(h_1, h_2)$  — число решений сравнения

$$aq^x \equiv y \pmod{m}, \quad 0 \leqslant x < P, \ h_1 < y \leqslant h_2.$$

Так как, согласно (14),

$$N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=T_P(h_1,h_2),$$

то, очевидно,

$$N_P\left(\delta_1 \dots \delta_n; \frac{a}{m}\right) = \frac{1}{m} \sum_{x=0}^{P-1} \sum_{y=h_1+1}^{h_2} \sum_{z=0}^{m-1} e^{2\pi i (\frac{aq^x - y)z}{m}} = \frac{h_2 - h_1}{m} P + R, \qquad (23)$$

где

$$|R| \leqslant \frac{1}{m} \sum_{z=1}^{m-1} \left| \sum_{y=h_1+1}^{h_2} e^{-2\pi i \frac{yz}{m}} \right| \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{azq^x}{m}} \right| \leqslant$$

$$\leqslant \sum_{z=1}^{m-1} \frac{1}{z} \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{azq^x}{m}} \right| = \sum_{d \mid m} \sum_{\substack{(z,m) = d \ z < m}} \frac{1}{z} \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{azq^x}{m}} \right|.$$
(24)

Но из (19) следует, что при  $d < \frac{m}{m'}$ 

$$\left|\sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{m}}\right| < \sqrt{m} (1 + \ln m).$$

Пользуясь этой оценкой и применяя при  $d\geqslant \frac{m}{m'}$  тривиальную оценку, получим

$$|R| \leq \sqrt{m} (1 + \ln m) \sum_{\substack{d \mid m \\ m'd < m}} \sum_{\substack{(z,m) = d \\ 1 \leq z < m}} \frac{1}{z} + P \sum_{\substack{d \mid m \\ m'd \geqslant m}} \sum_{\substack{(z,m) = d \\ 1 \leq z < m}} \frac{1}{z} \leq$$

$$\leq \sqrt{m} (1 + \ln m)^{2} + \tau \sum_{\substack{d \mid m \\ m'd \geqslant m}} \frac{1}{d} \sum_{1 \leq z_{1} \leq \frac{m}{d}} \frac{1}{z_{1}}.$$

Так как число делителей m не превосходит  $C\left(\varepsilon\right)m^{\varepsilon/2}$ , то отсюда следует, что

$$|R| \le \sqrt{m} (1 + \ln m)^2 + C(\varepsilon) \tau \frac{m'}{m} (1 + \ln m) m^{\varepsilon/2}.$$
 (25)

Но, по условию,  $\alpha_v \geqslant 2$  (v = 1, 2, ..., s) и, следовательно,

$$\tau \frac{m'}{m} = \tau' < p_1 \dots p_s \leqslant \sqrt{m}.$$

Подставляя эту оценку в (25), получаем

$$|R| \leq \sqrt{m} (\Gamma + \ln m)^2 + C(\varepsilon) m^{\frac{1}{2} + \frac{\varepsilon}{2}} (1 + \ln m) = O(m^{\frac{1}{2} + \varepsilon}).$$

Отсюда в силу (23) и (22) следует утверждение теоремы:

$$N_P\left(\delta_1\ldots\delta_n;\frac{a}{m}\right)=\frac{1}{q^n}P+\left(\left\{\frac{tm}{q^n}\right\}-\left\{\frac{(t+1)\,m}{q^n}\right\}\right)\frac{P}{m}+R=\frac{1}{q^n}\,P+O\left(m^{\frac{1}{2}+\varepsilon}\right).$$

Ясно, что равномерность распределения знаков следует из этой асимптотической формулы лишь в том случае, когда рассматривается достаточно большая часть периода и когда сам период дроби  $\frac{a}{m}$  доста-

точно велик:  $m^{\frac{1}{2}+\epsilon} < P < \tau$ . Легко показать, что нужная величина периода будет обеспечена, если потребовать, например, чтобы выполнялись неравенства  $\alpha_v > 2\beta_v$  (v = 1, 2, ..., s).

Действительно, пусть  $\alpha = \max \alpha_v$ . Тогда

$$p_1 \dots p_s \geqslant (p_1^{\alpha_1} \dots p_s^{\alpha_s})^{\frac{1}{\alpha}} = m^{\frac{1}{\alpha}},$$

$$p_1^{\alpha_1 - \beta_1} \dots p_s^{\alpha_s - \beta_s} \geqslant p_1^{\frac{\alpha_1 + 1}{2}} \dots p_s^{\frac{\alpha_s + 1}{2}} \geqslant m^{\frac{1}{2} + \frac{1}{2\alpha}},$$

и, следовательно,

$$\tau = \tau' \frac{m}{m'} \geqslant p_1^{\alpha_1 - \beta_1} \dots p_s^{\alpha_s - \beta_s} \geqslant m^{\frac{1}{2} + \frac{1}{2\alpha}}.$$

Перейдем теперь к вопросу о распределении знаков в малой части периода. Этот вопрос труднее предыдущего, и для его решения приходится привлекать значительно более сложные методы оценки соответствующих тригонометрических сумм.

Пусть  $n \ge 2$ ,  $f(x, y) = \alpha_1 xy + ... + \alpha_n x^n y^n$  и при v = 1, 2, ..., n выполняются равенства

$$a_{\mathbf{v}} = \frac{a_{\mathbf{v}}}{q_{\mathbf{v}}} + \frac{\theta_{\mathbf{v}}}{q_{\mathbf{v}}^2}, \quad (a_{\mathbf{v}}, q_{\mathbf{v}}) = 1, \ |\theta_{\mathbf{v}}| \leq 1.$$

Обозначим через S двойную тригонометрическую сумму:

$$S = \sum_{x,y=1}^{P} e^{2\pi i f(x,y)}.$$
 (26)

Для оценки неполных сумм с показательными функциями будет нужна следующая лемма, представляющая собой следствие теоремы 1 изработы [2].

Лемма 3. Для двойной тригонометрической суммы (26) при любом натуральном к выполняется оценка

$$|S|^{2k^2} \leq (8k \sqrt{\ln 3Q})^n P^{2k(2k-1)} N_{k,n}(P) W,$$

где  $Q = \max_{1 \leqslant v \leqslant n} q_v$ , W определено равенством

$$W = \prod_{v=1}^{n} \min \left( P^{v}, \frac{P}{\sqrt{q_{v}}} + \sqrt{q_{v}} \right)$$

 $u N_{k, n}(P)$  — число решений системы уравнений

$$x_1^{\vee} + \ldots + x_k^{\vee} = y_1^{\vee} + \ldots + y_k^{\vee} \quad (1 \leq \vee \leq n, 1 \leq x_i, y_i \leq P).$$

Доказательство. Согласно следствию теоремы 1 из [2] для двойной суммы

$$S(P_1, P_2) = \sum_{x=1}^{P_1} \sum_{y=1}^{P_2} e^{\pi i f(x,y)}$$

при любых натуральных  $k_1$  и  $k_2$  справедлива оценка

$$\mid S\left(P_{1},P_{2}\right)\mid ^{4k_{1}k_{2}}\leqslant\left(32\ k_{1}k_{2}\right)^{n}P_{1}^{2k_{1}(2k_{2}-1)}P_{2}^{2k_{2}(2k_{1}-1)}N_{k_{1},n}\left(P_{1}\right)N_{k_{2},n}\left(P_{2}\right)W_{1},$$

где

$$W_1 = \prod_{v=1}^n \min \left[ P_1^v P_2^v, \left( \frac{P_1^v}{q^v} + 1 \right) \left( P_2^v + q_v \ln q_v \right) \right].$$

Выберем здесь  $P_1 = P_2 = P$  и  $k_1 = k_2 = k$ . Тогда получим

$$|S|^{4k^2} \leq (8k)^{2n} P^{4k(2k-1)} N_{k,n}^2(P) W_1,$$

где

$$W_1 \le (\ln 3Q)^n \prod_{v=1}^n \min \left[ P^{2v}, \left( \frac{P^v}{q^v} + 1 \right)^2 q_v \right] \le (\ln 3Q)^n W^2.$$

Отсюда после очевидных преобразований следует утверждение леммы:

$$|S|^{2k^2} \leqslant (8k)^n P^{2k(2k-1)} N_{k,n}(P) \sqrt{W_1} \leqslant (8k \sqrt{\ln 3Q})^n P^{2k(2k-1)} N_{k,n}(P) W.$$

Всюду далее будем предполагать, что p — простое,  $m = p^{\alpha}$  и величины  $\beta$ ,  $\tau$  и  $\tau'$  выбраны согласно равенствам (7) и (9).

Теорема 4. Пусть (q, p) = 1, (a, p) = 1,  $\alpha > 12\beta$ ,  $\gamma = \frac{1}{3 \cdot 10^6} u \ r$  onpermum  $P_{\alpha}^r = q_{\alpha} F_{\alpha} = 1.5 < \pi < \frac{\alpha}{3}$ 

делено равенством  $P^r=p^{\alpha}$ . Если 1,5<  $r<\frac{\alpha}{8\beta}$ , то справедлива оценка

$$\left|\sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{p^\alpha}}\right| < 3P^{1-\frac{\gamma}{r^2}}.$$

Доказательство. Так как при  $P \leqslant e^{2^{s_35}r^2}$  утверждение теоремы тривиально, то будем предполагать, что  $P > e^{2^{s_35}r^2}$ . Определим целые s и n с помощью условий

$$\frac{\alpha}{4r} - 1 < s \leqslant \frac{\alpha}{4r}, \quad \frac{\alpha}{s} - 1 \leqslant n < \frac{\alpha}{s}.$$

Легко проверить, что тогда будут выполняться оценки

$$n > 5$$
,  $s > \beta$ ,  $p^s \le p^{\frac{1}{4}}$ ,  $(8r)^3 s > n^2 \alpha$ ,  $p^s > n^{3^5 n}$ ,  $n < s(p-1)$ . (27)

Действительно,

$$n \geqslant \frac{\alpha}{-1} - 1 \geqslant 4r - 1 > 5, \ \, s > \frac{\alpha}{4r} - 1 > 2\beta - 1 \geqslant \beta, \ \, p^{s} \leqslant p^{\frac{\alpha}{4r}} = p^{\frac{1}{4}}, \\
 (8r)^{3} s \geqslant \left[\frac{4r(s+1)}{\alpha}\right]^{3} \left(\frac{\alpha}{s}\right)^{2} \alpha > n^{2}\alpha, \ \, p^{s} = p^{\frac{rs}{\alpha}} > e^{\frac{3^{s}}{\alpha}} > e^{\frac{3^{s}}{\alpha}} > e^{3^{s}n^{2}} > n^{3^{s}n}, \\
 n < 3^{5} n \ln n < s \ln p < s(p-1).$$

 $^{\circ}$ Определим целые  $a_1,...,a_n$  с помощью равенства

$$n! (C_x^1 u p^s + \ldots + C_x^n u^n p^{sn}) = a_1 p^s x + \ldots + a_n p^{sn} x^n$$
 (28)

н покажем, что при (u, p) = 1 среди величин  $a_v$  нет кратных  $p^s$ . Действительно, сравнивая коэффициенты при  $x^v$ , получим

$$a_{\nu}p^{s\nu} \equiv \frac{n!}{\nu!} u^s p^{s\nu} \pmod{p^{s(\nu+1)}}, \quad a_{\nu} \equiv \frac{n!}{\nu!} u^s \pmod{p^s}.$$

Пусть  $p^{\omega_{\nu}}$  — наивысшая степень p, делящая  $\frac{n!}{\nu!}$ . Тогда, так как n < s(p-1), получим

$$\omega_{\mathbf{v}} \leqslant \left[\frac{n}{p}\right] + \left[\frac{n}{p^2}\right] + \ldots < \frac{n}{p-1} < s,$$

и, следовательно,

$$(a_{\nu}, p^{s}) = p^{\omega_{\nu}}, \quad 0 \leqslant \omega_{\nu} \leqslant s, \ \omega_{n} = 0.$$
 (29)

Обозначим через  $\tau_s$  показатель, которому q принадлежит по модулю  $p^s$ . Так как  $s > \beta$ , то, согласно (9),

$$q^{\tau_s} = 1 + up^s, \quad (u, p) = 1, \ \tau_s = \tau' p^{s-\beta} < p^s.$$
 (30)

Но тогда, замечая, что  $s(n+1)\!\geqslant\! \alpha$ , при любом целом  $x\!\geqslant\! 0$  получим

$$q^{\tau_s x} = (1 + up^s)^x = 1 + C_x^1 up^s + C_x^2 u^2 p^{2s} + \dots,$$
  
 $q^{\tau_s x} - 1 \equiv C_x^1 up^s + \dots + C_x^n u^n p^{sn} \pmod{p^{\alpha}}.$ 

Отсюда в силу (28), (30) и (27) следует, что

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^{x}}{p^{\alpha}}} \right| \leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^{s}} e^{2\pi i \frac{aq^{x} q^{\tau_{s}yz}}{p^{\alpha}}} \right| + \tau_{s} p^{2s} \leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^{s}} e^{2\pi i \frac{aq^{x} (C_{yz}^{1} u p^{s} + ... + C_{yz}^{n} u^{n} p^{sn})}{p^{\alpha}}} \right| + p^{3s} \leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^{s}} e^{2\pi i \frac{aq^{x} (a_{1} p^{s} yz + ... + a_{n} p^{sn} y^{n} z^{n})}{n! p^{\alpha}}} \right| + p^{3s} \leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^{s}} e^{2\pi i \frac{aq^{x} (a_{1} p^{s} yz + ... + a_{n} p^{sn} y^{n} z^{n})}{n! p^{\alpha}}} \right| + P$$

Теперь, пользуясь соотношением (29), получим

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{p^\alpha}} \right| \leq \frac{1}{p^{2s}} \sum_{x=0}^{P-1} \left| \sum_{y,z=1}^{p^s} e^{2\pi i f_x(y,z)} \right| + P^{\frac{3}{4}}.$$
 (31)

гле

$$f_{x}(y,z) = \frac{aq^{x}(a_{1}p^{s}yz + \dots + a_{n}p^{sn}y^{n}z^{n})}{n! p^{\alpha}} = \frac{b_{1}}{q_{1}}yz + \dots + \frac{b_{n}}{q_{n}}y^{n}z^{n},$$

$$p^{\alpha-\nu s-\omega_{\nu}} \leqslant q_{\nu} \leqslant n! p^{\alpha-\nu s-\omega_{\nu}}, \quad (b_{\nu}, q_{\nu}) = 1 \quad (\nu = 1, 2, \dots, n).$$
(32)

Для оценки двойной суммы, стоящей в правой части неравенства (31), воспользуемся леммой 3:

$$\left| \sum_{y,z=1}^{p^{s}} e^{2\pi i f_{X}(y,z)} \right|^{2k^{2}} \leq \left( 8k \sqrt{\ln(n! p^{\alpha})} \right)^{n} p^{2sk(2k-1)} N_{k,n}(p^{s}) W,$$

$$[W = \prod_{k=1}^{n} \min\left( p^{vs}, \frac{p^{vs}}{\sqrt{q_{v}}} + \sqrt{q_{v}} \right). \tag{33}$$

Так как  $sn < \alpha \leqslant s \, (n+1)$ , то, согласно (29), при  $v \geqslant \frac{n+1}{2}$  выполняются оценки

$$q_{\nu} \leq n! \ p^{\alpha-\nu s} \leq n! \ p^{\nu s}, \quad q_{\nu} \geqslant p^{\alpha-\nu s-\omega_{\nu}} \geqslant \max(1, p^{(n-\nu-1)s}),$$

и, следовательно,

$$W \leqslant (2n!)^{n} \prod_{1 \leqslant v \leqslant \frac{n}{2}} p^{vs} \prod_{\frac{n}{2} < v \leqslant n} \frac{p^{vs}}{\sqrt{q_{v}}} \leqslant$$

$$\leqslant (2n!)^{n} p^{s} \prod_{\frac{n}{2} < v < n} p^{-s} \prod_{\frac{n-v-1}{2}} \leqslant 2n^{n^{2}} p^{s} \prod_{\frac{n}{2} - s} \frac{(n-2)(n-4)}{8}.$$
(34)

Но, как показано в [3] (стр. 491), из теоремы Виноградова о среднем следует, что при  $n>5,\,k=5n^2$  и  $P_1>n^{3^5n}$  справедлива оценка

$$N_{k,n}(P_1) \leqslant (10n^2)^{10n^2} 3^{50.1^3} P_1^{2k - \frac{n(n+1)}{2} + \frac{n^2}{64}}$$

Так как, согласно (27), n>5 и  $p^{\rm s}>n^{{\rm s}^{\rm s}n}$ , то отсюда при  $k=5n^{\rm 2}$  и  $P_1=p^{\rm s}$  следует, что

$$N_{k,n}(p^s) \leqslant 3^{59n^3} p^{2sk-s\frac{n(n+1)}{2} + \frac{sn^2}{64}}.$$
 (35)

Теперь, пользуясь неравенством

$$(8k\sqrt{\ln n!\ p^{\alpha}})^{n} < (40n^{2})^{n} (\ln p^{2} s^{n})^{\frac{n}{2}} < n^{n^{2}} p^{\frac{sn^{2}}{360}},$$

из (33), (34) и (35) получим

$$\left| \sum_{y,z=1}^{p^{s}} e^{2\pi i f_{x}(y,z)} \right|^{2k^{2}} \leq 2n^{2n^{2}} \cdot 3^{59n^{3}} p^{4sk^{2} + \frac{sn^{2}}{64} + \frac{sn^{2}}{360} - s \frac{(n-2)(n-4)}{8}},$$

$$\left| \sum_{y,z=1}^{p^{s}} e^{2\pi i f_{x}(y,z)} \right| \leq 3^{\frac{30n^{3}}{k^{2}}} p^{2s - \frac{sn^{2}}{214k^{2}}} < 2p^{2s - \frac{s}{5350n^{2}}}.$$

Наконец, так как  $(sr)^3s > n^2\alpha$ , то

$$p^{\frac{\mathbf{s}}{n^2}} = P^{\frac{r\mathbf{s}}{\alpha n^2}} > P^{\frac{\mathbf{1}}{512r^2}},$$

и из (31) получаем утверждение теоремы:

$$\left| \sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{p^a}} \right| \leq 2Pp^{-\frac{s}{5350n^2}} + P^{\frac{3}{4}} < 3P^{1-\frac{1}{3 \cdot 10^4 r^2}}.$$

Заметим, не останавливаясь на этом подробнее, что при достаточно большом  $\alpha$  полученная оценка, дополненная оценкой из леммы 2, будег нетривиальна для всех P, начиная со значений, составляющих очень малую часть периода  $\tau$ . В частности, для любого фиксированного  $\varepsilon \in (0, 1)$  можно указать такие константы  $\gamma_1 > 0$  и  $\alpha_c = \alpha_0(\beta, \varepsilon)$ , что при  $\alpha > \alpha_0$  для всякого  $P > \tau^\varepsilon$  будет справедлива оценка

$$\left|\sum_{x=0}^{P-1} e^{2\pi i \frac{aq^x}{p^a}}\right| < 3P^{1-\gamma_1 \varepsilon^2}.$$

.Легко также проверить, что наименьшие значения P, начиная с которых оценка теоремы 4 может быть нетривиальной, имеют порядок  $e^{M \ln^{\frac{2}{3}} r}$ , где  $M \leqslant 165$  — некоторая абсолютная константа.

Теорема 5. Пусть (a, p) = 1, (q, p) = 1,  $\alpha > 16\beta$ ,  $\gamma = \frac{1}{3 \cdot 10^6}$  и r определено условием  $P^r = p^\alpha$ . Если  $2 < r < \frac{\alpha}{8\beta}$ , то для всякого n > 1 и любого n-значного числа  $\delta_1 \ldots \delta_n$  справедливо равенство

$$N_P\left(\delta_1 \ldots \delta_n; \frac{a}{p^{\alpha}}\right) = \frac{1}{q^n} P + O(rP^{1-\frac{\gamma}{r^2}} \ln P).$$

 $\mathcal{A}$  оказательство. Как и при доказательстве теоремы 3, определим целые t,  $h_1$  и  $h_2$  с помощью равенств

$$0, \delta_1 \ldots \delta_n = \frac{t}{q^n}, \quad h_1 = \left[\frac{tp^{\alpha}}{q^n}\right], \quad h_2 = \left[\frac{(t+1)p^{\alpha}}{q^n}\right]. \tag{36}$$

Тогда, полагая в (23)  $m = p^{\alpha}$ , получим

$$N_P\left(\delta_1 \ldots \delta_n; \frac{a}{p^{\alpha}}\right) = \frac{h_2 - h_1}{p^{\alpha}} P + R,$$
 (37)

где, согласно (24), для R выполняется оценка

$$|R| \leqslant \sum_{z=1}^{p^{\alpha}-1} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{p^{\alpha}}} \right| = \sum_{v=0}^{\alpha-1} \sum_{\substack{(z,p^{\alpha})=p^v \\ 1 \le z \le p^{\alpha}}} \frac{1}{z} \left| \sum_{x=0}^{P-1} e^{2\pi i \frac{azq^x}{p^{\alpha}}} \right|.$$

Отсюда, полагая  $z = p^{\nu}z_1$ , получим

$$|R| \leqslant \sum_{v=0}^{\alpha-1} \frac{1}{p^v} \sum_{\substack{(z_1,p)=1\\1\leqslant z_1\leqslant p\alpha-v}} \frac{1}{z_1} \left| \sum_{x=0}^{p-1} e^{2\pi i \frac{az_1q^x}{p\alpha-v}} \right|.$$

Так как, по условию,  $P^r=p^{\alpha}$  и  $2 < r < \frac{\alpha}{8\beta}$ , то, выбирая  $r_{\gamma}=r\frac{\alpha-\nu}{\alpha}$ , при

 $v < \frac{\alpha}{4}$  получим

$$P^{r_{v}} = p^{\alpha-v}, \qquad 1,5 < r_{v} < \frac{\alpha-v}{8\beta},$$

и, следовательно, в силу теоремы 4

$$\left|\sum_{r=0}^{P-1} e^{2\pi i \frac{az_1 q^x}{p^{\alpha-v}}}\right| < 3P^{1-\frac{\gamma}{r_v^2}} < 3P^{1-\frac{\gamma}{r^2}}.$$

Пользуясь этой оценкой и применяя при  $v \geqslant \frac{\alpha}{4}$  тривиальную оценку, получим

$$|R| \leqslant 3P^{1-\frac{\gamma}{r^2}} \sum_{0 \leqslant v \leqslant \frac{\alpha}{4}} \frac{1}{p^v} \sum_{z_1=1}^{p^{\alpha-v}} \frac{1}{z_1} + P \sum_{\frac{\alpha}{4} \leqslant v \leqslant \alpha} \frac{1}{p^v} \sum_{z_1=1}^{p^{\alpha-v}} \frac{1}{z_1} \leqslant$$

$$\leqslant (6P^{1-\frac{\gamma}{r^2}} + 2Pp^{-\frac{\alpha}{4}}) (1 + \ln p^{\alpha}) = O(rP^{1-\frac{\gamma}{r^2}} \ln P).$$

Отсюда в силу (36) и (37) следует утверждение теоремы:

$$N_{P}\left(\delta_{1} \ldots \delta_{n}; \frac{a}{p^{\alpha}}\right) = \frac{1}{q^{n}}P + \left(\left\{\frac{tp^{\alpha}}{q^{n}}\right\} - \left\{\frac{(t+1)p^{\alpha}}{q^{n}}\right\}\right)\frac{P}{p^{\alpha}} + R =$$

$$= \frac{1}{q^{n}}P + O\left(rP^{1-\frac{\gamma}{r^{2}}}\ln P\right).$$

(Поступила в редакцию 26/V 1972 г)

#### Литература

- 1. Н. М. Қоробов, Тригонометрические суммы с показательными функциями и распределение знаков периодических дробей, Матем. заметки, 8, № 5 (1970), 641—652.
- 2. Н. М. Коробов, Двойные тригонометрические суммы и их приложения к оценкерациональных сумм, Матем. заметки, 6, № 1 (1969), 25—34.
- 3. К. Прахар, Распределение простых чисел, Москва, изд-во «Мир», 1967.

#### Технический редактор Т. Ф. Дашкова