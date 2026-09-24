УДК 511.34

# О распределении элементов подгрупп в арифметических прогрессиях по простому модулю

# M. 3. Гараев<sup>а</sup>

Поступило 26 декабря 2017 г.

Пусть  $\mathbb{F}_p$  — поле классов вычетов по модулю большого простого числа p. В работе доказано, что если  $\mathcal{G}$  — подгруппа мультипликативной группы  $\mathbb{F}_p^*$  и  $\mathcal{I} \subset \mathbb{F}_p$  — арифметическая прогрессия, то  $|\mathcal{G} \cap \mathcal{I}| = (1+o(1))|\mathcal{G}||\mathcal{I}|/p+R$ , где  $|R| < (|\mathcal{I}|^{1/2}+|\mathcal{G}|^{1/2}+|\mathcal{I}|^{1/2}|\mathcal{G}|^{3/8}p^{-1/8})p^{o(1)}$ . С помощью этой оценки показано, что число решений сравнения  $x^n \equiv \lambda \pmod{p}, x \in \mathbb{N}, L < x < L+p/n$ , не превосходит величины  $p^{1/3-1/390+o(1)}$  равномерно по натуральным числам  $n, \lambda$  и L. Доказательства основаны на результатах и технике работ Силлеруело и автора (2014), Мерфи, Руднева, Шкредова и Штейникова (2017) и Бургейна, Конягина, Шпарлинского и автора (2013).

**DOI:** 10.1134/S0371968518040064

#### 1. ВВЕДЕНИЕ

Пусть  $\mathbb{F}_p$  — поле классов вычетов по модулю большого простого числа p. Элементы поля  $\mathbb{F}_p$  часто будем отождествлять с их конкретными представителями из множества  $\{0,1,\ldots,p-1\}$ .

Задача о распределении подгрупп мультипликативной группы  $\mathbb{F}_p^*$  имеет долгую историю с многочисленными результатами и применениями в теории чисел. Пусть  $\mathcal{G}$  — подгруппа поля  $\mathbb{F}_p^*$ , и пусть

$$\mathcal{I} = \{L+1, \dots, L+N\} \pmod{p}$$

— интервал, состоящий из  $N = |\mathcal{I}| < p$  элементов. Пусть также  $x_0 \in \mathbb{F}_p^*$ . Нас интересуют асимптотическое поведение и верхняя оценка мощности множества  $x_0 \mathcal{G} \cap \mathcal{I}$ , т.е. количество элементов множества  $x_0 \mathcal{G}$ , которые попадают в интервал  $\mathcal{I}$ .

Хорошо известно, что нетривиальные оценки экспоненциальных сумм с подмножеством поля  $\mathbb{F}_p$  дают определенную информацию о распределении этого подмножества в интервалах. Например, предположим, что имеется оценка вида

$$\max_{a \in \mathbb{F}_p^*} \left| \sum_{h \in \mathcal{G}} e^{2\pi i a h/p} \right| \le \Delta. \tag{1}$$

Тогда, следуя стандартной процедуре, будем иметь

$$|x_0 \mathcal{G} \cap \mathcal{I}| = \frac{1}{p} \sum_{q=0}^p \sum_{u \in r_0 \mathcal{G}} \sum_{x \in \mathcal{I}} e^{2\pi i a(u-x)/p}.$$

Выделяя величину, соответствующую a = 0, и используя оценку (1), получим

$$|x_0 \mathcal{G} \cap \mathcal{I}| - \frac{|\mathcal{G}||\mathcal{I}|}{p} \ll \Delta \left(\frac{1}{p} \sum_{a=1}^{p-1} \left| \sum_{x \in \mathcal{I}} e^{2\pi i a x/p} \right| \right).$$

<sup>&</sup>lt;sup>a</sup> Centro de Ciencias Matemáticas, Universidad Nacional Autónoma de México, Morelia, Michoacán, México. E-mail: garaev@matmor.unam.mx

Из хорошо известной элементарной оценки имеем

$$\left| \sum_{a=1}^{p-1} \left| \sum_{x \in \mathcal{I}} e^{2\pi i a x/p} \right| \le p \log p$$

(см., например, решение вопроса 11 в учебнике Виноградова [12, гл. III]). Поэтому получаем

$$|x_0 \mathcal{G} \cap \mathcal{I}| - \frac{|\mathcal{G}||\mathcal{I}|}{p} \ll \Delta \log p.$$
 (2)

В литературе имеется много сильных оценок экспоненциальных сумм вида (1) по подгруппам группы  $\mathbb{F}_p^*$ . Каждая из таких оценок вместе с оценкой (2) влечет за собой соответствующее свойство распределения данной подгруппы. Однако для некоторых пределов изменения параметров, используя другой подход, можно получить более точную оценку, чем оценки, полученные прямым применением неравенства (1) в (2). Ряд таких результатов можно найти в книге Конягина и Шпарлинского [6], а также в сравнительно недавних работах [2, 4, 10] и приведенной в них библиографии. В настоящей работе мы продолжаем исследование этой темы.

Ниже запись вида  $A\lesssim B$  будет означать, что  $|A|<|B|p^{o(1)}$ , или, что то же самое, что для любого  $\varepsilon>0$  существует такая константа  $c=c(\varepsilon)$ , что  $|A|< c|B|p^{\varepsilon}$ .

# 2. ФОРМУЛИРОВКА РЕЗУЛЬТАТОВ

Напомним, что  $\mathcal{I}$  — интервал в  $\mathbb{F}_p$  и  $\mathcal{G}$  — подгруппа мультипликативной группы  $\mathbb{F}_p^*$ . Нашим первым результатом является следующая

**Теорема 1.** Для любого  $x_0 \in \mathbb{F}_p^*$  и любой фиксированной константы  $\varepsilon > 0$  имеет место соотношение

$$|x_0 \mathcal{G} \cap \mathcal{I}| = (1 + O(p^{-\varepsilon/2})) \frac{|\mathcal{G}||\mathcal{I}|}{p} + O(R),$$

e

$$R = \left( |\mathcal{I}|^{1/2} + |\mathcal{G}|^{1/2} + \frac{|\mathcal{I}|^{1/2}|\mathcal{G}|^{3/8}}{p^{1/8}} \right) p^{\varepsilon}.$$

Пусть  $d \in \mathbb{N}$ , и пусть  $\lambda$  — целое число, взаимно простое с p. Через  $T_p(d,\lambda,\mathcal{I})$  обозначим число решений сравнения

$$x^d \equiv \lambda \pmod{p}, \qquad x \in \mathcal{I}.$$
 (3)

Будем предполагать, что  $d|\mathcal{I}| < p$ . Такое ограничение появляется при изучении некоторых показательных сравнений (см. сравнение (4) ниже). Можно ожидать, что  $T(d,\lambda,\mathcal{I}) \lesssim 1$ . Силлеруело и автор [4] в отсутствие всяких условий доказали, что существует абсолютная константа c такая, что  $T(d,\lambda,\mathcal{I}) < p^{1/3-c}$ . Соединяя теорему 1 с недавним результатом Мерфи с соавторами [9] (см. лемму 1 ниже), а также Бургейна с соавторами [3] (см. лемму 2 ниже), мы получим следующий количественный результат для константы c.

**Теорема 2.** Если  $d|\mathcal{I}| < p$ , то

$$T(d, \lambda, \mathcal{I}) \lesssim p^{1/3 - 1/390}$$
.

Теорема 2 имеет приложение к показательным сравнениям. Пусть  $f(x) \in \mathbb{Z}[x]$  — фиксированный многочлен, не являющийся тождественно константой и не имеющий кратных нулей в  $\mathbb{C}$ . Через  $J_p(f)$  обозначим число решений сравнения

$$x^{f(x)} \equiv 1 \pmod{p}, \qquad x \in \mathbb{N}, \quad x \le p.$$
 (4)

Курлберг, Лука и Шпарлинский [7] доказали, что  $J_p(f) \lesssim p^{38/87}$ . Силлеруело и автор [4, Corollary 2] улучшили эту оценку до  $J_p(f) \lesssim p^{1/3-c}$ , где c>0 — некоторая абсолютная константа. Следуя в точности идее доказательства следствия 2 из [4], из теоремы 2 получаем такое уточнение этого результата.

**Следствие 1.** При  $p \to \infty$  имеет место оценка

$$J_p(f) < p^{1/3 - 1/390 + o(1)}$$
.

Заметим, что более точная оценка известна в случае f(x) = x. Улучшая более ранний результат Балога, Бруэна и Шпарлинского [1], Силлеруело и автор [5] показали, что если f(x) = x, то имеет место оценка  $J_p(f) \lesssim p^{27/82}$ . Рассуждения в работе [5] были основаны на оценке Штейникова экспоненциальных сумм по подгруппам [11]. Оценка Штейникова была недавно улучшена в упомянутой выше работе [9]. Соединяя рассуждения из работы [5] с оценкой из [9], получим следующее усиление результата.

**Следствие 2.** Величина  $J_p$ , равная числу решений сравнения

$$x^x \equiv 1 \pmod{p}, \qquad x \in \mathbb{N}, \quad x \le p - 1,$$

удовлетворяет оценке  $J_p \lesssim p^{15/46}$ .

#### 3. ЛЕММЫ

Пусть  $T_k = T_k(\mathcal{G})$  — число решений уравнения

$$x_1 + \ldots + x_k = x_{k+1} + \ldots + x_{2k}, \qquad x_i \in \mathcal{G}.$$

Известно, что для любых натуральных чисел  $\ell$  и m имеет место оценка

$$\max_{a \not\equiv 0 \pmod{p}} \left| \sum_{x \in G} e_p(ax) \right| \le (pT_{\ell}T_m)^{1/(2\ell m)} |\mathcal{G}|^{1-1/\ell-1/m}.$$

В работе [9] доказано, что если порядок подгруппы  $\mathcal{G}$  удовлетворяет условию  $|\mathcal{G}| < p^{1/2}$ , то  $T_3 \lesssim |\mathcal{G}|^4$ . Поэтому, взяв  $\ell = m = 3$ , получим следующий результат.

**Лемма 1.** Если  $\mathcal{G}$  — подгруппа группы  $\mathbb{F}_p^*$  такая, что  $|\mathcal{G}| < p^{1/2}$ , то для любого  $a \in \mathbb{F}_p^*$  имеем

$$\left| \sum_{x \in \mathcal{G}} e_p(ax) \right| \lesssim |\mathcal{G}|^{7/9} p^{1/18}.$$

Следующее утверждение является частным случаем теоремы 17 из [3].

**Лемма 2.** Если  $s \in \mathbb{N}$  и  $1 \le h \le p^{1/4}$ , то для числа решений  $K_3(p,h,s)$  сравнения

$$x_1 x_2 x_3 \equiv x_4 x_5 x_6 \not\equiv 0 \pmod{p}, \qquad s+1 \le x_i \le s+h,$$

имеет место оценка

$$K_3(p,h,s) \lesssim h^3$$
.

Следующую лемму можно найти в [8, Ch. 1, Theorem 1].

**Лемма 3.** Пусть  $\gamma_1, \ldots, \gamma_d$  — последовательность, состоящая из d точек единичного интервала [0,1]. Тогда для любого целого числа  $K \geq 1$  и любого интервала  $[\alpha,\beta] \subseteq [0,1]$  имеет место оценка

$$\#\{n=1,\ldots,d\colon\,\gamma_n\in[\alpha,\beta]\}-d(\beta-\alpha)\ll\frac{d}{K}+\sum_{k=1}^K\left(\frac{1}{K}+\min\left\{\beta-\alpha,\frac{1}{k}\right\}\right)\left|\sum_{n=1}^d\exp(2\pi ik\gamma_n)\right|.$$

ТРУДЫ МАТЕМАТИЧЕСКОГО ИНСТИТУТА ИМ. В.А. СТЕКЛОВА, 2018, т. 303

Для множеств  $\mathcal{A}$  и  $\mathcal{B}$  их произведение  $\mathcal{A} \cdot \mathcal{B}$  определяется как

$$\mathcal{A} \cdot \mathcal{B} = \{ab \colon a \in \mathcal{A}, b \in \mathcal{B}\}.$$

Следующая лемма содержится в [4, Theorem 1], но при дополнительном ограничении  $|\mathcal{U}| < p^{2/5}$ . Эта лемма показывает, что на самом деле условие  $|\mathcal{U}| < p^{2/5}$  можно убрать. Заметим, что если  $\mathcal{U}$  — подгруппа порядка  $|\mathcal{U}| > p^{1/2}$ , то приведенное утверждение следует из [2, Theorem 1]. Однако мы будем применять эту лемму для подгрупп  $\mathcal{U}$ , мощность которых начинается с  $|\mathcal{U}| > p^{23/65}$ .

**Лемма 4.** Пусть H — натуральное число, и пусть  $\mathcal{U} \subset \mathbb{F}_p^*$  — такое множество, что

$$|\mathcal{U} \cdot \mathcal{U}| < 10|\mathcal{U}|.$$

Обозначим через  $J=J(H,\mathcal{U})$  число решений сравнения

$$x \equiv yr \pmod{p}, \qquad x, y \in \mathbb{N}, \quad x, y \leq H, \quad r \in \mathcal{U}.$$

Тогда

$$J \lesssim H + \frac{|\mathcal{U}|H^2}{p} + \frac{|\mathcal{U}|^{3/4}H}{p^{1/4}}.$$

Чтобы установить справедливость леммы 4, будем следовать доказательству теоремы 1 из [4] с небольшими изменениями в конце рассуждений. Согласно неравенству (3.3) работы [4] существует число  $1 \le L \le H$  такое, что для любой фиксированной целой положительной константы m имеет место оценка

$$J \lesssim H\left(\frac{|\mathcal{U}|^{1/m}}{L} + \frac{|\mathcal{U}|^{1/m}L}{p^{1/m}}\right). \tag{5}$$

В частности, мы можем предположить, что  $L > p^{\delta}$  для некоторой малой положительной константы  $\delta > 0$ , так как в противном случае результат следует из (5) для достаточно большой константы m.

Повторяя рассуждения работы [4], рассмотрим следующие случаи.

 $\mathit{Cлучай}$  1. Пусть  $L \geq |\mathcal{U}|.$  Тогда, применяя оценку (5) с m=1 и используя то, что  $L \leq H,$  получим

$$J \lesssim H + \frac{|\mathcal{U}|H^2}{p},$$

откуда следует требуемое утверждение.

Cлучай 2. Пусть  $|\mathcal{U}|^{1/2} \le L \le |\mathcal{U}|$ . Если  $L \ge (p|\mathcal{U}|)^{1/4}$ , то, применяя оценку (5) с m=1 и используя то, что  $L \le H$ , получим

$$J \lesssim \frac{|\mathcal{U}|H}{L} + \frac{|\mathcal{U}|H^2}{p} \leq \frac{|\mathcal{U}|H^2}{p} + \frac{|\mathcal{U}|^{3/4}H}{p^{1/4}}.$$

Если  $L \leq (p|\mathcal{U}|)^{1/4}$ , то, применяя (5) с m=2, получим

$$J \lesssim H + \frac{|\mathcal{U}|^{1/2}HL}{p^{1/2}} \le H + \frac{|\mathcal{U}|^{3/4}H}{p^{1/4}}.$$

 $\mathit{Cлучай}$  3. Пусть  $|\mathcal{U}|^{1/(n+1)} \leq L \leq |\mathcal{U}|^{1/n}$  для некоторого целого числа  $n \geq 2$ . Так как  $L > p^{\delta}$  для некоторой положительной константы  $\delta$ , то  $n \leq n_0$  для некоторой константы  $n_0$ .

Применяя оценку (5) с m = n + 1, получим

$$J \lesssim H + \frac{|\mathcal{U}|^{(2n+1)/(n(n+1))}H}{p^{1/(n+1)}}.$$

Если  $|\mathcal{U}|^{(2n+1)/n} \leq p$ , то  $J \lesssim H$ , откуда следует требуемое утверждение. Пусть теперь  $|\mathcal{U}|^{(2n+1)/n} \geq p$ . Простое вычисление показывает, что для любого  $n \geq 2$  имеет место неравенство

$$\left(\frac{5}{6} - \frac{2n+1}{n(n+1)}\right) \frac{n}{2n+1} \ge \frac{1}{3} - \frac{1}{n+1}.$$

Следовательно,

$$|\mathcal{U}|^{5/6 - (2n+1)/(n(n+1))} > p^{1/3 - 1/(n+1)}$$

Поэтому

$$J \lesssim H + \frac{|\mathcal{U}|^{(2n+1)/(n(n+1))}H}{n^{1/(n+1)}} \le H + \frac{|\mathcal{U}|^{5/6}H}{n^{1/3}}.$$

Так как  $|\mathcal{U}|^{5/6}p^{-1/3} \le |\mathcal{U}|^{3/4}p^{-1/4}$ , этим завершается доказательство леммы 4.

**Следствие 3.** Пусть H — натуральное число, и пусть  $\mathcal{U} \subset \mathbb{F}_p^*$  — такое множество, что

$$|\mathcal{U} \cdot \mathcal{U}| < 10|\mathcal{U}|.$$

Tогда величина  $J_1$ , равная числу решений сравнения

$$xr \equiv x_1r_1 \pmod{p}, \qquad x, x_1 \in \mathbb{N}, \quad x, x_1 \leq H, \quad r, r_1 \in \mathcal{U},$$

удовлетворяет оценке

$$J_1 \lesssim |\mathcal{U}|H + \frac{|\mathcal{U}|^2 H^2}{p} + \frac{|\mathcal{U}|^{7/4} H}{p^{1/4}}.$$

### 4. ДОКАЗАТЕЛЬСТВО ТЕОРЕМЫ 1

Пусть  $\mathcal{I} = \{L+1,\ldots,L+N\} \pmod p$  и  $d = |\mathcal{G}|$ . Применим лемму 3 при

$$\{\gamma_n\}_n = \left\{\frac{x_0 h}{p} : h \in \mathcal{G}\right\}, \qquad \alpha = \frac{L+1}{p}, \qquad \beta = \frac{L+N}{p}, \qquad K = \left\lfloor \frac{p^{1+\varepsilon/2}}{N} \right\rfloor.$$

Тогда

$$|x_0 \mathcal{G} \cap \mathcal{I}| - \frac{|\mathcal{G}||\mathcal{I}|}{p} \ll \frac{|\mathcal{G}||\mathcal{I}|}{p^{1+\varepsilon/2}} + \frac{N}{p} \sum_{k=1}^K \left| \sum_{h \in \mathcal{G}} e_p(kx_0 h) \right|. \tag{6}$$

Так как  $\mathcal{G}$  — подгруппа, то  $r\mathcal{G}=\mathcal{G}$  для любого  $r\in\mathcal{G}$ . Следовательно,

$$\frac{N}{p} \sum_{k=1}^{K} \left| \sum_{h \in \mathcal{G}} e_p(kx_0 h) \right| = \frac{N}{pd} \sum_{k=1}^{K} \sum_{r \in \mathcal{G}} \left| \sum_{h \in \mathcal{G}} e_p(krx_0 h) \right|. \tag{7}$$

Пусть  $I(\mu)$  — число решений сравнения

$$kr \equiv \mu \pmod{p}, \qquad k \in \mathbb{N}, \quad k \le K, \quad r \in \mathcal{G}.$$

Согласно следствию 3 имеем

$$\sum_{\mu=0}^{p-1} I(\mu)^2 \lesssim dK + \frac{d^2K^2}{p} + \frac{d^{7/4}K}{p^{1/4}} \leq \left(\frac{dp}{N} + \frac{d^2p}{N^2} + \frac{d^{7/4}p^{3/4}}{N}\right) p^{\varepsilon}.$$

ТРУДЫ МАТЕМАТИЧЕСКОГО ИНСТИТУТА ИМ. В.А. СТЕКЛОВА, 2018, т. 303

Следовательно, используя неравенство Коши-Буняковского, получим

$$\sum_{k=1}^{K} \sum_{r \in \mathcal{G}} \left| \sum_{h \in \mathcal{G}} e_p(krx_0 h) \right| = \sum_{\mu=0}^{p-1} I(\mu) \left| \sum_{h \in \mathcal{G}} e_p(\mu x_0 h) \right| \le \left( \sum_{\mu=0}^{p-1} I(\mu)^2 \right)^{1/2} \left( \sum_{\mu=0}^{p-1} \left| \sum_{h \in \mathcal{G}} e_p(\mu x_0 h) \right|^2 \right)^{1/2} \ll \\
\ll \left( \frac{dp}{N} + \frac{d^2p}{N^2} + \frac{d^{7/4}p^{3/4}}{N} \right)^{1/2} (pd)^{1/2} p^{\varepsilon} \ll \left( \frac{dp}{N^{1/2}} + \frac{d^{3/2}p}{N} + \frac{d^{11/8}p^{7/8}}{N^{1/2}} \right) p^{\varepsilon}.$$

Подставляя это в (7), получим

$$\left| \frac{N}{p} \sum_{k=1}^{K} \left| \sum_{h \in G} e_p(kx_0 h) \right| \ll \left( N^{1/2} + d^{1/2} + \frac{N^{1/2} d^{3/8}}{p^{1/8}} \right) p^{\varepsilon}.$$

Последняя оценка вместе с (6) доказывает теорему 1.

## 5. ДОКАЗАТЕЛЬСТВО ТЕОРЕМЫ 2

Мы можем предположить, что  $\lambda \not\equiv 0 \pmod{p}$  и  $|\mathcal{I}| = N = \lfloor p/d \rfloor$ . Если  $d_1 = (d, p-1)$ , то сравнение (3) будет эквивалентно сравнению вида

$$x^{d_1} \equiv \lambda_1 \pmod{p}, \qquad x \in \mathcal{I},$$

для некоторого  $\lambda_1 \not\equiv 0 \pmod{p}$ . Более того, имеем  $d_1 \mid p-1$  и  $d_1 \mid \mathcal{I} \mid \leq d \mid \mathcal{I} \mid < p$ . Это означает, что достаточно рассмотреть случай  $d \mid p-1$ .

Пусть  $\mathcal{G}$  — подгруппа группы  $\mathbb{F}_p^*$  порядка d. Предполагая, что  $T(d,\lambda,\mathcal{I}) \neq 0$ , зафиксируем одно решение  $x=x_0$  сравнения (3). Ясно, что величина  $T(d,\lambda,\mathcal{I})$  равна количеству целых чисел x таких, что

$$x \pmod{p} \in x_0 \mathcal{G}, \quad x \in \mathbb{N}, \quad L+1 \le x \le L+N.$$

Из теоремы 1 следует, что

$$T(d,\lambda,\mathcal{I}) \lesssim N^{1/2} + d^{1/2} + \frac{N^{1/2}d^{3/8}}{p^{1/8}} \le \frac{p^{1/2}}{d^{1/2}} + d^{1/2} + \frac{p^{3/8}}{d^{1/8}}.$$
 (8)

Также заметим, что лемма 1 вместе с оценкой (2) влечет за собой оценку

$$T(d,\lambda,\mathcal{I}) \lesssim d^{7/9} p^{1/18}. \tag{9}$$

Ввиду тривиальной оценки  $T(d, \lambda, \mathcal{I}) \leq N \leq p/d$  мы можем предполагать, что  $d < p^{2/3+1/390}$ . Следовательно, достаточно рассмотреть следующие случаи:

$$d < p^{1/3}, \qquad p^{1/3} < d < p^{1/2}, \qquad p^{1/2} < d < p^{2/3 - 1/195}, \qquad p^{2/3 - 1/195} < d < p^{2/3 + 1/390}.$$

Cлучай 1. Пусть  $d < p^{1/3}$ . Тогда, применяя (9), получим

$$T(d, \lambda, \mathcal{I}) \lesssim p^{7/27} p^{1/18} = p^{1/3 - 1/54}$$

Отсюда следует требуемый результат.

Cлучай 2. Пусть  $p^{1/3} < d < p^{1/2}$ . Тогда из (8) имеем

$$T(d, \lambda, \mathcal{I}) \lesssim \frac{p^{1/2}}{d^{1/2}} + d^{1/2} + \frac{p^{3/8}}{d^{1/8}} \ll \frac{p^{3/8}}{d^{1/8}}.$$

Соединяя эту оценку с (9), получим  $T(d, \lambda, \mathcal{I}) \lesssim p^{1/3 - 1/390}$ .

 $\mathit{Cлучай}$  3. Пусть  $p^{1/2} < d < p^{2/3-1/195}$ . Тогда из (8) получим

$$T(d,\lambda,\mathcal{I}) \lesssim \frac{p^{1/2}}{d^{1/2}} + d^{1/2} + \frac{p^{3/8}}{d^{1/8}} \ll p^{1/3 - 1/390} + p^{5/16} \ll p^{1/3 - 1/390}.$$

Cлучай 4. Пусть  $p^{2/3-1/195} < d < p^{2/3+1/390}$ . Пусть  $\mathcal{V}$  — множество таких целых чисел  $x \in [L+1,L+N]$ , что  $x \pmod{p} \in x_0 \mathcal{G}$ . Тогда

$$T(d, \lambda, \mathcal{I}) = |\mathcal{V}|. \tag{10}$$

Разобьем интервал [L+1,L+N] на не более чем  $2Np^{-1/4}$  подынтервалов длины, не превосходящей  $p^{1/4}$ . Для одного из таких интервалов, который мы обозначим через  $\mathcal{I}_1$ , будем иметь

$$|\mathcal{V}| \ll \frac{N|\mathcal{V}_1|}{p^{1/4}},\tag{11}$$

где  $V_1$  — множество целых чисел  $x \in \mathcal{I}_1$ , для которых  $x \pmod{p} \in x_0 \mathcal{G}$ . Заметим, что  $\mathcal{I}_1 \subset [L+1,L+N]$  и  $|\mathcal{I}_1| \leq p^{1/4}$ .

Ясно, что если  $x_1, \dots, x_6 \in \mathcal{V}_1$ , то

$$\frac{x_1 x_2 x_3}{x_4 x_5 x_6} \pmod{p} \in \mathcal{G}.$$

Следовательно, величина  $|\mathcal{V}_1|^6$  не превосходит числа решений сравнения

$$x_1x_2x_3 \pmod{p} = x_4x_5x_6r, \qquad x_i \in \mathcal{I}_1, \quad r \in \mathcal{G}.$$

Поэтому для некоторого фиксированного элемента  $r_0 \in \mathcal{G}$  имеем

$$|\mathcal{V}_1|^6 \le dR,\tag{12}$$

где R — число решений сравнения

$$x_1 x_2 x_3 \pmod{p} = x_4 x_5 x_6 r_0, \qquad x_i \in \mathcal{I}_1.$$

Используя известное соображение о симметрических сравнениях, получим, что величина R не превосходит числа решений сравнения

$$x_1 x_2 x_3 \equiv x_4 x_5 x_6 \pmod{p}, \qquad x_i \in \mathcal{I}_1$$

Поэтому согласно лемме 2 имеем  $R \lesssim p^{3/4}$ . Следовательно, из (12) вытекает оценка  $|\mathcal{V}_1| \lesssim d^{1/6}p^{1/8}$ . Соединяя эту оценку с (11) и используя (10), получим

$$T(d, \lambda, \mathcal{I}) = |\mathcal{V}| \lesssim \frac{Nd^{1/6}}{n^{1/8}} \le \frac{p^{7/8}}{d^{5/6}} \le \frac{p^{7/8}}{n^{5/9 - 1/234}} = p^{1/3 - 1/104}.$$

Это завершает доказательство теоремы 2.

#### СПИСОК ЛИТЕРАТУРЫ

- 1. Balog A., Broughan K.A., Shparlinski I.E. On the number of solutions of exponential congruences // Acta arith. 2011. V. 148, N 1. P. 93–103.
- 2. Bourgain J., Konyagin S.V., Shparlinski I.E. Product sets of rationals, multiplicative translates of subgroups in residue rings, and fixed points of the discrete logarithm // Int. Math. Res. Not. 2008. V. 2008. Pap. rnn090.
- 3. Bourgain J., Garaev M.Z., Konyagin S.V., Shparlinski I.E. On congruences with products of variables from short intervals and applications // Tp. MIAH. 2013. T. 280. C. 67–96.
- 5 ТРУДЫ МАТЕМАТИЧЕСКОГО ИНСТИТУТА ИМ. В.А. СТЕКЛОВА, 2018, т. 303

- 4. *Cilleruelo J., Garaev M.Z.* Congruences involving product of intervals and sets with small multiplicative doubling modulo a prime and applications // Math. Proc. Cambridge Philos. Soc. 2016. V. 160, N 3. P. 477–494.
- 5. *Cilleruelo J., Garaev M.Z.* The congruence <sup>x</sup><sup>x</sup> <sup>≡</sup> <sup>λ</sup> (mod <sup>p</sup>) // Proc. Amer. Math. Soc. 2016. V. 144, N 6. P. 2411–2418.
- 6. *Konyagin S.V., Shparlinski I.E.* Character sums with exponential functions and their applications. Cambridge: Cambridge Univ. Press, 1999.
- 7. *Kurlberg P., Luca F., Shparlinski I.E.* On the fixed points of the map <sup>x</sup> <sup>→</sup> <sup>x</sup><sup>x</sup> modulo a prime // Math. Res. Lett. 2015. V. 22, N 1. P. 141–168.
- 8. *Montgomery H.L.* Ten lectures on the interface between analytic number theory and harmonic analysis. Providence, RI: Amer. Math. Soc., 1994.
- 9. *Murphy B., Rudnev M., Shkredov I.D., Shteinikov Yu.N.* On the few products, many sums problem: E-print, 2017. arXiv: 1712.00410v1 [math.CO].
- 10. *Shkredov I.D.* Some new inequalities in additive combinatorics // Moscow J. Comb. Number Theory. 2013. V. 3, N 3–4. P. 189–239.
- 11. *Штейников Ю.Н.* Оценки тригонометрических сумм по подгруппам и некоторые их приложения // Мат. заметки. 2015. Т. 98, № 4. С. 606–625.
- 12. *Виноградов И.М.* Основы теории чисел. М.; Л.: Гостехиздат, 1952.