И. П. Рочев

О линейной независяности значений некоторых $q$-рядов

Получены качественные и количественные результаты о линейной независяности значений функции из одного достаточно широкого класса, обобщшего $q$-гиперgeomетрические ряды, и их произвольных в алgebraических точках. Resультаты доказываются как для архимедова, так и для $p$-адического случая.

Библиография: 18 наименований.

Ключевые слова: альgebraическое числовое поле, абсолитная высота альgebraического числа, $q$-ряд, $q$-экспонentialная функция, $q$-логарифм, линейная независяность, мера линейной независяности, определитель Ганкеля, круговой многочлен.

§1. Обозначения и основные результаты

Пусть $\mathbb{K}$ – конечное распределение поля $\mathbb{Q}$ степени $\kappa = [\mathbb{K} : \mathbb{Q}]$, $\mathcal{M}$ – множество всех нормированный поля $\mathbb{K}$. Для $v \in \mathcal{M}$ нормруем абсолитное значение $|\cdot|_v$ следующим образом:

1) $|p|_v = p^{-1}$, если $v|p$,
2) $|x|_v = |x|$ при $x \in \mathbb{Q}$, если $v|\infty$,

 где $|x| -$ модуль числа $x$. Тогда для любого $\alpha \in \mathbb{K}^* = \mathbb{K} \setminus \{0\}$ имеет место формула произведения

$$\prod_v |\alpha|_{v}^{\kappa_v} = 1,$$

 где $\kappa_v = [\mathbb{K}_v : \mathbb{Q}_v] - соответствующие локальные степени.

Для $\alpha \in \mathbb{K}$ обозначит через $H(\alpha)$ абсолитную (мультипликативную) высоту числа $\alpha$,

$$H(\alpha) = \prod_v \max\{|\alpha|_{v}^{\kappa_v}/\kappa; 1\}.$$

Отметим равенство $H(\alpha) = (M(\alpha))^{1/\deg \alpha}$, где $M(\alpha) -$ мерa Малера числа $\alpha$. В частностии, если $\alpha = a/b \in \mathbb{Q}$, где $a, b \in \mathbb{Z}, (a,b) = 1$, то $H(\alpha) = \max\{|a|; |b|\}$.

Если $\alpha \in \mathbb{K}^*$, то при любом $v \in \mathcal{M}$ справедливо функциональное равенство

$$(H(\alpha))^{-1} \leqslant |\alpha|_{v}^{\kappa_v}/\kappa \leqslant H(\alpha).$$

Далее, для произвольного вектора $\overline{\alpha} = (\alpha_0, \ldots, \alpha_k) \in \mathbb{K}^{1+k}$ будем обозначать

$$|\overline{\alpha}|_v = \max\{|\alpha_0|_v; \ldots; |\alpha_k|_v\}, \quad v \in \mathcal{M},$$

$$H(\overline{\alpha}) = \prod_v |\overline{\alpha}|_{v}^{\kappa_v}/\kappa$$

(в частностии, $H((1,\alpha)) = H(\alpha))$).

Работа выполнена при финансовой поддержке РФФИ (грант № 09-01-00371a).

Пусть $q \in \mathbb{K}$ и $w \in \mathcal{M}$ таковые, что $|q|_w > 1$. Положим

$$\lambda = \frac{\varkappa \log H(q)}{\varkappa_w \log |q|_w}.$$ (1.1)

Заметим, что $\lambda \geqslant 1$, причем $\lambda = 1$ тогда и только тогда, когда для всех $v \in \mathcal{M} \setminus \{w\}$ выполняется неравенство $|q|_v \leqslant 1$.

Пусть многочлены $P(x,y) \in \mathbb{K}[x,y]$ и $Q(x) \in \mathbb{K}[x]$ удовлетворяют условям $d := \deg_y P \geqslant 1$ и $P(n,q^n)Q(n) \neq 0$ при $n=1,2,3,\ldots$. Положим

$$\Pi_n(z) = \prod_{k=1}^{n} \frac{P(k,z^k)}{Q(k)}, \quad n \in \mathbb{Z}_{\geqslant 0},$$ (1.2)

и рассмотрим функцию

$$f(z) = \sum_{n=0}^{\infty} \frac{z^n}{\Pi_n(q)}, \quad z \in \mathbb{C}_w,$$ (1.3)

где $\mathbb{C}_w$ – пополнение алгебраического замыкания $\mathbb{K}_w$.

Функция $f(z)$ является целой. Дейстительно, в обозначении

$$P(x,y) = \sum_{\nu=0}^{d} p_\nu(x)y^\nu$$ (1.4)

при всех достаточно больших $n \in \mathbb{Z}_{>0}$ выполнено

$$|p_d(n)|_w \geqslant H(p_d(n))^{-\varkappa/\varkappa_w} \geqslant n^{-c}$$

с некоторой постоянной $c$; следовательно, при больших $n$ имеем

$$|P(n,q^n)|_w \geqslant 0.5n^{-c}|q|_w^{dn},$$

откуда получаем требуемое.

Существует много работ, посвященных изучению арифметических свойств значений функции вида (1.3). Так, полагая $Q(x) = 1$ и $P(x,y) = P(y) \in \mathbb{K}[y]$, получаем достаточную широкий класс таких называемых $q$-гиперgeomетрических рядов (см. [1]), частными случайами которых являются $q$-экспонentialная функция

$$E_q(z) = \sum_{n=0}^{\infty} \frac{z^n}{\prod_{k=1}^n(q^k - 1)} = \prod_{n=1}^{\infty}\left(1 + \frac{z}{q^n}\right)$$ (1.5)

и функция Чакалова

$$T_q(z) = \sum_{n=0}^{\infty} \frac{z^n}{q^{n+1}/2} = \sum_{n=0}^{\infty} \frac{z^n}{\prod_{k=1}^n q^k}.$$ (1.6)

Если $P(x,y) = p(x)y$, то функция (1.3) является частьным случая називаемых общшенных рядов Чакалова (см. [2]).

Ж.-П. Безиван [3] предложил в 1988 г. новый метод для доказательства линейной независимости значений весма широкого класса функций; хотя этот подход до сих пор не позволяет получить оценки для меры линейной независимости, с его помощью удалость получить ряд результатов, недоступных при использовании других методов. Так, с помощью определенной модификации своего первого начального метода в [4] Безивану удалось доказать, что при $q \in \mathbb{Z} \setminus \{0; \pm 1\}$ и $\alpha \in \mathbb{Q}^*$ число $T_q(\alpha)$ не является ни рациональным числом, ни квадратной irrationalностью (в работе [4] доказывается более общее утверждение). Р. Шуле [5] в 2001 г., использует аналитические сообщения, распространил метод Безивана на случай $q$-экспоненциальной функции $E_q(z)$ (отметим, что метод Шуле можно использовать и для функций более общого вида (1.3)). Внедавней статье [6] был предложен элементарный аналог метода Шуле, близкий по двух к оригинальной работе [4], однако содержащий дополнительные сообщения, отсутствующие у Безивана и Шуле; в частиности, результаты Безивана о некаждаточности были распространен и на $q$-экспоненциальную функцию (см. также следствие 1.1 ниже). В настоящее работе мы даем количественное обобщение метода [6] и доказываем ряд утверждения о линейной независимости над $\mathbb{K}$ значений функций (1.3) и ее произвольных в точках поля $\mathbb{K}$ (с оценкой меры линейной независимости) при различных ограничениях, налогаемых на $q$, $P(x,y)$ и $Q(x)$. В качестве приложений мы уточняем ряд известных результатов.

Введем обозначение

$$Z(a,b) = \pi^{-2} \sum_{n \geqslant 0} |an+b|^{-2},$$

где $\lfloor x \rfloor - целая часть числа $x$ (в частностях, если $a,b \in \mathbb{Z}_{>0}$, то $Z(a,b) = (a\pi)^{-2}\zeta(2,b/a)$); здесь $\zeta(s,a) = \sum_{n \geqslant 0}(n+a)^{-s}$ – дзета-функция Гурвица).

ТЕОРЕМА 1.1. Допустим, что многочлен $P(x,y) = P(y)uQ(x) = 1$ не зависит от $x$.

Пусть числа $\alpha_1,\ldots,\alpha_m \in \mathbb{K}^*$ удовлетворяют следующим двум условиям:

(i) $\alpha_j\alpha_k^{-1} \notin q^{\mathbb{Z}}$ при $1 \leqslant j,k \leqslant m$, $j \neq k$;

(ii) $\alpha_j \notin P(0)q^{\mathbb{Z}_{>0}}$ при $1 \leqslant j \leqslant m$.

Пусть $s_1,\ldots,s_m \in \mathbb{Z}_{>0}$. Положим

$$s = \sum_{j=1}^{m} s_j,$$

$$\alpha = \begin{cases} \frac{2s+1/d}{6s^2}, & \text{если } P(y)=py^d, p \in \mathbb{K}^*, \\ \frac{1}{3s} & \text{unaче}, \end{cases}$$

$$\beta = \begin{cases} \frac{1}{3(s+1)}, & \text{если } P(0) \neq 0, \\ \frac{2s+3/\delta_0}{6(s+1/\delta_0)^2}, & \text{если } \delta_0 := \operatorname{ord}_{y=0} P(y)>0. \end{cases}$$

Далее, если $P(1) \neq 0$, это обозначим

$$\gamma = \beta + \begin{cases} \frac{5}{32} - \frac{289}{900\pi^2} - Z(4,1) & \text{проц} m=2, s_1=s_2=2, \\ Z(m+2,s+1)+Z(m+2,s+2) & \text{unaче}; \end{cases}$$

если же $\delta_1 := \text{ord}_{y=1} P(y) > 0$, то положим

$$\gamma = \beta + \begin{cases} \frac{1}{6} - \frac{41}{36\pi^2} & \text{при } \delta_1 = 1, m = 1, s_1 = 2, \\ 2Z\left(m + \frac{1}{\delta_1}, s + 1\right) & \text{иначе.} \end{cases}$$

(1.12)

Если выполено

$$\lambda < \frac{2d/3 + \alpha}{2d/3 - \gamma},$$

(1.13)

эде $\lambda$ определяно в (1.1), мо числа 1, $f^{(\sigma)}(\alpha_j q^k)$, $1 \leq j \leq m$, $0 \leq k < d$, $0 \leq \sigma < s_j$, линейное независящим над $\mathbb{K}$. Более того, для любого $\varepsilon > 0$ существует постоянная $H_0 = H_0(P, q, \lambda, m, \alpha_j, s_j, \varepsilon) > 0$ макая, что для любого вектора $\bar{\eta} = (\eta_0, \eta_{j,k,\sigma}) \in \mathbb{K}^{1+ds} \setminus \{\overline{0}\}$ выполено

$$\left| \eta_0 + \sum_{j=1}^m \sum_{k=0}^{s_j-1} \sum_{\sigma=0}^{s_j-1} \eta_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) \right|_w \geq |\bar{\eta}|_w \exp\left(-(C_0 + \varepsilon)(\log H)^3/2\right),$$

эде $H = \max\{H(\bar{\eta}); H_0\}$,

$$C_0 = \frac{d\lambda^{3/2}\left(2d/3 + \alpha + (d^2 - 1)(2d/3 - \gamma)\lambda\right) \log |q|_w}{\left((2d/3 + \alpha - (2d/3 - \gamma)\lambda)\log H(q)\right)^{3/2}}.$$

В случае, когда $\lambda = 1$ и числа $\alpha_j$ удовлетворяют более сильному, чем в (ii), ограничению $\alpha_j \notin P(0)q^{\mathbb{Z}}$, качественная часть теоремы 1.1 (без оценки меры линейной независящимости) содержится в [1, теорема 3]. В случае $\lambda > 1$ только общий результат о линейной независящности, по-видимому, получен впервые. Также, судя по всему, новым является и количественный результат столбцов характера (даже в случае $\mathbb{K} = \mathbb{Q}$ и $q \in \mathbb{Z}$). Более сильно оценки линейных форм в различных частных случаях можно найти в [7]–[9].

Замечание 1.1. Метод доказательства теоремы 1.1, использемый в работе, позволяет во многих случаях немного ослабить условия (1.13), например, если средний многочлен $P(y)$ есть корни из единиц, отличные от 1 (см. п. 3.3). Кроме того, если для некоторого $t \in \mathbb{Z}_{>1}$ выполняeno $P(y) = R(y^t)$, $R(y) \in \mathbb{K}[y]$, то можно применить теорему 1.1 к многочлену $R(y)$, числу $q^t$ и точкам $\alpha_j q^r$, $1 \leq j \leq m$, $0 \leq r < t$, вместе $P(y)$, $q$ и $\alpha_j$ и учесть, что для величины $\lambda = \lambda(q)$, определенной в (1.1), выполняется равенство $\lambda(q^t) = \lambda(q)$.

Замечание 1.2. Условие (1.13) можно ослабить и в случае, когда отношение некоторых двух чисел из $\alpha_j q^k$, $1 \leq j \leq m$, $k \in \mathbb{Z}$, является корнем из единиц. Так, можно показать (см. замечание 3.1 ниже), что если $\lambda < 270/163$, то при любом $\alpha \in \mathbb{K}^*$, $\alpha \notin \pm q^{\mathbb{Z}_{>0}}$, числа 1, $E_q(\alpha)$ и $E_q(-\alpha)$ (где $E_q(z) - q$-экспонentialная функция (1.5)) линейно независящим над $\mathbb{K}$ (условие теоремы 1.1 в этом случае имеет вид $\lambda < 45/28$).

Примена теорему 1.1 к $E_q(z)$, получаем следующие утверждения, уточняющие основные результаты работы [6] (заметим, что подобное уточнение можно также делать, например, для функции $F_q(z; -1)$ в обозначениях [6]; см. замечание 1.1).

Следствие 1.1. Пусть $q = \rho/\sigma \in \mathbb{Q}$, $\varepsilon d e \rho, \sigma \in \mathbb{Z} \setminus \{0\}$, $(\rho, \sigma) = 1$, $|\rho| > |\sigma|$, $\alpha \in \mathbb{Q}^*$, $\alpha \notin -q^{\mathbb{Z}>0}$. Обозначим $\gamma = \log |\sigma| / \log |\rho|$. Если $\gamma < 7/12$, то число $E_q(\alpha)$ играетальное. Более того, для любого $\varepsilon > 0$ существует полоэсимельная постоянная $S_0 = S_0(q,\alpha,\varepsilon)$ также, что для любого рационального числа $r/s$, $\varepsilon d e r \in \mathbb{Z}, s \in \mathbb{Z}>0$, справедливо неравенство

$$\left| E_q(\alpha) - \frac{r}{s} \right| \geqslant \exp\left(-(C_1 + \varepsilon)(\log S)^{3/2}\right),$$

$\varepsilon d e S = \max\{s; S_0\},$

$$C_1 = \frac{24\sqrt{3}(1-\gamma)}{(7-12\gamma)^{3/2}(\log |\rho|)^{1/2}}.$$

Кроме того, если $\gamma < 1/6$, то $E_q(\alpha)$ не является квадратичной irrationalностью и для любого $\varepsilon > 0$ существует полоэсимельная постоянная $L_0 = L_0(q,\alpha,\varepsilon)$ также, что для любого многочлена $A(z) \in \mathbb{Z}[z]$ второй стрелени справедливо неравенство

$$\left| A(E_q(\alpha)) \right| \geqslant \exp\left(-(C_2 + \varepsilon)(\log L)^{3/2}\right),$$

$\varepsilon d e L = \max\{L(A); L_0\}, L(A) - \text{dлина множилена } A (\text{ сумма моделей коэффициентов}),$

$$C_2 = \frac{6\sqrt{6}(1-\gamma)}{(1-6\gamma)^{3/2}(\log |\rho|)^{1/2}}.$$

Следствие 1.1 улучшает условия $\gamma < 0.55301134 \dots$ и $\gamma < 0.10602269 \dots$ в результате об irrationalности и некавадратичного соответствению, полученных в [6].

В качестве еще одного следствия теоремы 1.1 для $E_q(z)$ получаем следующий результат для $q$-логарифма (см. [10]):

$$L_q(z) = \sum_{n=1}^{\infty} \frac{z}{q^n - z} = z \frac{E'_q(-z)}{E_q(-z)}.$$

Следствие 1.2. Допустим, что

$$\lambda < \frac{30\pi^2}{14\pi^2 + 41} = 1.65251302 \dots,$$

$\varepsilon d e \lambda$ определяено в (1.1). Тогда при любом $\alpha \in \mathbb{K}^*, \alpha \notin q^{\mathbb{Z}>0}$, имеем $L_q(\alpha) \notin \mathbb{K}$. Более того, для любого $\varepsilon > 0$ существует полоэсимельная постоянная $H_0 = H_0(q,\lambda,\alpha,\varepsilon)$ также, что длялюбого числа $\theta \in \mathbb{K}$ справедливо неравенство

$$\left| L_q(\alpha) - \theta \right|_w \geqslant \exp\left(-(C_0 + \varepsilon)(\log H)^{3/2}\right),$$

$\varepsilon d e H = \max\{H(\theta); H_0\},$

$$C_0 = \frac{180\pi^3\lambda^{3/2}\log |q|_w}{\left((30\pi^2 - (14\pi^2 + 41)\lambda\right)\log H(q)\}^{3/2}}.$$

Следствие 1.2 качественно усиливает теорему 3 работы [10], где соответствующий результат доказан при условии $\lambda < 1.33943985\ldots$ (в [10] оно не сформировано явно; это область определения функций $m(-\lambda)$ в работе [10]) и дополнительном требовании, чтобы $|q|_v \neq 1$ при всех $v|\infty$. Однако в количественном аспекте следствие 1.2 слабее, чем [10, теорема 3], где оценка для $|L_q(\alpha) - \theta|_w$ степени по $H$.

С помощью следствия 1.2 получаем следующие теоремы 5 работы [10].

Следствие 1.3. Пусть $r, s \in \mathbb{Z} \setminus \{0\}$ макобы, что $D = r^2 + 4s > 0$. Пусть последовательность $u_n$ является решением рекуррентного соотношения

$$u_{n+2} = ru_{n+1} + su_n$$

с начальными условиями $u_0 = 0$, $u_1 = u \in \mathbb{Q}(\sqrt{D})^*$. Положим

$$d = \begin{cases}
(r^2, s), & если $\sqrt{D} \notin \mathbb{Z}, \\
\left( \frac{(|r| + \sqrt{D})^2}{4}, s \right), & если $\sqrt{D} \in \mathbb{Z};
\end{cases}$$

эдесь $(a,b)$ – наиболее общий делитель чисел $a, b \in \mathbb{Z}$. Если $r' := |r|/\sqrt{d}$, $s' := s/d$ выполено неравенство

$$r' > |s'|^a - \frac{s'} {|s'|^a}, \quad \text{еде } a := \frac{15\pi^2}{16\pi^2 - 41} = 1.26626822\ldots,$$

мо при любых $k \in \mathbb{Z}_{>0}$, $b \in \mathbb{Q}(\sqrt{D})^*, |b| < \left((|r| + \sqrt{D})/2\right)^k$, имеем

$$\sum_{n=1}^{\infty} \frac{b^n}{u_{kn}} \notin \mathbb{Q}(\sqrt{D}).$$

Более того, для любого $\varepsilon > 0$ существует пологистельные постоянные $C_0 = C_0(r,s) u H_0 = H_0(r,s,k,u,b,\varepsilon)$ также, что для любой числа $\theta \in \mathbb{Q}(\sqrt{D})$ справедливо неравенство

$$\left| \sum_{n=1}^{\infty} \frac{b^n}{u_{kn}} - \theta \right| \geqslant \exp \left( -(C_0 k^{-1/2} + \varepsilon)(\log H)^{3/2} \right),$$

еде $H = \max\{H(\theta); H_0\}$.

В работе [10] соответствующей качестваатrizат доказан при условии, что

$$|r| > |s|^{a_1} - \frac{s}{|s|^{a_1}}, \quad \text{где } a_1 := \frac{1}{3 - \sqrt{5 + 12/\pi^2}} = 1.97301502\ldots,$$

$\sqrt{D} \notin \mathbb{Z}$ и $b = 1$ (см. [10], доказательство теоремы 5]). 

Замечание 1.3. Используя [10], следствие 1], в случае, когда неравенство (1.14) выполняется для величины $r'$ и $s'$, определяемых в следствии 1.3, вместо $r$ и $s$ соответственно, для $\left| \sum_{n=1}^{\infty} b^n/u_{kn} - \theta \right|$ можно получить степенью по $H$ оценку. В частности, если $s|r^2$ (несложно показать, что в этом случае выполнено $\sqrt{D} \notin \mathbb{Z}$, то существует положительная постоянная $H_0 = H_0(r, k, u, b)$ такая, что для всех $\theta \in \mathbb{Q}(\sqrt{D})$ выполнено (см. [10, теорема 4] для случая $s = \pm 1, \pm 2$ и $b = 1$)

$$\left| \sum_{n=1}^{\infty} \frac{b^n}{u_{kn}} - \theta \right| > H^{-7.8921},$$

где $H = \max\{H(\theta); H_0\}$.

В формулировке следующей теоремы используется представление (1.4). При этом мы будем предполагать, что $\max\{\deg_x P(x, y); \deg Q(x)\} > 0$. Заметим, что автору не известны какие-либо общественные касационные подобных функций, за исключением упомянутых выше обобщенных рядов Чакалова.

Обозначим

$$h = \deg Q(x),$$

(1.15)

$$g_1 = \max\left\{\max_{1 \leqslant \nu \leqslant d} \frac{\deg p_{d-\nu}(x)}{\nu}; \frac{h}{d}\right\},$$

(1.16)

$$g_2 = \max_{1 \leqslant \nu \leqslant d} \frac{\deg p_\nu(x)}{\nu},$$

(1.17)

$$\varepsilon_0 = \begin{cases} 0, & \text{если } p_0(x) = 0, \\ 1, & \text{если } p_0(x) \neq 0, \end{cases}$$

(1.18)

$$\mathfrak{D} = d + \max\{h; \deg p_0(x)\} + \sum_{\nu=1}^{d} \deg p_\nu(x)$$

(1.19)

(степень нулевого многочлена считаем равной нулю).

ТЕОРЕМА 1.2. Допустим, что $\lambda = 1$, где $\lambda$ определяло в (1.1), $u$ многолетний $P(x, y)$ $u Q(x)$ удовлетворяют (по крайней мере) одному из следующих двух условий:

(a) $p_d(x)$ не зависит от $x$;

(b) $Q(x)$ $u p_0(x)$ не зависит от $x$.

Пусть $m \in \mathbb{Z}_{>0}, d_0 \in \mathbb{Z}_{\geqslant d}$ и числа $\alpha_1, \ldots, \alpha_m \in \mathbb{K}^*$ $u s_{j,k} \in \mathbb{Z}_{>0}, 1 \leqslant j \leqslant m, 0 \leqslant k < d_0$, удовлетворяющим следующим условиям:

(i) $\alpha_j \alpha_k^{-1} \notin q^\mathbb{Z}$ при $1 \leqslant j, k \leqslant m, j \neq k$;

(ii) $np_1 1 \leqslant j \leqslant m$ $u d \leqslant k < d_0$ выполняно переавенство $s_{j,k} \leqslant \deg p_d(x)$;

(iii) если $\deg p_0(x) = \deg Q(x)$, мо $\alpha_j \notin (a/b)q^{\mathbb{Z}>0}$ при $1 \leqslant j \leqslant m$, где $a$ $u b$-страние коэффициентов многочленов $p_0(x)$ $u Q(x)$ соответствующего.

Тогда числа $1, f^{(\sigma)}(\alpha_j q^k), 1 \leqslant j \leqslant m, 0 \leqslant k < d_0, 0 \leqslant \sigma < s_{j,k}$, линейное независимо на $\mathbb{K}$. Более того, если область

$$c_1 = \begin{cases} \frac{8}{15} \sqrt{\frac{2}{mg_1}}, & \text{если } p_d(x) \neq \text{зависим от } x, \\ 0 & \text{иначе,} \end{cases}$$

(1.20)

$$c_2 = \begin{cases} \frac{8}{15} \sqrt{\frac{2}{(m+\varepsilon_0)g_2}}, & \text{если } p_0(x) u Q(x) \neq \text{зависим от } x, \\ 0 & \text{иначе,} \end{cases}$$

(1.21)

$$C_0 = \frac{2d\mathfrak{D}^3 \log |q|_w}{3\left((c_1 + c_2) \log H(q)\right)^2},$$

мо для любого $\varepsilon > 0$ существуют положительные постоянная $H_0 = H_0(P, Q, q, m, d_0, \alpha_j, s_{j,k}, \varepsilon)$ макая, что для любого вектора

$$\bar{\eta} = (\eta_0, \eta_{j,k,\sigma}) \in \mathbb{K}^{1+\sum_{j=1}^{m} \sum_{k=0}^{d_0-1} s_{j,k}} \setminus \{\overline{0}\}$$

вилопленно

$$\left| \eta_0 + \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_{j,k}-1} \eta_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) \right|_w \geqslant |\bar{\eta}|_w \exp\left(-(C_0 + \varepsilon)(\log H)^2\right),$$

эде $H = \max\{H(\bar{\eta}); H_0\}$.

В частности, для функции

$$H_q(z) = \sum_{n=0}^{\infty} \frac{z^n}{n! q^{n(n+1)/2}}$$

получаем следующий результат (см. также [2], [11]).

Следствие 1.4. Пусть $q - \text{целое число минимого квадратного поля } \mathbb{K}, |q| > 1, d_0, s_0 \in \mathbb{Z}_{>0} u \text{ числа } \alpha_1, \ldots, \alpha_m \in \mathbb{K}^* \text{ удовлетворяют условиям } \alpha_j \alpha_k^{-1} \notin q^\mathbb{Z} \text{ при } 1 \leq j, k \leq m, j \neq k$. Тогда числа $1, H_q^{(\sigma)}(\alpha_j), 1 \leq j \leq m, 0 \leq \sigma < s_0, u H_q(\alpha_j q^k), 1 \leq j \leq m, 1 \leq k < d_0$, линейное независимый под $\mathbb{K}$. Более того, для любого $\varepsilon > 0$ существует положительное постоянная $H_0 = H_0(q, m, \alpha_j, d_0, s_0, \varepsilon)$ макая, что длялюбого вектора $\bar{\eta} = (\eta_0, \eta_{j,k,\sigma}) \in \mathbb{Z}_{K}^{1+(s_0+d_0-1)m} \setminus \{\overline{0}\}$ вилопленно

$$\left| \eta_0 + \sum_{j=1}^{m} \left( \sum_{\sigma=0}^{s_0-1} \eta_{j,0,\sigma} H_q^{(\sigma)}(\alpha_j) + \sum_{k=1}^{d_0-1} \eta_{j,k,0} H_q(\alpha_j q^k) \right) \right| \geqslant \exp\left(-(C_0 + \varepsilon)(\log H)^2\right),$$

эде $H = \max\{H(\bar{\eta}); H_0\}, C_0 = 75m/(8 \log |q|).$

Следствие 1.4 уточняет следствие работы [2] для функций $H_q(z)$, где соответствующий качественный результат доказан для поля $\mathbb{K} = \mathbb{Q}$ рациональных чисел при условии $|\alpha_j \alpha_k^{-1}| \notin |q|^\mathbb{Z}, j \neq k$. Заметим, что в [2, следствие] вместе значений $H_q(\alpha_j q^k)$ используется значение первогообразных $H_q^{(-k)}(\alpha_j)$, однако в силу функционального управления для функций $H_q(z)$:

$$qH_q'(qz) = H_q(z),$$

они легко выражаются друг через другой (так, $H_q^{(-1)}(z) = H_q(qz) - 1$). Полезняя этаим же уравнениям, общий случай следствия 1.4 можно свести к случаю $d_0 = 1$ (при этом числа $\alpha_j$ заменяются на $\alpha_j q^{d_0-1}$); в этом случае чуть более сильный количественный результат доказан в работе [11] для $\mathbb{K} = \mathbb{Q}$, но при некоторых дополнительных ограничениях арифметического характера, налагаемых на числа $\alpha_j$.

ЗАМЕЧАНИЕ 1.4. Теорема 1.2 позволяет дать полное описание всех линейных соотношений (над полем $\mathbb{K}$) между значениями функций $f(z)$ и ее произвольных в точках поля $\mathbb{K}$ (в случае, когда $P(x,y), Q(x)$ и $q$ удовлетворяют условиям теоремы).

Действительно, функции $f(z)$ удовлетворяет уравнению

$$\sum_{\nu=0}^{d} p_\nu \left( z \frac{d}{dz} \right) \left( f(q^\nu z) \right) = P(0,1) + Q \left( z \frac{d}{dz} \right) \left( z f(z) \right),$$

(1.22)

из которого следует, что при любых $\alpha \in \mathbb{K}^*$ и $s \geqslant \deg p_d(x)$ число $f^{(s)}(\alpha)$ линейно выражается через 1, $f^{(\sigma)}(\alpha), 0 \leqslant \sigma < \deg p_d(x)$, и $f^{(\sigma)}(q^{-\nu}\alpha), 1 \leqslant \nu \leqslant d,$ $\sigma \geqslant 0$. Следовательно, каковые бы ни были числа $\beta_1, \ldots, \beta_l \in \mathbb{K}^*, s \in \mathbb{Z}_{>0}, найдется числа $\alpha_j$ и $s_{j,k}$, для которых выполненя условия теоремы 1.2, такие, что $f^{(\sigma)}(\beta_j), 1 \leqslant j \leqslant l, 0 \leqslant \sigma \leqslant s$, линейно выражаются через 1, $f^{(\sigma)}(\alpha_j q^k), 1 \leqslant j \leqslant m, 0 \leqslant k < d_0, 0 \leqslant \sigma < s_{j,k}$. Тогда соответствие

$$\eta_0 + \sum_{j=1}^{l} \sum_{\sigma=0}^{s} \eta_{j,\sigma} f^{(\sigma)}(\beta_j) = 0$$

можно переписать в виде

$$\widetilde{\eta}_0 + \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \sum_{s_{j,k}-1}^{\sigma=0} \widetilde{\eta}_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0,$$

где $\widetilde{\eta}_0, \widetilde{\eta}_{j,k,\sigma}$ являются определенными линейными комбинациями $\eta_0, \eta_{j,\sigma}$. Поэтому из теоремы 1.2 следует, что коэффициенты $\eta_0, \eta_{j,\sigma}$ должны удовлетворять системе линейных уравнений $\widetilde{\eta}_0 = \widetilde{\eta}_{j,k,\sigma} = 0$. Другими словами, все нервиальные линейные соотношения между значениями функции $f(z)$ и ее производных в точках поля $\mathbb{K}$ являются следствием уравнения (1.22).

Наконец, в следующей теореме мы обобщаем теорему 1 работы [12] в случае произвольного поля алгебраических чисел. Для этого рассмотрим целую функцию

$$h(z) = \prod_{n=1}^{\infty} \left( 1 - \frac{1}{q^n} \right) \left( 1 + \frac{z}{q^n} + \frac{1}{q^{2n}} \right), \quad z \in \mathbb{C}_w.$$

ТЕОРЕМА 1.3. Пусть $a_1, \ldots, a_m \in \mathbb{K} - различные числа, удовлетворющие следующим двум условиям:

(i) $a_j \neq \pm 2$ npu $1 \leqslant j \leqslant m$;

(ii) $q^n(a_j q^n - a_k)(a_k q^n - a_j) \neq (q^{2n}-1)^2$ npu $1 \leqslant j, k \leqslant m$ и $n \in \mathbb{Z} \setminus \{0\}$.

Пусть $s_1, \ldots, s_m \in \mathbb{Z}_{>0}$. Положим

$$\alpha = \frac{4s+1}{24s^2},$$

(1.23)

$$\gamma = \begin{cases} \frac{551}{2400} - \frac{289}{900\pi^2} - Z(4,1) & \text{npu } m=1, s_1=2, \\ \frac{4s+3}{6(2s+1)^2} + Z(2m+2,2s+1) + Z(2m+2,2s+2) & \text{unaче}; \end{cases}$$

(1.24)

здесь $s = \sum_{j=1}^{m} s_j$. Если выполено

$$\lambda < \frac{2/3 + \alpha}{2/3 - \gamma},$$

зде $\lambda$ определяно в (1.1), мо числа 1, $h^{(\sigma)}(a_j)$, $1 \leq j \leq m$, $0 \leq \sigma < s_j$, линейное независимый над $\mathbb{K}$. Более того, для любого $\varepsilon > 0$ существует полоэсимельная постоянная $H_0 = H_0(q, \lambda, m, a_j, s_j, \varepsilon)$ макая, что для любой вектора $\bar{\eta} = (\eta_0, \eta_{j,\sigma}) \in \mathbb{K}^{1+s} \setminus \{\overline{0}\}$ выполено

$$\left| \eta_0 + \sum_{j=1}^{m} \sum_{\sigma=0}^{s_j-1} \eta_{j,\sigma} h^{(\sigma)}(a_j) \right|_w \geq |\bar{\eta}|_w \exp\left(-(C_0 + \varepsilon)(\log H)^3/2\right),$$

зде $H = \max\{H(\bar{\eta}); H_0\}$,

$$C_0 = \frac{(2/3 + \alpha)\lambda^{3/2} \log |q|_w}{\left((2/3 + \alpha - (2/3 - \gamma)\lambda\right) \log H(q)\right)^{3/2}}.$$

В случае $\mathbb{K} = \mathbb{Q}$ и $q \in \mathbb{Z}$ качественная часть утверждения теоремы 1.3 доказана Безиваном [12]; однако, поскольку Безиван вместе $h(z)$ рассматривает функцию $h(z)/h(0)$, начиная $a_j$ в [12] налагается дополнительное ограничение: $a_j \neq 0$.

В частности, для мерomorphной функции

$$S(z) = \frac{h'(z)}{h(z)} = \sum_{n=1}^{\infty} \frac{q^n}{q^{2n} + q^n z + 1}$$

получаем следующий результат, частично обобщаются следующие 1 работы [12] (где выполнение неравенства (1.26) требуется лишь при $n \neq 0$).

Следствие 1.5. Допустим, что выполено неравенство

$$\lambda < \frac{5475\pi^2}{3147\pi^2 + 2312 + 7200\pi^2 Z(4,1)} = 1.31441259 \ldots,$$

зде $\lambda$ определено в (1.1). Тогда для любого $a \in \mathbb{K}$ макое, что при $n \in \mathbb{Z}$ выполено

$$q^n a^2 \neq (q^n + 1)^2,$$

имеем $S(a) \notin \mathbb{K}$. Более того, для любого $\varepsilon > 0$ существуют полоэсимельная постоянная $H_0 = H_0(q, \lambda, a, \varepsilon)$ макая, что для любого числа $\theta \in \mathbb{K}$ справедливо неравенство

$$|S(a) - \theta|_w \geq \exp\left(-(C_0 + \varepsilon)(\log H)^3/2\right),$$

зде $H = \max\{H(\theta); H_0\}$,

$$C_0 = \frac{1314(50\pi^2\lambda)^{3/2} \log |q|_w}{\left((5475\pi^2 - (3147\pi^2 + 2312 + 7200\pi^2 Z(4,1))\lambda\right) \log H(q)\right)^{3/2}}.$$

ЗАМЕЧАНИЕ 1.5. Функция $S(z)$ выражается через $q$-логарифм $L_q(z)$ с помощью формулы

$$S\left(-\left(z + \frac{1}{z}\right)\right) = \frac{z}{z^2 - 1}\left(L_q(z) - L_q\left(\frac{1}{z}\right)\right),$$

позному если $q$ удовлетворяет условию (1.25), то при любом $\alpha \in \mathbb{K}^*$ такom, что $\alpha^2 \notin q^{\mathbb{Z}}$, имеем

$$L_q(\alpha) - L_q\left(\frac{1}{\alpha}\right) \notin \mathbb{K}.$$

Остальная часть настоящего работы устройства следующим образом. В §2 доказывается неокторое tijdесство для разностных операторов, используем в дальнейшем. В §3 мы, следуя конструкции Bezivaha, определляем вспомогательные многочлены и доказываем ряд их свойств, которые использоваются для доказательства теorem 1.1–1.3. В §4 мы доказываем результат о необходимости вспомогательных многочленов, который, наряду с аппроксимацииной леммой, доказанной в §5, позволяет получить количественные результаты (см. [6, замечание 8]). Поскольку все теоремы доказываются по одной схeme, мы будем проводить рассужждение для произвольных многочленов $P(x,y)$ и $Q(x)$; в том случае, когда использоваться специальные свойства этих многочленов, это указывает явно (в частности, для удобства эти условия включены в формирование основных промежуточных результатов; см. предложения 3.1, 3.2, 3.6). Накониц, в §6 мы доказываем теоремы 1.1–1.3, а также следствия 1.1, 1.3 (остальные следующие непосредственно следует из соответствующих теorem).

§2. Разности операторы

Обозначит через $\mathcal{B}$ оператор сдвига по $n$, действующий на произвольную функцию $\xi(n)$ целого аргумента $n$ по правилау

$$\mathcal{B}\left(\xi(n)\right) = \xi(n - 1).$$

При этом если $\xi(n)$ определялено при $n \geqslant n_0$, то $\mathcal{B}\left(\xi(n)\right)$ определяено при $n \geqslant n_0 + 1$. Отметим, что мы резервируем $n$ как имя аргумента функции; если $\xi(n)$ зависит также от других аргументов, то они рассматриваются как параметры.

При $a \in \mathbb{F}$, где $\mathbb{F}$ – произвольное поле, определям разностный оператор

$$\mathcal{D}_a = \mathcal{I} - a\mathcal{B},$$

где через $\mathcal{I}$ обозначает tijdесственное оператор, $\mathcal{I}\left(\xi(n)\right) = \xi(n)$. Заметим, что операторы (2.2) коммутируют между собой, а также с оператором $\mathcal{B}$, так что, например, справедливо tijdесвою

$$\mathcal{B}\left(\mathcal{D}_a\left(\xi(n)\right)\right) = \mathcal{D}_a\left(\xi(n - 1)\right).$$

В дальнейшем мы будем неоднократно пользоваться этим, неотмечая особо.

Известно, что для любого $a \neq 0$ и для произвольного многочлена $p(x) \in \mathbb{F}[x]$ степени не выше $t \in \mathbb{Z}_{\geqslant 0}$ выполнен tijdесвою

$$\mathcal{D}_a^{t+1}(p(n)a^n) = 0, \quad n \in \mathbb{Z}.$$

Легко видеть, что для произвольных $a$ и $b \neq 0$ справедливо тожество

$$\mathcal{D}_a\left(b^n \xi(n)\right) = b^n \mathcal{D}_{ab^{-1}}\left(\xi(n)\right).$$

Следующое свойство операторов $\mathcal{D}_a$ является дискретным аналогом правила Лейбница дифференцирования произведения.

Лемма 2.1. При $k \in \mathbb{Z}_{\geqslant 0}$ имеем место модесство

$$\mathcal{D}_a^k\left(\eta(n)\xi(n)\right) = \sum_{\nu=0}^{k} \binom{k}{\nu} a^\nu \mathcal{D}_1^\nu\left(\eta(n)\right) \mathcal{D}_a^{k-\nu}\left(\xi(n-\nu)\right).$$

Доказательство. При $k = 0$ утверждение тривиально. При $k = 1$ такжество имеет вид

$$\mathcal{D}_a\left(\eta(n)\xi(n)\right) = \eta(n) \mathcal{D}_a\left(\xi(n)\right) + a \mathcal{D}_1\left(\eta(n)\right) \xi(n-1)$$

и проверяется неосредственно.

Если такоество доказано для $k - 1$ вместе $k$, то имеем

$$\mathcal{D}_a^k\left(\eta(n)\xi(n)\right) = \mathcal{D}_a\left(\sum_{\nu=0}^{k-1} \binom{k-1}{\nu} a^\nu \mathcal{D}_1^\nu\left(\eta(n)\right) \mathcal{D}_a^{k-1-\nu}\left(\xi(n-\nu)\right)\right)$$

$$= \sum_{\nu=0}^{k-1} \binom{k-1}{\nu} a^\nu \mathcal{D}_a\left(\mathcal{D}_1^\nu\left(\eta(n)\right) \mathcal{D}_a^{k-1-\nu}\left(\xi(n-\nu)\right)\right)$$

$$= \sum_{\nu=0}^{k-1} \binom{k-1}{\nu} a^\nu \left(\mathcal{D}_1^\nu\left(\eta(n)\right) \mathcal{D}_a^{k-1-\nu}\left(\xi(n-1-\nu)\right)\right)$$

$$= \sum_{\nu=0}^{k} \binom{k}{\nu} a^\nu \mathcal{D}_1^\nu\left(\eta(n)\right) \mathcal{D}_a^{k-1-\nu}\left(\xi(n-\nu)\right).$$

Лемма доказана.

Индивидуой по $\ell$ из леммы 2.1 получаем следующее утверждение.

Лемма 2.2. При $k_1, \ldots, k_\ell \in \mathbb{Z}_{\geqslant 0}$ имеем место.modесство

$$\mathcal{D}_{a_1}^{k_1} \ldots \mathcal{D}_{a_\ell}^{k_\ell}\left(\eta(n)\xi(n)\right) = \sum_{\nu_1=0}^{k_1} \ldots \sum_{\nu_\ell=0}^{k_\ell} \prod_{j=1}^{\ell} \binom{k_j}{\nu_j} a_{\nu_j}^{\nu_j} \cdot \mathcal{D}_1^{\nu_1+\cdots+\nu_\ell}\left(\eta(n)\right)$$

$$\times \mathcal{D}_{a_1}^{k_1-\nu_1} \ldots \mathcal{D}_{a_\ell}^{k_\ell-\nu_\ell}\left(\xi(n-\nu_1-\cdots-\nu_\ell)\right).$$

В частности, если $\eta(n)$ – многочлен степени не выше $t$, то суммирование достаточно проводить только по тем $\nu_j$, которые удовлетворяют неравенству $\nu_1 + \cdots + \nu_\ell \leq t$.

§ 3. Конструкция вспомогательных многочленов

Фиксируем числа $m \in \mathbb{Z}_{>0}$, $d_0 \in \mathbb{Z}_{\geqslant d}$, $\alpha_j \in \mathbb{C}_w^*$, $1 \leqslant j \leqslant m$, и $s_{j,k} \in \mathbb{Z}_{>0}$, $1 \leqslant j \leqslant m$, $0 \leqslant k < d_0$. Кроме того, при $1 \leqslant j \leqslant m$ положим

$$s_j = \max_{0 \leqslant k < d_0} s_{j,k}.$$

Через $\bar{x}$ обозначим вектор переменных: $\bar{x} = (x_0, \bar{x}_1) = (x_0, x_{j,k}, \sigma)$, где индексы меняются в пределах $1 \leqslant j \leqslant m$, $0 \leqslant k < d_0$, $0 \leqslant \sigma < s_{j,k}$.

Определим последовательности многочленов

$$u_n = u_n(z, \bar{x}) = \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_{j,k}-1} \sigma! \binom{n}{\sigma} (\alpha_j z^k)^{n-\sigma} x_{j,k,\sigma} \in \mathbb{C}_w[z, \bar{x}], \quad n \in \mathbb{Z}_{\geqslant 0},$$

(3.1)

$$v_n = v_n(z, \bar{x}) = \Pi_n(z) \left(x_0 + \sum_{k=0}^{n} \frac{u_k(z, \bar{x})}{\Pi_k(z)}\right) \in \mathbb{C}_w[z, \bar{x}], \quad n \in \mathbb{Z}_{\geqslant 0},$$

(3.2)

где $\Pi_n(z)$ определяны в (1.2). Легко видеть, что $v_n$ удовлетворяют рекуррентному соотношению

$$v_0(z, \bar{x}) = x_0 + u_0(z, \bar{x}),$$

(3.3)

$$Q(n)v_n(z, \bar{x}) = P(n,z^n)v_{n-1}(z, \bar{x}) + Q(n)u_n(z, \bar{x}), \quad n \geqslant 1.$$

Наконец, при $n \in \mathbb{Z}_{>0}$ рассмотрим определитель Ганкеля

$$V_n = V_n(z, \bar{x}) = \det(v_{i+j})_{i,j=0}^{n-1} \in \mathbb{C}_w[z, \bar{x}].$$

Настоящий параметр посыщен доказательству неокторых свойств определителей $V_n$.

3.1. Оценка $|V_n(q, \omega)|_w$. В этом пункте мы будем предполагать, что многочлен $P(x,y)$ удовлетворяет условиям (a) теоремы 1.2, т. е.

$$P(x,y) = p_d y^d + \sum_{\nu=0}^{d-1} p_\nu(x) y^\nu, \quad p_d \in \mathbb{K}^*.$$

Положим

$$s' = \begin{cases} s - 1/d, & если P(x,y) = p_d y^d, \\ s & инчае, \end{cases}$$

где $s$ определяно в (1.8).

При $1 \leqslant j \leqslant m$, $\nu \in \mathbb{Z}$ ведем разностный оператор

$$\mathcal{A}_{\nu,j} = \mathcal{D}_{\alpha_j q^\nu},$$

где операторы $\mathcal{D}_a$ определяны в (2.2). В силу (2.4) при $\sigma \in \mathbb{Z}$ справедливо тожество

$$\mathcal{A}_{\nu,j} \left(q^{\sigma n} \xi(n)\right) = q^{\sigma n} \mathcal{A}_{\nu-\sigma,j} \left(\xi(n)\right).$$

7 Серия математическая, т. 75, № 1

При $l \in \mathbb{Z}_{\geqslant 0}$, $n \geqslant (s + mh)l + m \sum_{k=0}^{l-1} \lfloor kg_1 \rfloor$, где $h$ и $g_1$ определяны равенствами (1.15) и (1.16), положим

$$v_{l,n}(\bar{x}) = \prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{s_j+h+\lfloor kg_1 \rfloor} \left(v_n(q, \bar{x})\right).$$

Здесь и всюду далее под выражением вида $\prod_{j=1}^{\ell} R_j(\xi(n))$, где $R_j$ – разностные операторы, мы пониваем $(\prod_{j=1}^{\ell} R_j)(\xi(n))$.

Лемма 3.1. Пусть $l > d_0$, $\bar{\omega} = (\omega_0, \omega_{j,k,\sigma}) \in \mathbb{C}_w^{1+\sum_{j=1}^{m} \sum_{k=0}^{d_0-1} s_j,k}$. Допустим, что при $0 \leqslant \nu < l$, $n \geqslant (s + mh)\nu + m \sum_{k=0}^{\nu-1} \lfloor kg_1 \rfloor$ справедливо неравенство

$$|v_{\nu,n}(\bar{\omega})|_w \leqslant (n+1)^{\nu g_1}|q|_w^{-\nu n+s' \nu^2/2+mg_1\nu^3/6+an+b}$$

с некоторыми пологистельными постояниями $a$, $b$, не зависящими от $\nu$, $n$. Тогда при $n \geqslant (s + mh)l + m \sum_{k=0}^{l-1} \lfloor kg_1 \rfloor$ выполняно

$$|v_{l,n}(\bar{\omega})|_w \leqslant (n+1)^{lg_1}|q|_w^{-ln+s' l^2/2+mg_1l^3/6+an+b+a'+c' g_1 l}$$

с некоторой пологистельной постояной $c'$, зависящей молью от чисел $q$, $m$, $\alpha_j$, $d_0$, $s_{j,k}$ и многочленов $P(x,y)$, $Q(x)$.

Доказательство. Через $c_1, c_2, \ldots$ будем обозначать в доказательстве положительные постоянные, зависимости только от чисел $q$, $m$, $\alpha_j$, $d_0$, $s_{j,k}$ и многочленов $P(x,y)$, $Q(x)$. Кроме того, для краткости мы будем записывать $v_n$ и $v_{\nu,n}$ вместе $v_n(q, \bar{\omega})$ и $v_{\nu,n}(\bar{\omega})$.

Из (2.3), (3.1) и неравенства $l \geqslant d_0$ следует (полагаем, что $u_n$ определены с помощью (3.1) при всех целых $n$) соответствие

$$\prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1-k,j}^{s_j+h+\lfloor kg_1 \rfloor} \left(Q(n)u_n(q, \bar{\omega})\right) = 0, \quad n \in \mathbb{Z},$$

позному из (3.3) при $n \geqslant (s + mh)l + m \sum_{k=0}^{l-1} \lfloor kg_1 \rfloor$ получаем

$$\prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1-k,j}^{s_j+h+\lfloor kg_1 \rfloor} \left(Q(n+1)v_{n+1}-P(n+1, q^{n+1})v_n\right) = 0.$$

Учитывая (3.5), последнее соотношение можно переписать в виде

$$p_d v_{l,n} = q^{-d(n+1)} \prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1-k,j}^{s_j+h+\lfloor kg_1 \rfloor} \left(Q(n+1)v_{n+1}\right)$$

$$-\sum_{\nu=1}^{d} q^{-\nu(n+1)} \prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1+\nu-d-k,j}^{s_j+h+\lfloor kg_1 \rfloor} \left(p_{d-\nu}(n+1)v_n\right).$$

Оценим каждое слагаемое правой части.

Пусть $1 \leqslant \nu \leqslant d$. Сначала оценим

$$\left| \prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1+\nu-d-k,j}^{s_j+h+\lfloor kg_1 \rfloor} \left( p_{d-\nu}(n+1)v_n \right) \right|_w$$

$$= \left| \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{s_j+h+\lfloor (k+\nu)g_1 \rfloor} \left( p_{d-\nu}(n+1)v_n \right) \right|_w$$

при $n \geqslant (s+mh)(l-\nu)+m \sum_{k=0}^{l-1} \lfloor kg_1 \rfloor$, если $p_{d-\nu}(x) \neq 0$ (в этом случае $s' = s$). Поскольку $\deg p_{d-\nu}(x) \leqslant \lfloor \nu g_1 \rfloor$, то с помощью леммы 2.2 получаем

$$\prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{s_j+h+\lfloor (k+\nu)g_1 \rfloor} \left( p_{d-\nu}(n+1)v_n \right)$$

$$= \sum_{\nu_k,j} \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} \binom{s_j+h+\lfloor (k+\nu)g_1 \rfloor}{\nu_k,j} \left( \alpha_j q^{d_0-1-d-k} \right)^{\nu_k,j} \cdot D_1^N \left( p_{d-\nu}(n+1) \right)$$

$$\times \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{\lfloor (k+\nu)g_1 \rfloor-\lfloor kg_1 \rfloor-\nu_k,j} \left( v_{l-\nu,n-N} \right),$$

где суммирование производится по всем наборам чисел $\nu_k,j \in \mathbb{Z}_{\geqslant 0}$, $0 \leqslant k \leqslant l-\nu-1$, $1 \leqslant j \leqslant m$, удовлетворяющих неравенству $N := \sum_{k,j} \nu_k,j \leqslant \lfloor \nu g_1 \rfloor$.

Заметим, что если для последовательности $\xi(n) \in \mathbb{C}_w$ при $n \geqslant n_0$ выполено неравенство $|\xi(n)|_w \leqslant \eta(n)$, то для произвольного $a \in \mathbb{C}_w$ при $n \geqslant n_0 + 1$ справедливо

$$|\mathcal{D}_a(\xi(n))|_w \leqslant \mathcal{D}_{-|a|_w}(\eta(n)) \leqslant (1+|a|_w) \max\{\eta(n); \eta(n-1)\}.$$

Учитывая условия леммы и соответствия (2.4), (3.8), имеем

$$\left| \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{\lfloor (k+\nu)g_1 \rfloor-\lfloor kg_1 \rfloor-\nu_k,j} \left( v_{l-\nu,n-N} \right) \right|_w$$

$$\leqslant \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} \mathcal{D}_{-|\alpha_j q^{d_0-1-d-k}|_w} \left((n+1)^{(l-\nu)g_1}\right)$$

$$\times |q|_w^{-(l-\nu)(n-N)}+s(l-\nu)^2/2+mg_1(l-\nu)^3/6+an+b$$

$$= |q|_w^{-(l-\nu)(n-N)}+s(l-\nu)^2/2+mg_1(l-\nu)^3/6+an+b$$

$$\times \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} \mathcal{D}_{-|\alpha_j|_w|q|_w^{l-\nu-a+d_0-1-d-k}} \left((n+1)^{(l-\nu)g_1}\right)$$

$$\leqslant (n+1)^{(l-\nu)g_1}|q|_w^{-(l-\nu)(n-N)}+s(l-\nu)^2/2+mg_1(l-\nu)^3/6+an+b$$

$$\times \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} \left( 1+|\alpha_j|_w|q|_w^{l-\nu-a+d_0-1-d-k} \right)^{\lfloor (k+\nu)g_1 \rfloor-\lfloor kg_1 \rfloor}.$$

Поскольку

$$\sum_{k=0}^{l-\nu-1} (l - \nu - k) (\lfloor(k + \nu)g_1 \rfloor - \lfloor kg_1 \rfloor) = \sum_{k=\nu}^{l-1} (l - k) \lfloor kg_1 \rfloor - \sum_{k=0}^{l-\nu-1} (l - \nu - k) \lfloor kg_1 \rfloor$$

$$= \nu \sum_{k=0}^{l-\nu-1} \lfloor kg_1 \rfloor + \sum_{k=l-\nu}^{l-1} (l - k) \lfloor kg_1 \rfloor - \sum_{k=0}^{l-\nu-1} (l - k) \lfloor kg_1 \rfloor \leqslant \nu g_1 \sum_{k=0}^{l-1} k \leqslant \frac{\nu g_1 l^2}{2},$$

$$\sum_{k=0}^{l-\nu-1} (\lfloor(k + \nu)g_1 \rfloor - \lfloor kg_1 \rfloor) = \left( \sum_{k=l-\nu}^{l-1} - \sum_{k=0}^{\nu-1} \right) \lfloor kg_1 \rfloor \leqslant \nu lg_1,$$

то выполнен неравенство

$$\prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} (1 + |\alpha_j|_w |q|_w^{l-\nu-a+d_0-1-d-k})^{\lfloor(k+\nu)g_1 \rfloor - \lfloor kg_1 \rfloor} \leqslant |q|_w^{mg_1\nu l^2/2+c_1g_1l},$$

постому имеем

$$\left| \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{\lfloor(k+\nu)g_1 \rfloor - \lfloor kg_1 \rfloor - \nu_k,j} (v_{l-\nu,n-N}) \right|_w$$

$$\leqslant (n+1)^{(l-\nu)g_1} |q|_w^{-(l-\nu)n+s(l-\nu)^2/2+mg_1l^3/6+an+b+c_2g_1l}.$$

Учитывая неравенство

$$|\mathcal{D}_1^N (p_{d-\nu}(n+1))|_w \leqslant 2^N c_3(n+1)^{\nu g_1},$$

из соответствии (3.7) получаем

$$\left| \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} A_{d_0-1-d-k,j}^{s_j+h+\lfloor(k+\nu)g_1 \rfloor} (p_{d-\nu}(n+1)v_n) \right|_w$$

$$\leqslant c_3(n+1)^{lg_1} |q|_w^{-(l-\nu)n+s(l-\nu)^2/2+mg_1l^3/6+an+b+c_2g_1l}$$

$$\times \prod_{k=0}^{l-\nu-1} \prod_{j=1}^{m} (1+2|\alpha_j|_w |q|_w^{d_0-1-d-k})^{s_j+h+\lfloor(k+\nu)g_1 \rfloor}$$

$$\leqslant (n+1)^{lg_1} |q|_w^{-(l-\nu)n+s(l-\nu)^2/2+mg_1l^3/6+an+b+c_2g_1l+c_4}.$$

Поэтому, учитывая (2.4) и (3.8), при $n \geqslant (s+mh)l+m \sum_{k=0}^{l-1} \lfloor kg_1 \rfloor$ окончательно имеем

$$\left| q^{-\nu(n+1)} \prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1+\nu-d-k,j}^{s_j+h+\lfloorkg_1 \rfloor} (p_{d-\nu}(n+1)v_n) \right|_w$$

$$\leqslant |q|_w^{-\nu n} \prod_{k=0}^{l-1} \prod_{j=1}^{m} D_{-|\alpha_j|_w |q|_w^{d_0-1+\nu-d-k}} ((n+1)^{lg_1}$$

$$\times |q|_w^{-(l-\nu)n+s(l-\nu)^2/2+mg_1l^3/6+an+b+c_2g_1l+c_4})$$

$$= |q|_w^{-ln+s(l-\nu)^2/2+mg_1l^3/6+an+b+c_2g_1l+c_4}$$

$$\times \prod_{k=0}^{\nu-1} \prod_{j=1}^{m} D_{-|\alpha_j|_w}|q|_w^{d_0-1+l-a-d-k}((n+1)^{lg_1})$$

$$\leqslant (n+1)^{lg_1}|q|_w^{-ln+sl^2/2+mg_1l^3/6+an+b+c_5g_1l+c_5}$$

(в последнем перехождение мы учили, что $h \leqslant dg_1$).

Аналогично получаем

$$\left| q^{-d(n+1)} \prod_{k=0}^{l-1} \prod_{j=1}^{m} A_{d_0-1-k,j}^{s_j+h+\lfloor kg_1 \rfloor} (Q(n+1)v_{n+1}) \right|_w$$

$$\leqslant |q|_w^{-l(n+1)+s'(l-d)^2/2+mg_1l^3/6+a(n+1)+b+c_6g_1l+c_6}$$

$$\times \prod_{k=0}^{d-1} \prod_{j=1}^{m} D_{-|\alpha_j|_w}|q|_w^{d_0-1+l-a-d-k}((n+2)^{lg_1})$$

$$\leqslant (n+2)^{lg_1}|q|_w^{-ln+s'l^2/2+mg_1l^3/6+an+b+a+c_7g_1l+c_7}$$

$$\leqslant (n+1)^{lg_1}|q|_w^{-ln+s'l^2/2+mg_1l^3/6+an+b+a+c_8g_1l+c_8}.$$

Учитывая (3.6), получаем требуемое. Лемма доказана.

Лемма 3.2. Пусть $\bar{\omega} = (\omega_0,\bar{\omega}_1) = (\omega_0,\omega_{j,k},\sigma) \in \mathbb{C}_w^{1+\sum_{j=1}^m \sum_{k=0}^{d_0-1} s_{j,k}}$ удовлетворяет условию

$$\omega_0 + \sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{s_{j,k}-1}^{\sigma=0} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0.$$

Тогда при $l \geqslant 0$, $n \geqslant (s+mh)l + m \sum_{k=0}^{l-1}\lfloor kg_1 \rfloor$ справедливо неравенство

$$|v_{l,n}(\bar{\omega})|_w \leqslant |\bar{\omega}_1|_w|q|_w^{-ln+s'l^2/2+mg_1l^3/6+c(n+1)}$$

с некоторой полястельной построенной $c$, зависящей molъко от чисел $q$, $m$, $\alpha_j$, $d_0$, $s_{j,k}$ и многочленов $P(x,y)$, $Q(x)$.

Доказательство. Из (3.1) следует, что

$$\sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{s_{j,k}-1}^{\sigma=0} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = \sum_{n=0}^{\infty} \frac{u_n(q,\bar{\omega})}{\Pi_n(q)},$$

позному из (3.2) получаем

$$v_n(q,\bar{\omega}) = -\sum_{k=n+1}^{\infty} \frac{u_k(q,\bar{\omega})}{\prod_{j=n+1}^k P(j,q^j)/Q(j)}.$$

В силу (3.1) при всех $n \in \mathbb{Z}_{>0}$ выполнен неравенство $|u_n(q,\bar{\omega})|_w \leqslant |\bar{\omega}_1|_w c_0^n$ с некоторой построенной $c_0 > 1$, поэтому из (3.9) при $n \geqslant 0$ получаем

$$|v_n(q,\bar{\omega})|_w \leqslant \sum_{k=n+1}^{\infty} \frac{c_1|\bar{\omega}_1|_w c_0^k}{(2c_0)^{k-n}} = c_1|\bar{\omega}_1|_w c_0^n$$

с некоторой построенной $c_1 > 0$.

Использову (3.8), получаем, что при $0 \leqslant \nu \leqslant d_0$ и $n \geqslant (s+mh)\nu + m\sum_{k=0}^{\nu-1} \lfloor kg_1 \rfloor$ выполнение

$$|v_{\nu,n}(\bar{\omega})|_w \leqslant |\bar{\omega}_1|_w(n+1)^{\nu g_1}|q|_w^{-\nu n+s' \nu^2/2+mg_1\nu^3/6+an+a}$$

с некоторой положительной постоянной $a$. С помощью индукции по $l$ из элеммы 3.1 получаем

$$|v_{l,n}(\bar{\omega})|_w \leqslant |\bar{\omega}_1|_w(n+1)^{lg_1}|q|_w^{-ln+s' l^2/2+mg_1 l^3/6+an+a+\sum_{k=1}^{l}(a+c'+c' g_1 k)},$$

где $c' > 0$ – постоянная леммы 3.1. Учитывая неравенство $(s+mh)l + m\sum_{k=0}^{l-1} \lfloor kg_1 \rfloor \leqslant n$, получаем требуемое. Лемма доказана.

Предложение 3.1. Пусить $\bar{\omega} = (\omega_0,\bar{\omega}_1) = (\omega_0,\omega_{j,k,\sigma}) \in \mathbb{C}_w^{1+\sum_{j=1}^m \sum_{k=0}^{d_0-1} s_{j,k}}$ удовлетворяем условию

$$\omega_0 + \sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{s_j,k}=1 \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0.$$

Если $p_d(x)=p_d \in \mathbb{K}^*$, то для определения Ганкеля (3.4) при $n \to \infty$ справедлива асимптотическая оценка (работерная no $\bar{\omega}$)

$$|V_n(q,\bar{\omega})|_w \leqslant \begin{cases} |\bar{\omega}_1|_w^n |q|_w^{-\alpha n^3+O(n^2)}, & \text{ если } g_1=0, \\ |\bar{\omega}_1|_w^n |q|_w^{-c_1 n^{5/2}+O(n^2)}, & \text{ если } g_1>0, \end{cases}$$

вдede $\alpha$, $g_1$ и $c_1$ определяны в (1.9), (1.16) и (1.20) соответственно.

Доказательство. При $0 \leqslant i \leqslant n-1$ положим

$$l_i=\max\left\{l \in \mathbb{Z}_{\geqslant 0}: (s+mh)l+m\sum_{k=0}^{l-1} \lfloor kg_1 \rfloor \leqslant i\right\}.$$

Тогда имеем

$$V_n(q,\bar{\omega})=\det\left(v_{l_i,i+j}(\bar{\omega})\right)_{i,j=0}^{n-1},$$

поскольку последний определитель получается из $V_n(q,\bar{\omega})$ с помощью элементарных преобразований над строками. Учитывая lemmy 3.2, получаем

$$|V_n(q,\bar{\omega})|_w \leqslant n! \max_{\sigma \in \mathfrak{S}_n} \prod_{i=0}^{n-1}|v_{l_i,i+\sigma(i)}(\bar{\omega})|_w$$

$$\leqslant |\bar{\omega}_1|_w^n |q|_w^{\max_{\sigma \in \mathfrak{S}_n} \sum_{i=0}^{n-1}(-l_i(i+\sigma(i))+s' l_i^2/2+mg_1 l_i^3/6)+O(n^2)},$$

где $\mathfrak{S}_n$- группа подстановок множества $\{0,1,\ldots,n-1\}$.

Поскольку последовательность $l_i$ неубывающая, то из перестановочного неравенства (см. [13, теорема 368]) следует, что максимум в правой части (3.10) достигается на подстановке $\sigma(i)=n-1-i$. Если $g_1=0$, то $l_i=i/s+O(1)$ и

$$\sum_{i=0}^{n-1}\left(-(n-1)l_i+\frac{s' l_i^2}{2}\right)=-\alpha n^3+O(n^2).$$

Если $g_1 > 0$, то $l_i = \sqrt{\frac{2i}{mg_1}} + O(1)$ и

$$\sum_{i=0}^{n-1} \left( -(n-1) l_i + \frac{sl_i^2}{2} + \frac{mg_1 l_i^3}{6} \right) = -\frac{8}{15} \sqrt{\frac{2}{mg_1}} n^{5/2} + O(n^2).$$

С учетом (3.10) получаем требуемое. Предложение доказано.

3.2. Факторизация $V_n$. Часть I. В этом пункте мы предполагаем, что многочлены $p_0(x) = p_0$ и $Q(x)$ не зависит от $x$; без потери общности будем считать, что $Q(x) = 1$. Положим

$$\delta_0 = \min \{1 \leqslant \nu \leqslant d \mid p_\nu(x) \neq 0\}, \quad s'' = s + \varepsilon_0 + \frac{1-\varepsilon_0}{\delta_0},$$

где $s$ и $\varepsilon_0$ определяны в (1.8) и (1.18) соответственно.

Для $\nu \in \mathbb{Z}$, $0 \leqslant j \leqslant m$ определям разностный оператор

$$A_{\nu,j} = \begin{cases} D_{p_0 z^\nu} & \text{при } j = 0, \\ D_{\alpha_j z^\nu} & \text{при } 1 \leqslant j \leqslant m, \end{cases}$$

где операторы $D_a$ определены в (2.2). Заметим, что если $p_0 = 0$, то $A_{\nu,0} = I$. В силу тождества (2.4) при $\sigma \in \mathbb{Z}$ справедливо

$$A_{\nu,j} \left(z^{\sigma n} \xi(n)\right) = z^{\sigma n} A_{\nu-\sigma,j} (\xi(n)).$$

(3.11)

При $l \in \mathbb{Z}_{\geqslant 0}$, $n \geqslant (s + \varepsilon_0)l + (m + \varepsilon_0) \sum_{k=0}^{l-1} \lfloor kg_2 \rfloor$, где $g_2$ определяено равенством (1.17), положим

$$v_{l,n} = v_{l,n}(z, \bar{x}) = \prod_{k=0}^{l-1} \prod_{j=0}^m A_{k,j}^{s_j+\lfloor kg_2 \rfloor} (v_n) \in \mathbb{C}_w[\bar{x}][z], \quad s_0 := 1.$$

Для формального ряда Лорана $\xi(z) = \sum_{\nu \in \mathbb{Z}} a_\nu z^\nu \neq 0$ будем обозначать через ord$_z \xi$ его порядок (по $z$):

$$\text{ord}_z \xi = \min \{ \nu \in \mathbb{Z} \mid a_\nu \neq 0 \}.$$

Кроме того, положим ord$_z 0 = +\infty$.

Лемма 3.3. При $l \in \mathbb{Z}_{\geqslant 0}$, $n \geqslant (s + \varepsilon_0)l + (m + \varepsilon_0) \sum_{k=0}^{l-1} \lfloor kg_2 \rfloor$ имеем

$$\text{ord}_z v_{l,n} \geqslant ln - s'' \binom{l+1}{2} - (m + \varepsilon_0) \sum_{k=0}^{l-1} (l-k) \lfloor kg_2 \rfloor - c$$

с некоторой постоянной $c > 0$, зависимости только от чисел $m, d_0, s_{j,k}$ и многолена $P(x,y)$.

Доказательство. Используем индукцию по $l$. При $l = 0$ утверждение тривиально.

Пусть $l \geqslant 1$. Допустим сначала, что $n \geqslant (s + \varepsilon_0)l + (m + \varepsilon_0) \sum_{k=0}^{l-1} \lfloor kg_2 \rfloor + 1 - \varepsilon_0$. Соотношение (3.3) можно переписать в виде

$$A_{0,0}(v_n) = \sum_{\nu=\delta_0}^d p_\nu(n)z^\nu n_{n-1} + u_n, \quad n \geqslant 1,$$

откуда получаем (при $n \geqslant (s + \varepsilon_0)l + (m + \varepsilon_0)\sum_{k=0}^{l-1} \lfloor kg_2 \rfloor + 1 - \varepsilon_0$)

$$v_{l,n} = \sum_{\nu=\delta_0}^{d} \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}\left(p_\nu(n)z^{\nu n}v_{n-1}\right) + \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}(u_n),$$

где штрих ознакомят, что при $k=0$ мы полагаем $s_0=0$. Следовательно,

$$\text{ord}_z v_{l,n} \geqslant \min\left\{\min_{\delta_0 \leqslant \nu \leqslant d} \text{ord}_z \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}\left(p_\nu(n)z^{\nu n}v_{n-1}\right);$$

$$\text{ord}_z \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}(u_n)\right\}. \tag{3.12}$$

В случае $p_0=0$ произведение по $j$ достаточно расматривать в пределах от 1 до $m$.

Заметим, что если для последовательности $\xi_n(z) \in \mathbb{F}((z))$, где $\mathbb{F}$ – некоторое поле, при $n \geqslant n_0$ выполено неравенство $\text{ord}_z \xi_n \geqslant an+b$ с некоторыми $a,b \in \mathbb{R}$ (не зависитми от $n$), то для любых $c \in \mathbb{F}$ и $\nu \in \mathbb{Z}$, $\nu \leqslant a$, при $n \geqslant n_0+1$ справедливо

$$\text{ord}_z D_{cz\nu}(\xi_n) \geqslant \min\{an+b; a(n-1)+b+\nu\} = a(n-1)+b+\nu. \tag{3.13}$$

Обозначим

$$u_{l,n} = \sum_{j=1}^{m} \sum_{l \leqslant k < d_0} \sum_{\sigma=0}^{s_j,k-1} \sigma!\binom{n}{\sigma}\left(\alpha_j z^k\right)^{n-\sigma}x_{j,k,\sigma}.$$

Если $l \geqslant d_0$, то $u_{l,n}=0$; кроме того, если $l < d_0$, то $\text{ord}_z u_{l,n} \geqslant ln+O(1)$. Поэтому с учетом (2.3), (3.1) и (3.13) получаем

$$\text{ord}_z \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}(u_n) = \text{ord}_z \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}(u_{l,n}) \geqslant ln-c.$$

Пусть $l \leqslant \nu \leqslant d$. Поскольку $\text{ord}_z\left(p_\nu(n)z^{\nu n}v_{n-1}\right) \geqslant \nu n \geqslant ln$ при $n \geqslant 1$, то с учетом (3.13) и неравенства $l \leqslant d$ имеем

$$\text{ord}_z \prod_{k=0}^{\prime} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}\left(p_\nu(n)z^{\nu n}v_{n-1}\right) \geqslant ln-c.$$

Пусть $\delta_0 \leqslant \nu < l$. Оценим сначала

$$\text{ord}_z \prod_{k=\nu} ^{l-1} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor kg_2 \rfloor}\left(p_\nu(n)z^{\nu n}v_{n-1}\right)$$

$$= \nu n + \text{ord}_z \prod_{k=0}^{l-\nu-1} \prod_{j=0}^{m} A_{k,j}^{s_j+\lfloor(k+\nu)g_2 \rfloor}\left(p_\nu(n)v_{n-1}\right) \tag{3.14}$$

при $n \geqslant 1 + (s + \varepsilon_0)(l - \nu) + (m + \varepsilon_0)\sum_{k=0}^{l-1} \lfloor kg_2 \rfloor$ (мы воспользовались равенством (3.11)). Учитывая лемму 2.2, получаем

$$\text{ord}_z \prod_{k=0}^{l-\nu-1} \prod_{j=0}^m A_{k,j}^{s_j+\lfloor(k+\nu)g_2 \rfloor}(p_\nu(n)v_{n-1})$$

$$\geqslant \min_{\nu_k,j} \left( \sum_{k,j} k\nu_k,j + \text{ord}_z \prod_{k,j} A_{k,j}^{\lfloor(k+\nu)g_2 \rfloor-\lfloor kg_2 \rfloor-\nu_k,j}(v_{l-\nu,n-1}-N) \right),$$

(3.15)

где минимум берется по всем наборам целых чисел $\nu_k,j \geqslant 0$, $0 \leqslant k \leqslant l-\nu-1$, $0 \leqslant j \leqslant m$, удовлетворяющих неравенству $N := \sum_{k,j}\nu_k,j \leqslant \lfloor\nu g_2 \rfloor$; если $p_0 = 0$, то индекс $j$ меняется в пределах $1 \leqslant j \leqslant m$.

Учитывая предположение индукции, повторным применением (3.13) получаем

$$\sum_{k,j} k\nu_k,j + \text{ord}_z \prod_{k,j} A_{k,j}^{\lfloor(k+\nu)g_2 \rfloor-\lfloor kg_2 \rfloor-\nu_k,j}(v_{l-\nu,n-1}-N)$$

$$\geqslant \sum_{k,j} k\nu_k,j + (l-\nu)\left( n-1-(m+\varepsilon_0)\sum_{k=0}^{l-\nu-1}(\lfloor(k+\nu)g_2 \rfloor-\lfloor kg_2 \rfloor)\right)$$

$$- s''\binom{l-\nu+1}{2} - (m+\varepsilon_0)\sum_{k=0}^{l-\nu-1}(l-\nu-k)\lfloor kg_2 \rfloor-c$$

$$+ \sum_{k=0}^{l-\nu-1}\left((m+\varepsilon_0)\binom{\lfloor(k+\nu)g_2 \rfloor-\lfloor kg_2 \rfloor}{\lfloor(k+\nu)g_2 \rfloor}-\sum_{j}\nu_k,j\right)k$$

$$= (l-\nu)n-s''\binom{l-\nu+1}{2} - (l-\nu)-(m+\varepsilon_0)\sum_{k=\nu}^{l-1}(l-k)\lfloor kg_2 \rfloor-c.$$

Позному с учетом (3.14) и (3.15) при

$$n \geqslant (s+\varepsilon_0)l+(m+\varepsilon_0)\sum_{k=0}^{l-1}\lfloor kg_2 \rfloor+1-\varepsilon_0$$

получаем

$$\text{ord}_z \prod_{k=0}^{l-1}' \prod_{j=0}^m A_{k,j}^{s_j+\lfloorkg_2 \rfloor}(p_\nu(n)z^{\nu n}v_{n-1})$$

$$= \text{ord}_z \prod_{k=0}' \prod_{j=0}^m A_{k,j}^{s_j+\lfloorkg_2 \rfloor}\left(\prod_{k=0}^{l-1}\prod_{j=0}^m A_{k,j}^{s_j+\lfloorkg_2 \rfloor}(p_\nu(n)z^{\nu n}v_{n-1})\right)$$

$$\geqslant l\left(n+\varepsilon_0-(s+\varepsilon_0)\nu-(m+\varepsilon_0)\sum_{k=0}^{\nu-1}\lfloor kg_2 \rfloor\right)-s''\binom{l-\nu+1}{2}-(l-\nu)$$

$$- (m+\varepsilon_0)\sum_{k=\nu}^{l-1}(l-k)\lfloor kg_2 \rfloor-c+\sum_{k=0}^{\nu-1}\left(s+\varepsilon_0+(m+\varepsilon_0)\lfloor kg_2 \rfloor\right)k$$

$$= \ln - s'' \binom{l+1}{2} - (m + \varepsilon_0) \sum_{k=0}^{l-1} (l-k) \lfloor kg_2 \rfloor - c$$
$$+ \frac{(1-\varepsilon_0)(2l-\nu)(\nu-\delta_0)+(\delta_0+1+(\delta_0-1)\varepsilon_0)\nu}{2\delta_0}$$

$$\geqslant \ln - s'' \binom{l+1}{2} - (m + \varepsilon_0) \sum_{k=0}^{l-1} (l-k) \lfloor kg_2 \rfloor - c.$$

Таким образом, при $n \geqslant (s+\varepsilon_0)l+(m+\varepsilon_0) \sum_{k=0}^{l-1} \lfloor kg_2 \rfloor+1-\varepsilon_0$ ($l$ фиксированное) требуемое неравенство доказано. Если $\varepsilon_0 = 0$ и $n = sl+m \sum_{k=0}^{l-1} \lfloor kg_2 \rfloor$, то с учетом (3.13) и предположения индукции получаем

$$\text{ord}_z v_{l,n} = \text{ord}_z \prod_{j=1}^{m} A_{l-1,j}^{s_j+\lfloor(l-1)g_2 \rfloor}(v_{l-1,n})$$

$$\geqslant (l-1)n-s'' \binom{l}{2} - m \sum_{k=0}^{l-2} (l-1-k) \lfloor kg_2 \rfloor - c$$

$$\geqslant \ln - s'' \binom{l+1}{2} - m \sum_{k=0}^{l-1} (l-k) \lfloor kg_2 \rfloor - c.$$

Лемма доказана.

Предложение 3.2. Если многочлены $p_0(x)$ и $Q(x)$ не зависят от $x$, то при $n \to \infty$ для порядка определения Ганкеля (3.4) имеем асимптотическую оценку

$$\text{ord}_z V_n \geqslant \begin{cases} \beta n^3 + O(n^2), & \text{если } g_2 = 0, \\ c_2 n^{5/2} + O(n^2), & \text{если } g_2 > 0, \end{cases}$$

где $\beta, g_2$ и $c_2$ определяны в (1.10), (1.17) и (1.21) соответственно.

Доказательство. При $0 \leqslant i \leqslant n-1$ положим

$$l_i = \begin{cases} \min \left\{\frac{i}{s+\varepsilon_0}\right\}; \left\{\frac{n}{s''}\right\}, & \text{если } g_2 = 0, \\ \max \left\{l \in \mathbb{Z}_{\geqslant 0}: (s+\varepsilon_0)l+(m+\varepsilon_0) \sum_{k=0}^{l-1} \lfloor kg_2 \rfloor \leqslant i\right\}, & \text{если } g_2 > 0. \end{cases}$$

Тогда имеем

$$V_n = \det(v_{l,i+j})_{i,j=0}^{n-1},$$

поскольку последний определитель получается из $V_n$ с помощью элементов преобразования над строками. С учетом леммы 3.3 и перестановочного неравенства получаем

$$\text{ord}_z V_n \geqslant \min_{\sigma \in \mathfrak{S}_n} \sum_{i=0}^{n-1} \text{ord}_z v_{l_i,i+\sigma(i)}$$

$$\geqslant \min_{\sigma \in \mathfrak{S}_n} \sum_{i=0}^{n-1} \left(l_i(i+\sigma(i)) - \frac{s'' l_i^2}{2} - (m+\varepsilon_0) \frac{g_2 l_i^3}{6}\right) + O(n^2)$$

$$= \sum_{i=0}^{n-1} \left( l_i (n-1) - \frac{s''l_i^2}{2} - (m + \varepsilon_0) \frac{g_2 l_i^3}{6} \right) + O(n^2)$$

$$= \begin{cases} \beta n^3 + O(n^2), & \text{если } g_2 = 0, \\ c_2 n^{5/2} + O(n^2), & \text{если } g_2 > 0. \end{cases}$$

Предложение доказано.

**3.3. Факторизация $V_n$. Часть II.** В этом пункте мы будем предполагать, что $P(x,y) = P(y) \in \mathbb{K}[y], Q(x) = 1$.

Фиксируем $l \in \mathbb{Z}_{>0}$ и произвольный примитивный корень степени $l$ из единиццы $\zeta$. Положим

$$\delta = \delta_l = \operatorname{ord}_{y=1} \prod_{k=0}^{l-1} P(\zeta^k y),$$

$$A = A_l = \prod_{k=0}^{l-1} P(\zeta^k);$$

$\delta$ также можно определить как число нулей (с учетом кратности) многочлена $P(y)$, являющихся корнями $l$-й степени из единицы. Очевидно, что $A$ и $\delta$ не зависит от выборка корня $\zeta$.

При $0 \leqslant j \leqslant m$ определяем разностный оператор

$$\mathcal{F}_j = \begin{cases} \mathcal{I} - A \mathcal{B}^l & \text{при } j = 0, \\ \mathcal{I} - \alpha_j^l \mathcal{B}^l & \text{при } 1 \leqslant j \leqslant m, \end{cases}$$

где $\mathcal{I}$ и $\mathcal{B}$ имеют прежний смысл. Заметим, что если $\delta > 0$ (t.e. $A = 0$), то $\mathcal{F}_0 = \mathcal{I}$.

При $t,n \in \mathbb{Z}_{\geqslant 0}$ положим

$$v_n^{(t)} = v_n^{(t)}(\bar{x}) = \frac{\partial^t v_n}{\partial z^t} \bigg|_{z=\zeta} \in \mathbb{C}_w[\bar{x}].$$

Лемма 3.4. Пусть $t,t_0,\ldots,t_m \in \mathbb{Z}_{\geqslant 0}$, причем выполняется перевистива

$$t_0 \geqslant 2t+1,$$

$$t_j \geqslant s_j+t, \quad 1 \leqslant j \leqslant m.$$

Тогда при $n \geqslant n_0 l$ имеем

$$\prod_{j=0}^{m} \mathcal{F}_j^{t_j}(v_n^{(t)}) = 0,$$

еще

$$n_0 = \begin{cases} \sum_{j=0}^{m} t_j, & \text{если } \delta = 0, \\ \sum_{j=1}^{m} t_j + \lfloor t/\delta \rfloor + 1, & \text{если } \delta > 0. \end{cases}$$

Доказательство. При $j \in \mathbb{Z}_{\geqslant 0}$, $n \in \mathbb{Z}$ положим $P_j(n,z) = \prod_{k=0}^{j-1} P(z^{n-k})$. Заметим, что при любом $n \geqslant l$ справедливо

$$\text{ord}_{z=\zeta} P_l(n,z) = \delta,$$

(3.18)

где $\delta$ определяно в (3.16). Из (3.3) следует, что при $n \geqslant l$ выполнено

$$v_n = P_l(n,z) v_{n-l} + \sum_{j=0}^{l-1} P_j(n,z) u_{n-j}.$$

(3.19)

Далее, для $j,t \in \mathbb{Z}_{\geqslant 0}$, $n \in \mathbb{Z}$ положим

$$u_n^{(t)} = u_n^{(t)}(\bar{x}) = \frac{\partial^t u_n}{\partial z^t} \bigg|_{z=\zeta}, \quad P_j^{(t)}(n) = \frac{d^t}{dz^t} P_j(n,z) \bigg|_{z=\zeta}.$$

Как было показано в [6], доказательство предложения 4], при произвольных $j,t \in \mathbb{Z}_{\geqslant 0}$ последовательность $\{P_j^{(t)}(n)\}_{n \in \mathbb{Z}}$ является квазимогочленом степени не выше $t$ с квазиперiodом $l$ (см. [14, § 4.4]), т. е. имеет вид $\sum_{\nu=0}^t a_\nu(n)n^\nu$, где при каждом $\nu$ последовательность $\{a_\nu(n)\}_{n \in \mathbb{Z}}$ является $l$-периодической.

Из (2.3) следует, что для произвольного квазимогочногоена $R(n)$ степени не выше $t \in \mathbb{Z}_{\geqslant 0}$ с квазиперiodом $l$ выполнено

$$(\mathcal{I}-\mathcal{B}^l)^{t+1}(R(n)) = 0, \quad n \in \mathbb{Z};$$

(3.20)

кроме того, с учетом (3.1) при $\tau \in \mathbb{Z}_{\geqslant 0}$ имеем

$$\prod_{j=1}^{m} \mathcal{F}_j^{s_j+t+\tau}\left(R(n)u_n^{(\tau)}\right) = 0, \quad n \in \mathbb{Z}.$$

(3.21)

Заметим, что последовательность $\{P_l^{(0)}(n)\}_{n \in \mathbb{Z}}$ постоянна, а именно спра-
ведливо

$$P_l^{(0)}(n) = A,$$

(3.22)

где $A$ определяно в (3.17). Дифференцируя $t$ раз по $z$ в (3.19) и подставляя $z = \zeta$, с учетом (3.18) и (3.22) получаем

$$\mathcal{F}_0(v_n^{(t)}) = \sum_{\max\{1;\delta\} \leqslant \tau \leqslant t} \binom{t}{\tau} P_l^{(\tau)}(n)v_{n-l}^{(t-\tau)} + \sum_{j=0}^{l-1} \sum_{\tau=0}^{t} \binom{t}{\tau} P_j^{(\tau)}(n)u_{n-j}^{(t-\tau)}, \quad n \geqslant l.$$

(3.23)

Перейдем к доказательству леммы. Используем индукцию по $t$.

При $t < \max\{1;\delta\}$ утверждение следует непосредственно из (3.21) и (3.23).

Пусть $t \geqslant \max\{1;\delta\}$. Тогда из (3.21) и (3.23) получаем при $n \geqslant n_0 l$

$$\prod_{j=0}^{m} \mathcal{F}_j^{t_j}(v_n^{(t)}) = \sum_{\max\{1;\delta\} \leqslant \tau \leqslant t} \binom{t}{\tau} \mathcal{F}_0^{t_0-1} \prod_{j=1}^{m} \mathcal{F}_j^{t_j}\left(P_l^{(\tau)}(n)v_{n-l}^{(t-\tau)}\right),$$

позному достаточно доказать, что при max$\{1;\delta\} \leqslant \tau \leqslant t$ и $n \geqslant n_0 l$ выполнено

$$\mathcal{F}_0^{t_0-1} \prod_{j=1}^{m} \mathcal{F}_j^{t_j}\left(P_l^{(\tau)}(n)v_{n-l}^{(t-\tau)}\right) = 0.$$

Аналогично доказательству тожества леммы 2.2 получаем

$$\mathcal{F}_0^{t_0-1} \prod_{j=1}^{m} \mathcal{F}_j^{t_j} \left( P_l^{(\tau)}(n) v_n^{(t-\tau)} \right)$$

$$= \sum_{\nu_0=0}^{t_0-1} \sum_{\nu_1=0}^{t_1} \dots \sum_{\nu_m=0}^{t_m} \binom{t_0-1}{\nu_0} A^{\nu_0} \prod_{j=1}^{m} \binom{t_j}{\nu_j} \alpha_j^{l\nu_j} \cdot (\mathcal{I}-\mathcal{B}^l)^N \left( P_l^{(\tau)}(n) \right)$$

$$\times \mathcal{F}_0^{t_0-1-\nu_0} \prod_{j=1}^{m} \mathcal{F}_j^{t_j-\nu_j} \left( v_n^{(t-\tau)}-(N+1)l \right),$$

где $N := \sum_{j=0}^{m} \nu_j$; в случае $\delta > 0$ в сумме по $\nu_0$ оставляем только слагаемое с $\nu_0 = 0$. Из (3.20) следует, что слагаемые, для которых $N > \tau$, равны нулю. Поскольку при $N \leqslant \tau$ выполняются неравенства

$$t_0 - 1 - \nu_0 \geqslant 2t - \tau \geqslant 2(t - \tau) + 1,$$

$$t_j - \nu_j \geqslant s_j + t - \tau, \quad 1 \leqslant j \leqslant m,$$

то из индукционного предположения следует, что все слагаемые с $N \leqslant \tau$ также равны нулю (при этом в случае $\delta > 0$ используются равенство $\nu_0 = 0$ и неравенство $\tau \geqslant \delta$). Лемма доказана.

Замечание 3.1. Если $\alpha_j^l = \alpha_j^l$ при некоторых $j_1 \neq j_2$, то порядок рекуррентного соотношения для $v_n^{(t)}$ можно понизить. Действенный, если, скажем, $s_j_1 \geqslant s_j_2$, то в произведении (3.21) можно опустить множество $\mathcal{F}_{j_2}^{s_{j_2}+t+\tau}$; соответствующим образом меняется и формулировка леммы 3.4. Поэтому в следующем предложении в этом случае можно положить $m - 1$ и $s - s_j_2$ вместе $m$ и $s$ соответственно (см. также предложения 3.4 и 3.5). Более общий случай, когда $(\alpha_j q^{k_1})^l = (\alpha_j q^{k_2})^l$, можно свести к рассмотрению, “поправив” определенное многочленов (3.1). А именно, обозначив $\beta_\nu = \alpha_j \nu_q^{k_\nu-k_0}$, $\nu = 1, 2$, при $k_0 = \max\{k_1; k_2\}$, достаточно в определении (3.1) заменить $\alpha_j_\nu$ на $\beta_\nu z^{k_0-k_\nu}$. В частности, если $m = 2$, $s_1 = s_2 = 1$ и $\alpha_2 = -\alpha_1$, то для многочлена $P(y) = y-1$ можно взять

$$e_l(n) = \begin{cases} 
2 \sum_{i=0}^{n-1} \left\lfloor \frac{i}{2l} \right\rfloor, & \text{если } l \equiv 0 \pmod{2}, \\
2 \sum_{i=0}^{n-1} \left\lfloor \frac{i}{3l} \right\rfloor, & \text{если } l \equiv 1 \pmod{2}.
\end{cases}$$

Используя асимпотические формулы

$$\sum_{l \leqslant x} \varphi(l) = \frac{cx^2}{\pi^2} + O(x \log x), \quad c = \begin{cases} 
1, & \text{если } a = 0, \\
2, & \text{если } a = 1,
\end{cases}$$

можно показать, что тогда справедливо асимпотическое соотношение (см. лемму 3.5 ниже)

$$\sum_{l \geqslant 1} e_l(n)\varphi(l) \sim \frac{17n^3}{324} \quad \text{при } n \to \infty,$$

откуда следует справедливо стать заменяния 1.2 (см. далее предложение 3.6 и п. 6.1).

При $t_0, \ldots, t_m \in \mathbb{Z}_{\geqslant 0}$ положим

$$v_{t_0, \ldots, t_m,n} = v_{t_0, \ldots, t_m,n}(z, \bar{x}) = \prod_{j=0}^{m} \mathcal{F}_j^{t_j}(v_n), \quad n \geqslant \begin{cases} \sum_{j=0}^{m} t_j l, & \text{если } \delta = 0, \\ \sum_{j=1}^{m} t_j l, & \text{если } \delta > 0. \end{cases}$$

Если числа $t, t_0, \ldots, t_m, n \in \mathbb{Z}_{>0}$ удовлетворяют условиям

$$t_0 \geqslant 2t - 1,$$
$$t_j \geqslant s_j + t - 1, \quad 1 \leqslant j \leqslant m,$$
$$n \geqslant \left\{ \begin{array}{l l} \sum_{j=0}^{m} t_j l, & \text{если } \delta = 0, \\ \left( \sum_{j=1}^{m} t_j + \left\lfloor \frac{t-1}{\delta} \right\rfloor + 1 \right) l, & \text{если } \delta > 0, \end{array} \right.$$

то согласно лемме 3.4 имеем

$$\frac{\partial^\tau}{\partial z^\tau} v_{t_0, \ldots, t_m,n} \bigg|_{z=\zeta} = \prod_{j=0}^{m} \mathcal{F}_j^{t_j}(v_n^{(\tau)}) = 0, \quad 0 \leqslant \tau < t$$

(eсли $\delta > 0$, то условия, налагаемые на $t_0$, не нужны). Поскольку это выполнение при любом выборе корня $\zeta$, при этих условиях получаем

$$\Phi_l(z)^t |v_{t_0, \ldots, t_m,n},$$

(3.24)

где

$$\Phi_l(z) = \prod_{\zeta}(z-\zeta) = \prod_{n|l}(z^n-1)^{\mu(l/n)} \in \mathbb{Z}[z]$$

- круговой многочлен. Кроме того, (3.24) тривиально выполено при $t = 0$, произвольных $t_0, \ldots, t_m \in \mathbb{Z}_{\geqslant 0}$ и допустимых $n$.

Предложение 3.3. Для вещественных чисел $a > 0, b, x$ обозначим

$$L(a,b,x) = \max \left\{ \max \{n \in \mathbb{Z} \mid \lfloor a(n-1)+b \rfloor \leqslant x \}; 0 \right\}.$$

Тогда при $n \geqslant 1$ для определения Ганкеля (3.4) выполено $\Phi_l(z)^{e_l(n)} |V_n$, еде

$$e_l(n) = \left\{ \begin{array}{l l} \sum_{i=0}^{n-1} \left(L(m+2,s+1,\frac{i}{l}) + L(m+2,s+2,\frac{i}{l})\right), & \text{если } \delta = 0, \\ 2 \sum_{i=0}^{n-1} L\left(m+\frac{1}{\delta},s+1,\frac{i}{l}\right), & \text{если } \delta > 0, \end{array} \right.$$

$u \delta = \delta_l$ определяно в (3.16).

Доказательство. При $0 \leqslant i \leqslant n-1$ положим

$$l_i = \begin{cases} L\left(m+2,s+1,\frac{i}{l}\right), & \text{если } \delta=0, \\ L\left(m+\frac{1}{\delta},s+1,\frac{i}{l}\right), & \text{если } \delta>0, \end{cases}$$

$$\ell_i = \begin{cases} L\left(m+2,s+2,\frac{i}{l}\right), & \text{если } \delta=0, \\ L\left(m+\frac{1}{\delta},s+1,\frac{i}{l}\right), & \text{если } \delta>0. \end{cases}$$

Далlee, при $1 \leqslant j \leqslant m$ обозначим

$$l_{i,j} = \begin{cases} 0, & \text{если } l_i=0, \\ s_j+l_i-1, & \text{если } l_i>0, \end{cases}$$

$$\ell_{i,j} = \begin{cases} 0, & \text{если } \ell_i=0, \\ s_j+\ell_i-1, & \text{если } \ell_i>0. \end{cases}$$

Кроме того, обозначим

$$l_{i,0} = \begin{cases} \max\{2l_i-1;0\}, & \text{если } \delta=0, \\ 0, & \text{если } \delta>0, \end{cases}$$

$$\ell_{i,0} = \begin{cases} 2\ell_i, & \text{если } \delta=0, \\ 0, & \text{если } \delta>0. \end{cases}$$

Легко проверить, что при любом $i$ справедливый неравенства

$$\sum_{j=0}^{m} l_{i,j} \leqslant \frac{i}{l}, \quad \sum_{j=0}^{m} \ell_{i,j} \leqslant \frac{i}{l},$$

поятом с помощью элематриных преобразований над строками и столбцами определитель $V_n$ можно привести к виду

$$V_n = \det(a_{i,j})_{i,j=0}^{n-1} = \sum_{\sigma \in \mathfrak{S}_n} \operatorname{sign} \sigma \prod_{i=0}^{n-1} a_{i,\sigma(i)}$$

с элементами

$$a_{i,j} = v_{l_{i,0}+l_{j,0},\dots,L_{i,m}+L_{j,m},i+j}.$$

Далlee, если $\delta > 0$ (так что $l_i=\ell_i$) и $l_i+l_j > 0$, то выполняется неравенство

$$\sum_{k=1}^{m}(l_{i,k}+l_{j,k}) + \left\lfloor \frac{l_i+l_j-1}{\delta} \right\rfloor + 1 \leqslant \sum_{k=1}^{m}(l_{i,k}+l_{j,k}) + \left\lfloor \frac{l_i-1}{\delta} \right\rfloor + \left\lfloor \frac{l_j-1}{\delta} \right\rfloor + 2 \leqslant \frac{i+j}{l},$$

поятом в силу (3.24) получаем, что при любых $i, j$ выполяется $\Phi_l(z)^{l_i+l_j}|a_{i,j}$. Учитывая (3.27), получаем требуемое. Предложение доказано.

Замечание 3.2. Из предложения 3.3 следует справедливо гипотезы, высказанной в [6, замечание 7], поскольку как легко показать, при любых $m, n \in \mathbb{Z}_{>0}$ справедливо равенство

$$\prod_{l \geqslant 1} \Phi_l(z)^{e_l} = \prod_{l \geqslant 1}(z^l - 1)^{\tilde{e}_l},$$

где

$$e_l = \sum_{i=0}^{n-1}\left\lfloor \frac{i}{ml} \right\rfloor, \quad \tilde{e}_l = \max\{n - ml; 0\}.$$

Замечание 3.3. В случае, когда $\max\{\delta_l; \max_{1 \leqslant j \leqslant m} s_j\} > 1$, величины $e_l(n)$ определяны в (3.26), можно увеличить (за счет лучшего выбора параметров в доказательстве предложения 3.3). Мы рассмотрим два частных случая, которые используются для доказательства следствий 1.2, 1.5.

Предложение 3.4. Если $\delta_l = 1, m = 1, s_1 = 2$, то в условиях предложения 3.3 можно полосить

$$e_l(n) = \begin{cases} 0, & \text{если } n \leqslant 3l, \\ \sum_{i=0}^{n-1}\left\lfloor \frac{i}{l} \right\rfloor - n, & \text{если } n \geqslant 3l. \end{cases}$$

Доказательство. Можно считать, что $n > 3l$. При $0 \leqslant i < n$ положим

$$l_i = \left\lfloor \frac{i}{l} \right\rfloor, \quad l_{i,1} = \left\lfloor \frac{l_i + 1}{2} \right\rfloor.$$

Поскольку при любом $i$ выполняно $l_{i,1} \leqslant i/l$, с помощью элементов преобразования над строками и столбцами определитель $V_n$ можно привести к виду

$$V_n = \det(a_{i,j})_{i,j=0}^{n-1}$$

с элементами $a_{i,j} = v_{0,l_{i,1}+l_{j,1},i+j}$. Далее, при $0 \leqslant i,j < n$ положим

$$t_{i,j} = \max\left\{ \left\lfloor \frac{l_i+l_j-1}{2} \right\rfloor ; 0 \right\}.$$

Несложно проверить, что если $t_{i,j} > 0$, то выполняется неравенства

$$l_{i,1} + l_{j,1} \geqslant t_{i,j} + 1,$$

$$l_{i,1} + l_{j,1} + t_{i,j} \leqslant l_i + l_j \leqslant \frac{i+j}{l},$$

позному из (3.24) следует, что при любых $i, j$ выполнено

$$\Phi_l(z)^{t_{i,j}}|a_{i,j}.$$

Поскольку для любой подстановки $\sigma \in \mathfrak{S}_n$ выполнено

$$\sum_{i=0}^{n-1} t_{i,\sigma(i)} \geqslant \sum_{i=0}^{n-1} \frac{l_i + l_{\sigma(i)} - 2}{2} = \sum_{i=0}^{n-1}\left\lfloor \frac{i}{l} \right\rfloor - n,$

из (3.29) получаем требуемое. Предложение доказано.

Предложение 3.5. Если $\delta_l = 0, m = 2, s_1 = s_2 = 2$, то в условиях предложения 3.3 можно полосять

$$e_l(n) = \sum_{i=0}^{n-1} \left( \left\lfloor \frac{i}{4l} \right\rfloor + \max \left\{ \left\lfloor \frac{i-l}{4l} \right\rfloor ; 0 \right\} \right)$$

$$+ \begin{cases} 0, & \text{если } n \leqslant 4l, \\ 4l - n, & \text{если } 4l \leqslant n \leqslant 5l, \\ 4kl - n, & \text{если } (4k+1)l \leqslant n \leqslant (4k+2)l, \\ -2l, & \text{если } (4k+2)l \leqslant n \leqslant (4k+3)l, \\ n - (4k+5)l, & \text{если } (4k+3)l \leqslant n \leqslant (4k+4)l, \\ -l, & \text{если } (4k+4)l \leqslant n \leqslant (4k+5)l, \end{cases}$$

(3.30)

$zde k \in \mathbb{Z}_{>0}$.

Доказательство. Можно считать, что $n > 5l$. При $0 \leqslant i < n$ положим

$$l_i = \left\lfloor \frac{i}{l} \right\rfloor,$$

$$l_{i,0} = 2\left\lfloor \frac{l_i}{4} \right\rfloor + \begin{cases} -1, & \text{если } l_i \in 4\mathbb{Z}_{>0} \cup (1+4\mathbb{Z}_{>0}), \\ 1, & \text{если } l_i \equiv 3 \pmod{4}, \\ 0 & \text{инчae}, \end{cases}$$

$$l_{i,1} = \begin{cases} 0, & \text{если } l_i = 0, \\ \left\lfloor \frac{l_i}{4} \right\rfloor + 1, & \text{если } l_i > 0, \end{cases} \quad l_{i,2} = \left\lfloor \frac{l_i+3}{4} \right\rfloor + \begin{cases} -1, & \text{если } l_i = 1, \\ 0 & \text{инчae}, \end{cases}$$

$$\ell_{i,0} = 2\left\lfloor \frac{l_i}{4} \right\rfloor + \begin{cases} 1, & \text{если } l_i \equiv 3 \pmod{4}, \\ 0 & \text{инчae}, \end{cases}$$

$$\ell_{i,1} = \left\lfloor \frac{l_i+2}{4} \right\rfloor, \quad \ell_{i,2} = \left\lfloor \frac{l_i+3}{4} \right\rfloor.$$

Несложно проверить, что при любом $i$ выполнен $l_{i,0}+l_{i,1}+l_{i,2}=\ell_{i,0}+\ell_{i,1}+\ell_{i,2}=l_i \leqslant i/l$, поэтому с помощью элементных преобразований над строками и столбцами определяться $V_n$ можно привести к виду

$$V_n = \det(a_{i,j})^{n-1}_{i,j=0}$$

(3.31)

с элементами $a_{i,j} = v_{l_{i,0}+\ell_{j,0},l_{i,1}+\ell_{j,1},l_{i,2}+\ell_{j,2},i+j}$.

Далее, при $0 \leqslant i,j < n$ положим

$$t_{i,j} = \left\lfloor \frac{l_i}{4} \right\rfloor + \max \left\{ \left\lfloor \frac{l_j-1}{4} \right\rfloor ; 0 \right\}$$

$$+ \begin{cases} -1, & \text{если } (l_i,l_j) \in \left(\{0\} \times (1+4\mathbb{Z}_{>0})\right) \cup \left(4\mathbb{Z}_{>0} \times \{0\}\right), \\ 1, & \text{если } (l_i,l_j) \in (3+4\mathbb{Z}_{≥0}) \times \left(\mathbb{Z}_{>0} \setminus (1+4\mathbb{Z}_{≥0})\right), \\ 0 & \text{инчae}. \end{cases}$$

Можно проверить, что если $t_{i,j} > 0$, то выполняются неравенства

$$l_{i,0} + \ell_{j,0} \geqslant 2t_{i,j}-1, \quad l_{i,1} + \ell_{j,1} \geqslant t_{i,j}+1, \quad l_{i,2} + \ell_{j,2} \geqslant t_{i,j}+1,$$

позтому из (3.24) следует, что при любых $i$, $j$ выполнено

$$\Phi_l(z)^{t_{i,j}}|a_{i,j}.$$

Для любой подстановки $\sigma \in \mathfrak{S}_n$ имеем

$$\sum_{i=0}^{n-1} t_{i,\sigma(i)} - \sum_{i=0}^{n-1}\left(\left\lfloor \frac{i}{4l} \right\rfloor + \max\left\{\left\lfloor \frac{i-l}{4l} \right\rfloor; 0\right\}\right) = \#\{i \mid l_i \equiv 3 (\bmod 4)\}$$

$$- \#\{i \mid l_i \equiv 3 (\bmod 4), l_{\sigma(i)} = 0\}$$

$$- \#\{i \mid l_i \equiv 3 (\bmod 4), l_{\sigma(i)} \equiv 1 (\bmod 4)\}$$

$$- \#\{i \mid l_i = 0, l_{\sigma(i)} \in 1+4\mathbb{Z}_{>0}\} - \#\{i \mid l_i \in 4\mathbb{Z}_{>0}, l_{\sigma(i)} = 0\}$$

$\geq \#\{i \mid l_i \equiv 3 (\bmod 4)\} - \#\{i \mid l_{\sigma(i)} \equiv 1 (\bmod 4)\} - \#\{i \mid l_{\sigma(i)} = 0\}$

$$= \begin{cases}
4kl-n, & \text{если } (4k+1)l < n \leqslant (4k+2)l, \\
-2l, & \text{если } (4k+2)l < n \leqslant (4k+3)l, \\
n-(4k+5)l, & \text{если } (4k+3)l < n \leqslant (4k+4)l, \\
-l, & \text{если } (4k+4)l < n \leqslant (4k+5)l.
\end{cases}$$

Позтому из (3.31) получаем требуемое. Предложение доказано.

Для дальнейшего нам потребуется следующие утверждения.

Лемма 3.5. Пусть $a > 0, b \geqslant 1$. Тогда при $n \to \infty$ имеем

$$\sum_{l \geqslant 1} \varphi(l) \sum_{i=0}^{n-1} L\left(a,b,\frac{i}{l}\right) \sim Z(a,b)n^3,$$

где $\varphi(l) = \deg \Phi_l(z)$ – функция Эйлера, a $Z(a,b)$ u $L(a,b,x)$ определены формулами (1.7) u (3.25). Кроме того, справедливые асимптотические соотношения

$$\sum_{l \geqslant 1} e_l(n)\varphi(l) \sim \left(\frac{1}{6}-\frac{41}{36\pi^2}\right)n^3,$$

если $e_l(n)$ определены с помощью (3.28), u

$$\sum_{l \geqslant 1} e_l(n)\varphi(l) \sim \left(\frac{5}{32}-\frac{289}{900\pi^2}-Z(4,1)\right)n^3,$$

если $e_l(n)$ определены с помощью (3.30).

Доказательство. При $a \geqslant -1$ имеем

$$\sum_{l \leqslant x} l^a\varphi(l) = \sum_{l \leqslant x} \sum_{d|l} \frac{\mu(d)l^{a+1}}{d} = \sum_{d \leqslant x} \mu(d)d^a \sum_{n \leqslant x/d} n^{a+1}$$

$$= \sum_{d \leqslant x} \left(\frac{\mu(d)x^{a+2}}{(a+2)d^2} + O\left(\frac{x^{a+1}}{d}\right)\right) = \frac{x^{a+2}}{(a+2)} \sum_{d=1}^{\infty} \frac{\mu(d)}{d^2} + O(x^{a+1}\log x)$$

$$= \frac{6x^{a+2}}{(a+2)\pi^2} + O(x^{a+1}\log x), \quad x \to \infty.$$

Далlee, если $S$ – неокоторое высказывание, то условимся обозначать через $[S]$ его истинность значения (т. е. $[S] = 1$, если $S$ истинно, и $[S] = 0$ в противном случае). Тогда $L(a,b,x)$ можно записать в виде

$$L(a,b,x) = \sum_{m=0}^{\infty} \left[ \lfloor am + b \rfloor \leqslant x \right].$$

Следовательно,

$$\sum_{l \geqslant 1} \varphi(l) \sum_{i=0}^{n-1} L\left( a,b,\frac{i}{l} \right) = \sum_{l \geqslant 1} \sum_{i=0}^{n-1} \sum_{m \geqslant 0} \varphi(l)\left[ \lfloor am + b \rfloor l \leqslant i \right]$$

$$= \sum_{\lfloor b \rfloor \leqslant i \leqslant n-1} \sum_{0 \leqslant m \leqslant i/a} \sum_{1 \leqslant l \leqslant i/\lfloor am+b \rfloor} \varphi(l)$$

$$= \sum_{\lfloor b \rfloor \leqslant i \leqslant n-1} \sum_{0 \leqslant m \leqslant i/a} \left(\frac{3i^2}{\pi^2 \lfloor am+b \rfloor^2} + O\left(\frac{i \log n}{m+1}\right)\right)$$

$$= \sum_{\lfloor b \rfloor \leqslant i \leqslant n-1} \left(\frac{3i^2}{\pi^2} \sum_{m \geqslant 0} \lfloor am+b \rfloor^{-2} + O(i \log^2 n)\right)$$

$$= Z(a,b)n^3 + O(n^2 \log^2 n).$$

Далlee, формулу (3.28) можно переписать в виде

$$e_l(n) = \sum_{i=0}^{n-1} \left[ \frac{i}{l} \right] + \begin{cases} 0, & \text{если } n \leqslant l, \\ l-n, & \text{если } l \leqslant n \leqslant 2l, \\ 3l-2n, & \text{если } 2l \leqslant n \leqslant 3l, \\ -n, & \text{если } n \geqslant 3l. \end{cases}$$

Учитывая равенство $\lfloor i/l \rfloor = L(1,1,i/l)$, в этом случае получаем

$$\sum_{l \geqslant 1} e_l(n)\varphi(l) = \frac{n^3}{6} + O\left(n^2 \log^2 n\right) - \sum_{l \leqslant n/3} n\varphi(l) + \sum_{n/3 < l \leqslant n/2}(3l-2n)\varphi(l)$$

$$+ \sum_{n/2 < l \leqslant n}(l-n)\varphi(l) = \left(\frac{1}{6} - \frac{1}{3\pi^2} + \frac{6}{\pi^2}\left(\frac{1}{8} - \frac{1}{27}\right) - \frac{6}{\pi^2}\left(\frac{1}{4} - \frac{1}{9}\right)\right)$$

$$+ \frac{2}{\pi^2}\left(1-\frac{1}{8}\right) - \frac{3}{\pi^2}\left(1-\frac{1}{4}\right))n^3$$

$$+ O\left(n^2 \log^2 n\right) = \left(\frac{1}{6} - \frac{41}{36\pi^2}\right)n^3 + O\left(n^2 \log^2 n\right).$$

Аналогично, для $e_l(n)$, определяемых in (3.30), имеем

$$\sum_{l \geqslant 1} e_l(n)\varphi(l) = \left(\frac{1}{96} + Z(4,5) + \frac{8}{\pi^2}\left(\frac{1}{64} - \frac{1}{125}\right) - \frac{3}{\pi^2}\left(\frac{1}{16} - \frac{1}{25}\right)\right)n^3$$

$$+ O\left(n^2 \log^2 n\right) + \sum_{1 \leqslant k \leqslant n/4}\left(C(k)n^3 + O\left(\frac{n^2 \log n}{k}\right)\right)$$

$$= \left( \frac{1}{96} - \frac{2013}{2000\pi^2} + Z(4,1) + \sum_{k=1}^{\infty} C(k) \right) n^3 + O(n^2 \log^2 n),$$

где
$$C(k) = -\frac{2}{\pi^2} \left( \frac{1}{(4k+4)^3} - \frac{1}{(4k+5)^3} \right) + \frac{3}{\pi^2} \left( \frac{1}{(4k+3)^2} - \frac{1}{(4k+4)^2} \right)
- \frac{2(4k+5)}{\pi^2} \left( \frac{1}{(4k+3)^3} - \frac{1}{(4k+4)^3} \right) - \frac{4}{\pi^2} \left( \frac{1}{(4k+2)^3} - \frac{1}{(4k+3)^3} \right)
+ \frac{8k}{\pi^2} \left( \frac{1}{(4k+1)^3} - \frac{1}{(4k+2)^3} \right) - \frac{3}{\pi^2} \left( \frac{1}{(4k+1)^2} - \frac{1}{(4k+2)^2} \right)
= \frac{1}{\pi^2} \left( \frac{2}{(4k+5)^3} - \frac{2}{(4k+1)^3}
- \frac{1}{(4k+4)^2} + \frac{1}{(4k+3)^2} + \frac{1}{(4k+2)^2} - \frac{1}{(4k+1)^2} \right).

Имеем
$$\sum_{k=1}^{\infty} C(k) = \frac{7}{48} + \frac{12337}{18000\pi^2} - 2Z(4,1),$$
откуда следует требуемое. Лемма доказана.

Учитывая, что при любом $l \geqslant 1$ выполено $\delta_l \geqslant \delta_1$, с помощью предложений 3.2–3.5 и леммы 3.5 получаем следующий результат.

Предложение 3.6. Пусть многочлены $P(x,y) = P(y) u Q(x)$ не зависит от $x$. При $n \geqslant 1$ полюксим

$$\Delta_n = \Delta_n(z) = z^{e_0(n)} \prod_{l \geqslant 1} (\Phi_l(z))^{e_l(n)} \in \mathbb{Z}[z],$$

$e_0(n) := \text{ord}_z V_n$, а $e_l(n)$ определяется в (3.26), (3.28) и (3.30). Тогда выполено $\Delta_n(z)|V_n(z,\bar{x})$. Кроме того, при $n \to \infty$ имеем

$$\deg \Delta_n \geqslant (\gamma + o(1))n^3,$$

$e_0(\gamma)$ определяется в (1.11), (1.12).

§ 4. Лемма о необнуляции

Мы сохраняем обозначения из предыдущего параграфа. В следующем утверждении мы уточняем критерий рациональной Кронекара (см. [15, следствие 5.2.3]) для последовательности (3.2).

Лемма 4.1. Пусть $\overline{\omega} = (\omega_0, \omega_{j,k}, \sigma) \in \mathbb{C}_w^{1+\sum_{j=1}^{m} \sum_{k=0}^{d_0-1} s_{j,k}}$. Допустим, что при некотором $n_0 \in \mathbb{Z}_{>0}$ выполены равенства

$$V_{n_0}(q,\overline{\omega}) = V_{n_0+1}(q,\overline{\omega}) = \cdots = V_{n_0+N(n_0)}(q,\overline{\omega}) = 0,$$

$e_0$ обозначано

$$N(n) = (\mathfrak{D}-1)(n-1) + \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \left(\deg Q(x) + s_{j,k}\right),$$

a $\mathfrak{D}$ определяно в (1.19). Тогда производающая функция

$$F(z) = F_{\bar{\omega}}(z) = \sum_{n=0}^{\infty} v_n(q, \bar{\omega}) z^n$$

последовательности $v_n(q, \bar{\omega})$ является рациональной.

Доказательство. Для краткости будем записывать $v_n$ вместе $v_n(q, \bar{\omega})$. При $N, n \in \mathbb{Z}_{\geqslant 0}$ обозначим

$$V_{N,n} = \det(v_{N+i+j})_{i,j=0}^{n-1}$$

(пустой определитель считаем равным 1). Известно, что $V_{N,n}$ удовлетворяет рекуррентным соотношениям (см. [15, §5.2])

$$V_{N-1,n+1} V_{N+1,n-1} = V_{N-1,n} V_{N+1,n} - (V_{N,n})^2, \quad N, n \geqslant 1.$$ (4.3)

Отсюда следует, что если $V_{N-1,n} = V_{N-1,n+1} = 0$, то $V_{N,n} = 0$. Поэтому с помощью индукции по $k$ из (4.1) получаем, что при $0 \leqslant k \leqslant N(n_0)$ выполнен равенства

$$V_{k,n_0} = V_{k,n_0+1} = \cdots = V_{k,n_0+N(n_0)-k} = 0.$$

В частности, имеем

$$V_{0,n_0} = V_{1,n_0} = \cdots = V_{N(n_0),n_0} = 0.$$

Пусть $n_1 \in \mathbb{Z}_{>0}$ – наименьшее число такое, что при некотором $N_1 \in \mathbb{Z}_{≥0}$ выполнены равенства

$$V_{N_1,n_1} = V_{N_1+1,n_1} = \cdots = V_{N_1+N(n_1),n_1} = 0.$$ (4.4)

Используя (4.3), легко показать, что тогда определители

$$V_{N_1+1,n_1-1}, V_{N_1+2,n_1-1}, \ldots, V_{N_1+N(n_1)+1,n_1-1}$$ (4.5)

либо все равны нулю, либо все отличны от нуля (см. [16, ч. VII, задача 20]). В случае $n_1$ имеет место второй случай.

Из (4.4) следует, что при каждой целом $k$ из промежутка $0 \leqslant k \leqslant N(n_1)$ существует ненулевой набор чисел $a_{k,j} \in \mathbb{C}_w$, $0 \leqslant j \leqslant n_1-1$, такой, что выполнено

$$\sum_{j=0}^{n_1-1} a_{k,j} v_{N_1+k+l+j} = 0, \quad 0 \leqslant l \leqslant n_1-1.$$ (4.6)

Поскольку определители (4.5) отличаются от нуля, то при каждом $k$ выполнено $a_{k,n_1-1} \neq 0$, поэтому можно считать, что $a_{k,n_1-1} = 1$. Но тогда из (4.6) получаем, что $a_{k,j} = a_j$ не зависит от $k$ (поскольку $a_{k,j}$ и $a_{k+1,j}$, $0 \leqslant j \leqslant n_1-2$, удовлетворяют одной и той же системе линейных уравнений определителем).

Рассмотрим последовательность $\{w_n\}_{n \geqslant 0}$, определенную с помощью формул

$$w_n = v_{N_1+n}, \quad 0 \leqslant n < n_1-1, \quad \sum_{j=0}^{n_1-1} a_j w_{n+j} = 0, \quad n \geqslant 0.$$

Тогда из (4.6) получаем, что

$$w_n = v_{N_1+n} \quad \text{при } 0 \leqslant n \leqslant N(n_1)+2n_1-2.$$  

(4.7)

Заметим, что если последовательность $\{r_n\}_{n \geqslant 0} \subset \mathbb{F}$, где $\mathbb{F}$ – некоторое поле, удовлетворяет рекуррентному соотношению вида

$$R(\mathcal{B})(r_n) = 0, \quad n \geqslant h,$$

где $R(x) \in \mathbb{F}[x]$ – многочлен степени не выше $h \in \mathbb{Z}_{\geqslant 0}, R(0) \neq 0$, а оператор $\mathcal{B}$ определяен в (2.1), то для любого $a \in \mathbb{F}^*$ и любого многочлена $p(x) \in \mathbb{F}[x]$ степени не выше $t \in \mathbb{Z}_{\geqslant 0}$ выполено

$$R(a\mathcal{B})^{t+1}(p(n)a^n r_n) = 0, \quad n \geqslant (t+1)h.$$

Для доказательства достаточно разложить $R(x)$ на линейные множители (в алгебраическом замыкании поля $\mathbb{F}$) и воспользоваться соотношениям (2.4) и лемой 2.2.

Следовательно, последовательность

$$t_n = Q(N_1 + n + 1)w_{n+1} - P(N_1 + n + 1, q^{N_1+n+1})w_n$$

$$- Q(N_1 + n + 1)u_{N_1+n+1}(q,\bar{\omega}), \quad n \geqslant 0,$$

удовлетворяет при $n \geqslant N(n_1)+2n_1-2$ линейному рекуррентному соотношениею с построными коэффициентами порядка $N(n_1)+2n_1-2$:

$$A(\mathcal{B})^{\max\{\deg Q(x);\deg p_0(x)\}+1} \prod_{\nu=1}^{d} A(q^\nu\mathcal{B})^{\deg p_\nu(x)+1} \prod_{j=1}^{m} \prod_{k=0}^{d_0-1} D_{\alpha_j q_k}^{\deg Q(x)+s_{j,k}}(t_n) = 0,$$

где

$$A(x) = \sum_{j=0}^{n_1-1} a_j x^{n_1-1-j},$$

а операторы $\mathcal{D}_a$ определены в (2.2).

С другой стороны, в силу (3.3) и (4.7) имеем $t_n = 0$ при $0 \leqslant n < N(n_1)+2n_1-2$, поэтому $t_n = 0$ при всех $n \geqslant 0$. Но это значит, что $v_{N_1+n} = w_n$ при $n \geqslant 0$, следовательно, функция

$$F(z) = \sum_{n \geqslant 0} v_n z^n$$

является рациональной. Лемма доказана.

Лемма 4.2. Допустим, что многочлены $P(x,y), Q(x) u$ числа $\alpha_j u s_{j,k}$ удовлетворяют условиям теоремы 1.2 $u \bar{\omega} \in \mathbb{C}_w^{1+\sum_{j=1}^{m} \sum_{k=0}^{d_0-1} s_{j,k}} \setminus \{\bar{0}\}$. Тогда функции

$$F(z) = F_{\bar{\omega}}(z) = \sum_{n=0}^{\infty} v_n(q,\bar{\omega})z^n$$

не является рациональной.

ДОКАЗАТЕЛЬСТВО. Допустим, что для некоторого $\bar{\omega} \neq 0$ функция $F(z)$ принадлежит $\mathbb{C}_w(z)$. Тогда для некоторых постоянной $C > 1$ выполено равенство $|v_n(q,\bar{\omega})|_w = O(C^n)$, поэтому из (3.2) получаем

$$\omega_0 + \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_j,k-1} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = \omega_0 + \sum_{n=0}^{\infty} \frac{u_n(q,\bar{\omega})}{\Pi_n(q)} = 0.$$

В частности, хотя бы одно из чисел $\omega_{j,k,\sigma}$ не равно нулю.

В силу (3.3) функции $F(z)$ удовлетворяет уравнению

$$Q\left(z \frac{d}{dz}\right)(F(z)) - p_0\left(z \frac{d}{dz}\right)(z F(z))$$

$$= \sum_{\nu=1}^{d} p_\nu\left(z \frac{d}{dz}\right)\left(q^\nu z F(q^\nu z)\right) + Q\left(z \frac{d}{dz}\right)(R(z)),$$

(4.8)

где

$$R(z) = \omega_0 + \sum_{n \geqslant 0} u_n(q,\bar{\omega}) z^n = \omega_0 + \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_j,k-1} \frac{\omega_{j,k,\sigma} \sigma! z^\sigma}{(1-\alpha_j q^k z)^{\sigma+1}} \in \mathbb{C}_w(z).$$

Из условия (i) теоремы 1.2 следует, что все числа $\alpha_j q^k$ различны. Поскольку не все числа $\omega_{j,k,\sigma}$ равны нулю, то функция $R(z)$ имеет по крайней мере один полос, поэтому из (4.8) получаем, что функция $F(z)$ также имеет полос в $\mathbb{C}_w \setminus \{0\}$.

Покажем, что каждый полос $F(z)$ имеет вид $\alpha_j^{-1} q^n$, где $1 \leqslant j \leqslant m$, $n \in \mathbb{Z}_{>0}$. Допустим противное. Пусть $\beta$-полис $F(z)$, не представимый в таком виде, с наименьшим значением $|\beta|_w$. Тогда из (4.9) и условия (ii) теоремы 1.2 следует, что порядок полиса функции $Q\left(z \frac{d}{dz}\right)(R(z))$ в точке $q^{-d}\beta$ не превозходит deg $p_d(x)$ (в противном случае $\beta$ имело бы нужный вид; здесь мы использовем предположение о многочленах $P(x,y)$ и $Q(x)$, а именно если deg $Q(x) > 0$, то deg $p_d(x) = 0$, поэтому из условий (ii) теоремы 1.2 следует, что в этом случае $d_0 = d$. Поскольку $q^{-d}\beta$ является полосом функций $p_d\left(z \frac{d}{dz}\right)(q^d z F(q^d z))$ порядка не ниже deg $p_d(x)+1$, то из (4.8) получаем, что $q^{-d}\beta$ является полосом одной из функций $F(q^\nu z)$, $0 \leqslant \nu < d$. Следовательно, $\beta = q^{d-\nu}\beta'$, где $\beta'$-также полос $F(z)$. Поскольку $|\beta'|_w < |\beta|_w$, то $\beta'$ представляет в требуемом виде, но тогда и $\beta$ также имеет такой вид. Полученное противоее доказывает утверждение. В частиности, из (4.9) и условия (i) теоремы 1.2 получаем, что функции $F(z)$ и $R(z)$ не имеют общих полосов.

Пусть $\beta$-полис $F(z)$ с наиболее значением $|\beta|_w$. Тогда из (4.8) с учетом доказанного выше полуса, что функция $Q\left(z \frac{d}{dz}\right)(F(z)) - p_0\left(z \frac{d}{dz}\right)(z F(z))$ не имеет полока в точке $\beta$. Это возможно только в случае deg $p_0(x) = \deg Q(x)$.

Пусть

$$p_0(x) = \sum_{\nu=0}^{h} a_\nu x^\nu, \quad Q(x) = \sum_{\nu=0}^{h} b_\nu x^\nu.$$

Из условия (iii) теоремы 1.2 и доказанного выше следует, что $b_h - a_h\beta \neq 0$. Поэтому получаем, что функция

$$Q\left(z \frac{d}{dz}\right)(F(z)) - p_0\left(z \frac{d}{dz}\right)(zF(z)) = \sum_{\nu=0}^{h}\left(z \frac{d}{dz}\right)^\nu\left((b_\nu - a_\nu z)F(z)\right)$$

в точке $\beta$ имеет полос порядка $o + h$, где $o$ – порядок полиса функции $F(z)$ в той же точке, что противоречит доказанному выше. Полученное противоречие зависит от доказательства леммы.

Из лемм 4.1, 4.2 получаем следующее утверждение.

Лемма 4.3. Допустим, что многочлены $P(x,y), Q(x)$ и числа $\alpha_j, s_{j,k}$ удовлетворяют условям теоремы 1.2 $u \bar{\omega} \in \mathbb{C}_w^{1+\sum_{j=1}^m \sum_{k=0}^{d_0-1} s_{j,k}} \setminus \{\overline{0}\}$. Тогда при любом $n_0 \in \mathbb{Z}_{>0}$ найдется целое $n$ из промежуточка $n_0 \leq n \leq n_0 + N(n_0)$, для которого $V_n(q,\bar{\omega}) \neq 0$, где $N(n)$ определяено в (4.2).

§ 5. Аппроксимацияная лемма

Для многочлена $A(\bar{x}) = A(x_0, \ldots, x_k) = \sum_{\bar{\nu}} A_{\bar{\nu}} \bar{x}^{\bar{\nu}} \in \mathbb{K}[\bar{x}]$ и для нормирования $v \in \mathcal{M}$ будем обозначать

$$|A|_v = \begin{cases} \sum_{\bar{\nu}} |A_{\bar{\nu}}|_v & \text{при } v | \infty, \\ \max_{\bar{\nu}} |A_{\bar{\nu}}|_v & \text{при } v \nmid \infty, \end{cases}$$

$$H(A) = \prod_v |A|_v^{\chi_v/\chi}, \quad H_w(A) = \prod_{v \neq w} |A|_v^{\chi_v/\chi}.$$

Лемма 5.1. Пусть $k, n \in \mathbb{Z}_{>0}$, $W(\bar{x}) = W(x_0, \ldots, x_k) \in \mathbb{K}[\bar{x}]$ – однородный многочлен степеня $n$, $\bar{\eta} = (\eta_0, \bar{\eta}') \in \mathbb{K}^{1+k}$, $W(\bar{\eta}) \neq 0$, $\omega_0 \in \mathbb{C}_w$. Допустим, что выполены неравенства

$$|W(\omega_0, \bar{\eta}')|_w \leqslant \frac{1}{2} |\bar{\eta}|_w^n \left(H_w(W)(H(\bar{\eta}))^n\right)^{-\chi_v/\chi_w},$$

$$|\omega_0|_w \leqslant C |\bar{\eta}|_w,$$

(5.1)

(5.2)

зде $C \geqslant 1$. Тогда имеем

$$|\eta_0 - \omega_0|_w \geqslant |\bar{\eta}|_w(2nC^{n-1})^{-1}\left(H(W)(H(\bar{\eta}))^n\right)^{-\chi_v/\chi_w}.$$

Доказательство. Поискку $W(\bar{\eta}) \neq 0$, то

$$|W(\bar{\eta})|_w^{\chi_w/\chi} = \prod_{v \neq w} |W(\bar{\eta})|_v^{-\chi_v/\chi} \geqslant \prod_{v \neq w} \left(|W|_v |\bar{\eta}|_v^n\right)^{-\chi_v/\chi}$$

$$= |\bar{\eta}|_w^{\chi_w/n/\chi} \left(H_w(W)(H(\bar{\eta}))^n\right)^{-1}.$$

С другой стороны, в силу (5.1) имеем

$$|W(\bar{\eta})|_w \leqslant |W(\omega_0, \bar{\eta}')|_w + |W(\bar{\eta}) - W(\omega_0, \bar{\eta}')|_w$$

следовательно,

$$|W(\bar{\eta}) - W(\omega_0, \bar{\eta}')|_w \geqslant \frac{1}{2} |\bar{\eta}|_w^n \left(H_w(W)(H(\bar{\eta}))^n\right)^{-\chi/\kappa_w}.$$

Обозначая

$$W(\bar{x}) = \sum_{l=0}^{n} A_l(\bar{x}') x_0^l,$$

имеем

$$\frac{W(\bar{\eta}) - W(\omega_0, \bar{\eta}')}{\eta_0 - \omega_0} = \sum_{l=1}^{n} A_l(\bar{\eta}') \sum_{j=0}^{l-1} \eta_0^j \omega_0^{l-1-j}.$$

С учетом (5.2) получаем

$$|W(\bar{\eta}) - W(\omega_0, \bar{\eta}')|_w \leqslant n |W|_w(C|\bar{\eta}|_w)^{n-1} |\eta_0 - \omega_0|_w,$$

откуда следует утверждение. Лемма доказана.

§ 6. Доказательства основных результатов

6.1. Доказательство теorem 1.1, 1.2. Пусть числа $\alpha_j$ и $s_{j,k}$ удовлетворяют условиям теоремы 1.2; при этом в условиях теоремы 1.1 считаем, что $d_0 = d$ и $s_{j,k} = s_j$. Рассмотрим многочлены $V_n$, определяемые в §3.

В условиях теоремы 1.1 определим многочлены $\Delta_n(z)$ с помощью соответствия (3.32). Кроме того, в условиях теоремы 1.2 положим $\Delta_n(z) = z^{\text{ord}_z V_n}$.

Определим многочлены $W_n(\bar{x}) \in \mathbb{K}[\bar{x}]$ с помощью формулы

$$W_n(\bar{x}) = V_n(q,\bar{x})\left(\Delta_n(q)\right)^{-1}.$$

Предложение 6.1. Многочлен $W_n(\bar{x})$ либо равен нулю, либо является однородным многочленом стелени $n$, причем при $n \to \infty$ справедливо асимптотическую оценки

$$H(W_n) \leqslant (H(q))^{(2d/3-\gamma+o(1))n^3},$$

$$H_w(W_n) \leqslant \begin{cases} (H(q))^{((1-1/\lambda)(2d/3-\gamma)+o(1))n^3} & \text{в условях теоремы 1.1}, \\ \exp(o(n^{5/2})) & \text{в услових теоремы 1.2}, \end{cases}$$

где $\lambda$ определяено в (1.1), $\gamma$ определяено в (1.11), (1.12) в услових теоремы 1.1 $u \gamma = 0$ инчаe. Далее, равномерно по $\bar{\omega} = (\omega_0,\bar{\omega}_1) = (\omega_0,\omega_{j,k},\sigma) \in \mathbb{C}_w^{1+\sum_{j=1}^m \sum_{k=0}^{d_0-1} s_{j,k}}$, удовлетворяющим условияю

$$\omega_0 + \sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_{j,k}-1} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0,$$

выполнен неравенство

$$|W_n(\bar{\omega})|_w \leqslant \begin{cases} |\bar{\omega}_1|_w^n |q|_w^{-(\alpha+\gamma+o(1))n^3} & \text{в услових теоремы 1.1}, \\ |\bar{\omega}_1|_w^n |q|_w^{-(\c_1+\c_2+o(1))n^{5/2}} & \text{в услових теоремы 1.2}, \end{cases}$$

где $\alpha$, $\c_1$, $u$, $\c_2$ определяены в (1.9), (1.20) $u$ (1.21). Наконеч, при любых $\bar{\omega} \neq \bar{0}$ $u$ $n_0 \in \mathbb{Z}_{>0}$ найдется целое $n$ из промежутка $n_0 \leqslant n \leqslant \mathfrak{D}n_0 + O(1)$, для коморого $W_n(\bar{\omega}) \neq 0$, где $\mathfrak{D}$ определяeno в (1.19).

ДОКАЗАТЕЛЬСТВО. Не теряя общности, можно считать, что $Q(x) \in \mathbb{Z}_{\mathbb{K}}[x]$.
Кроме того, обозначим через $D \in \mathbb{Z}_{>0}$ наименьший общий знаменатель чисел $\alpha_j$ и коэффициентов многочлена $P(x,y)$.

Из (3.1), (3.2) следует, что при $n \in \mathbb{Z}_{≥0}$ многочлен $v_n$ является однородным по $\bar{x}$, $\deg_{\bar{x}} v_n = 1$, $\deg_z v_n \leqslant dn^2/2 + O(n+1)$, причем

$$D^n \prod_{k=1}^{n} Q(k) \cdot v_n \in \mathbb{Z}_{\mathbb{K}}[z,\bar{x}].$$

Из (3.4) получаем, что многочлен $V_n$ при $n \in \mathbb{Z}_{>0}$ является однородным по $\bar{x}$ степени $n$ (либо равен нулю); кроме того, с учетом перестановочного неравенства имеем

$$\deg_z V_n \leqslant \max_{\sigma \in \mathfrak{S}_n} \sum_{i=0}^{n-1} \frac{d(i+\sigma(i))^2}{2} + O(n^2) = \sum_{i=0}^{n-1} \frac{d(2i)^2}{2} + O(n^2) = \frac{2dn^3}{3} + O(n^2).$$

Далее, с учетом предложения 3.6 получаем, что

$$U_n V_n(z,\bar{x}) (\Delta_n(z))^{-1} \in \mathbb{Z}_{\mathbb{K}}[z,\bar{x}],$$

где обозначано

$$U_n = D^{2n^2} \prod_{k=1}^{2n}(Q(k))^n,$$

причем $\deg_z(V_n \Delta_n^{-1}) \leqslant (2d/3 - \gamma + o(1))n^3$.

Из (6.1) получаем, что для неархимедова нормирования $v$ выполнен (равномерно по $v$)

$$|W_n|_v \leqslant |U_n|_v^{-1} \max\{1; |q|_v\}^{(2d/3 - \gamma + o(1))n^3}.$$

Для многочлена $A(z,\bar{x}) = \sum_{k,\bar{l}} A_{k,\bar{l}} z^k \bar{x}^l \in \mathbb{K}[z,\bar{x}]$ будем обозначить

$$\mathcal{L}(A) = \sum_{k,\bar{l}} \left| A_{k,\bar{l}} \right|,$$

где $|\xi| := \max_{v|\infty} |\xi|_v$ (т.е. $|\xi|$ – максимум моделей сопряженных числа $\xi$).

Из (3.1), (3.2) следует, что $\log \mathcal{L}(v_n) = O(n \log n)$, поэтому из (3.4) получаем

$$\mathcal{L}(V_n) \leqslant \exp\left(O(n^2 \log n)\right).$$

Пусть $v \in \mathcal{M}$ – архимедово нормирование, $z_0 \in \mathbb{C}_v$, $|z_0|_v \geqslant 1 + 1/n$. Тогда при $l \geqslant 1$ имеем

$$\left| \log |\Phi_l(z_0)|_v - \varphi(l) \log |z_0|_v \right| = \left| \sum_{t|l} \mu\left(\frac{l}{t}\right) \log |1 - z_0^{-t}|_v \right|$$

$\leqslant -\tau(l) \log(1 - |z_0|_v^{-1}) = O\left(\tau(l) \log n\right),$$

где $\tau(l) = \sum_{t|l} 1$. Поэтому для $\Delta_n(z)$, определяного в (3.32), получаем

$$\left| \log |\Delta_n(z_0)|_v - \deg \Delta_n \cdot \log |z_0|_v \right| = O\left(\sum_{l \leqslant n} \frac{\tau(l)n^2 \log n}{l}\right) = O(n^2 \log^3 n).$$

Следовательно, если определить многочлены $A_{n,\bar{k}}(z)$ с помощью

$$V_n(z, \bar{x})(\Delta_n(z))^{-1} = \sum_{\bar{k}} A_{n,\bar{k}}(z) \bar{x}^{\bar{k}},$$

то получим

$$\sum_{\bar{k}} |A_{n,\bar{k}}(z_0)|_v \leqslant L(V_n)|z_0|_v^{\deg_z V_n}| \Delta_n(z_0)|_v^{-1}$$

$$\leqslant \exp\left(\left(\frac{2d}{3} - \gamma + o(1)\right)n^3 \log |z_0|_v + O(n^2 \log^3 n)\right).$$

Кроме того, в силу прицена максимума при $z_0 \in \mathbb{C}_v$ с $|z_0|_v \leqslant 1+1/n$ имеем

$$\sum_{\bar{k}} |A_{n,\bar{k}}(z_0)|_v \leqslant \sum_{\bar{k}} \max_{|z|_v=1+n^{-1}} |A_{n,\bar{k}}(z)|_v$$

$$\leqslant (n+1)^{1+\sum_{j=1}^{m} \sum_{k=0}^{d_0-1} s_{j,k}} \exp\left(O(n^2 \log^3 n)\right) \leqslant \exp\left(O(n^2 \log^3 n)\right).$$

Следовательно,

$$|W_n|_v \leqslant \max\{1; |q|_v\}^{(2d/3-\gamma+o(1))n^3} \cdot \exp\left(O(n^2 \log^3 n)\right).$$

Из получения оценок и соответствия

$$\prod_{v \neq \infty} |U_n|_v^{-\kappa_v/\kappa} = \prod_{v \neq \infty} |U_n|_v^{\kappa_v/\kappa} \leqslant |U_n| \leqslant \exp\left(O(n^2 \log n)\right)$$

получаем первую часть предложения.

Второе утверждение предположения следует из предложений 3.1, 3.2, при этом в случае $\deg p_d(x) > 0$ используется оценка

$$|v_n(q, \bar{\omega})|_w \leqslant |\bar{\omega}_1|_w \exp\left(O(n)\right)$$

(cм. доказательство леммы 3.2), из которого получаем

$$|V_n(q, \bar{\omega})|_w \leqslant |\bar{\omega}_1|_w^n \exp\left(O(n^2)\right).$$

Посленее утверждение предположения следует из леммы 4.3.

Пусть $\bar{\eta} = (\eta_0, \bar{\eta}_1) = (\eta_0, \eta_{j,k,\sigma}) \in \mathbb{K}^{1+\sum_{j=1}^{m} \sum_{k=0}^{d_0-1} s_{j,k}} \setminus \{\bar{0}\}$. Определим $\omega_0$ с помощью равенства

$$\omega_0 = -\sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{s_j,k-1}^{\sigma_0} \eta_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k).$$

При этом выполено

$$|\omega_0|_w \leqslant |\bar{\eta}|_w \sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{s_j,k-1}^{\sigma_0} |f^{(\sigma)}(\alpha_j q^k)|_w.$$

Учитывая равенство (1.1), из предложения 6.1 получаем, что

$$2|W_n(\omega_0, \bar{\eta}_1)|_w\left(H_w(W)(H(\bar{\eta}))^n\right)^{\kappa/\kappa_w}$$

$\leqslant |\bar{\eta}|_w^n\left(H(\bar{\eta})\right)^{\kappa/n/\kappa_w} \times \begin{cases} |q|_w^{-(2d/3+\alpha-(2d/3-\gamma)\lambda+o(1))n^3} & \text{в условиях теоремы 1.1}, \\ |q|_w^{-(\c_1+\c_2+o(1))n^{5/2}} & \text{в условий теоремы 1.2}. \end{cases}$$

Учитывая неравенство (1.13) и последнее утверждение предложения 6.1, получаем, что для любого $\varepsilon > 0$ существует $n$, удовлетворяющее неравенством

$$n \leqslant \begin{cases} (d + \varepsilon)\left(\frac{\lambda \log H(\bar{\eta})}{(2d/3 + \alpha - (2d/3 - \gamma)\lambda) \log H(q)}\right)^{1/2} + O(1) \\ (\mathfrak{D} + \varepsilon)\left(\frac{\log H(\bar{\eta})}{(\mathfrak{c}_1 + \mathfrak{c}_2) \log H(q)}\right)^{2/3} + O(1) \end{cases}$$ в условиях теоремы 1.1,

иначе,

для которого $W_n(\bar{\eta}) \neq 0$ и

$$2|W_n(\omega_0, \bar{\eta}_1)|_w\left(H_w(W)H(\bar{\eta})^n\right)^{\kappa/\kappa_w} \leqslant |\bar{\eta}|_w^n.$$

Приимена лемму 5.1 и учитываем (6.2), (6.3), получаем требуемое.

6.2. Доказательство следствия 1.1. Для доказательства irrationalности и некавадратиности (в качестве форму) достаточно заметить, что величины (1.1) в рассматриваемом случае имеют вид

$$\lambda = \frac{a \log |\rho|}{\log |\rho| - \log |\sigma|} = \frac{a}{1 - \gamma},$$

где $a = 1$, если $\mathbb{K}$ – это $\mathbb{Q}$ или минимое квадратное поле, и $a = 2$, если $\mathbb{K}$ – вещественное квадратное поле, а условие (1.13) имеет вид

$$\lambda < \frac{12}{5}.$$

Оценка для $|E_q(\alpha) - r/s|$ следует непосредственно из теоремы 1.1.

Пусть $\gamma < 1/6$. Из теоремы 1.1 получаем, что для любого $\varepsilon > 0$ существует положительная постоянная $c = c(q,\alpha,\varepsilon)$ такая, что для любого числа $\theta$, принадлежшего некоторому квадратному расшириению поля $\mathbb{Q}$, выполено неравенство

$$|E_q(\alpha) - \theta| \geqslant \begin{cases} c \exp\left(-(C_1 + \varepsilon)(\log H(\theta))^{3/2}\right), & \text{если } \theta \in \mathbb{Q}, \\ c \exp\left(-(2\sqrt{2} C_2 + \varepsilon)(\log H(\theta))^{3/2}\right) & \text{инначе.} \end{cases}$$

Пусть

$$A(z) = a(z - \theta_1)(z - \theta_2) \in \mathbb{Z}[z] \setminus \{0\}.$$

Не теряя общности, можно считать, что $A$ применный (t.e. его коэффициенты взаимно просты в совокупности).

Если $\theta_{1,2} \in \mathbb{Q}$, то с учетом

$$H(\theta_1)H(\theta_2) = M(A) \leqslant L(A)$$

(gде $M(A)$ – мера Малера многочлена $A$) имеем

$$|A(E_q(\alpha))| \geqslant |(E_q(\alpha) - \theta_1)(E_q(\alpha) - \theta_2)|$$

$\geqslant c^2 \exp\left(-(C_1 + \varepsilon)(\log H(\theta_1))^{3/2} - (C_1 + \varepsilon)(\log H(\theta_2))^{3/2}\right)$

$\geqslant c^2 \exp\left(-(C_1 + \varepsilon)(\log H(\theta_1)H(\theta_2))^{3/2}\right)$

$\geqslant c^2 \exp\left(-(C_2 + \varepsilon)(\log L(A))^{3/2}\right).$

Если многочлен $A$ неприводим над $\mathbb{Q}$, то

$$H(\theta_1) = H(\theta_2) = (M(A))^{1/2},$$

$$\max\{|E_q(\alpha) - \theta_1|; |E_q(\alpha) - \theta_2|\} \geqslant \frac{1}{2}|\theta_1 - \theta_2| \geqslant \frac{1}{2|a|},$$

позтому

$$\left|A\left(E_q(\alpha)\right)\right| \geqslant \frac{1}{2}c \exp\left(-(2\sqrt{2}C_2 + \varepsilon)\log^3/2(L(A))^{1/2}\right)$$

$$\geqslant \frac{1}{2}c \exp\left(-(C_2 + \varepsilon)(\log L(A))^{3/2}\right).$$

6.3. Доказательство следствия 1.3. Из условия следствия следует, что

$$u_n = \frac{u}{\sqrt{D}}\left(\frac{r+\sqrt{D}}{2}\right)^n - \left(\frac{r-\sqrt{D}}{2}\right)^n.$$

Пусть $\varepsilon_0 = \text{sign } r$. Тогда

$$\sum_{n=1}^{\infty} \frac{b^n}{u_{kn}} = \frac{\varepsilon_0 \sqrt{D}}{u}L_{q^k}(\alpha),$$

где

$$\alpha = b\left(\frac{2\varepsilon_0}{|r|-\sqrt{D}}\right)^k, \quad q = \frac{|r|+\sqrt{D}}{|r|-\sqrt{D}},$$

поскольку при $|z| < |q|$ справедливо равенство

$$L_q(z) = \sum_{n=1}^{\infty} \frac{z^n}{q^n-1}.$$

Если $\sqrt{D} \notin \mathbb{Z}$, то минимальный многочлен числа $q$ равен $z^2 + (r^2/s+2)z+1$, поэтому

$$H(q) = (M(q))^{1/2} = |s'q|^{1/2}.$$

Если $\sqrt{D} \in \mathbb{Z}$, то

$$H(q) = \frac{|r|+\sqrt{D}}{(|r|+\sqrt{D}, |r|-\sqrt{D})} = \frac{(|r|+\sqrt{D})^2}{4d} = |s'q|.$$

Приемим следствие 1.2 для $\mathbb{K} = \mathbb{Q}(\sqrt{D})$, $|\cdot|_w = |\cdot|$. Учитывая, что

$$\lambda(q^k) = \lambda(q) = 1 + \frac{\log|s'|}{\log|q|} = 1 + \frac{\log|s'|}{2\log(r' + \sqrt{(r')^2+4s'}) - \log(4|s'|)},$$

получаем требуемое.

6.4. Доказательство теоремы 1.3. Как было показано в [12, лемма 2], при $z \neq 0, \pm 1$ и $l \in \mathbb{Z}_{\geqslant 0}$ справедливо равенство

$$h^{(l)} \left(z + \frac{1}{z}\right) = \sum_{k=0}^{l} \left(A_{l,k}(z)T_{q}^{(k)}(z) + A_{l,k}\left(\frac{1}{z}\right)T_{q}^{(k)}(\frac{1}{z})\right),$$

где $T_q(z)$ – функция Чакалова (1.6), $A_{l,k}(z)$ – рациональные функции с коэффициентами из $\mathbb{Q}$, не имеющие полосов, отличных от ±1, причем

$$A_{l,l}(z) = \frac{z^{2l+1}}{(z^2 - 1)^l(z + 1)}.$$

При $1 \leq j \leq m$ пусты $\alpha_{j,1}, \alpha_{j,2} \in \mathbb{C}_w^*$ – корни уравнения $z^2 - a_j z + 1 = 0$ (так что $\alpha_{j,2} = 1/\alpha_{j,1}$). Заметим, что $\alpha_{j,1} \neq \pm 1$ в силу условия (i) теоремы 1.3.

Тогда при $\bar{\omega} = (\omega_0, \omega_{j,\sigma}) \in \mathbb{C}_w^{1+s}$ справедливо равенство

$$\omega_0 + \sum_{j=1}^{m} \sum_{\sigma=0}^{s_j-1} \omega_{j,\sigma} h^{(\sigma)}(a_j) = \omega_0 + \sum_{j=1}^{m} \sum_{\nu=1}^{2} \sum_{\sigma=0}^{s_j-1} C_{j,\sigma}(\alpha_{j,\nu}, \bar{\omega}) T_q^{(\sigma)}(\alpha_{j,\nu}),$$

(g.4)

где

$$C_{j,\sigma}(z, \bar{x}) = \sum_{\tau=\sigma}^{s_j-1} A_{\tau,\sigma}(z) x_{j,\tau}.$$

Если не все $\omega_{j,\sigma}$ равны нулю, то это же справедливо и для $C_{j,\sigma}(\alpha_{j,\nu}, \bar{\omega})$.

Рассмотрим последовательности многочленов

$$u_n = u_n(\bar{y}) = \sum_{j=1}^{m} \sum_{\nu=1}^{2} \sum_{\sigma=0}^{s_j-1} \sigma! \binom{n}{\sigma} \alpha_{j,\nu}^{n-\sigma} y_{j,\nu,\sigma},$$

$$v_n = v_n(z, \bar{y}) = z^{n(n+1)/2} y_0 + \sum_{k=0}^{n} z^{n(n+1)/2-k(k+1)/2} u_k(\bar{y}),$$

$$V_n = V_n(z, \bar{y}) = \det(v_{i+j})_{i,j=0}^{n-1},$$

где $\bar{y} = (y_0, y_{j,\nu,\sigma})$. Для $V_n$ справедливые результаты из §3 (для $P(x,y) = y$, $Q(x) = 1$ и соответствующих значений параметров).

Чтобы использовать результаты, полученные в §4, достаточно проверить, что $\alpha_{j,\nu}\alpha_{k,\mu}^{-1} \notin q^{\mathbb{Z}}$ при $(j,\nu) \neq (k,\mu)$. Но если $\alpha_{j,\nu} = \alpha_{k,\mu}$, то $a_j = a_k$, так что $j = k$, поэтому и $\nu = \mu$ (поскольку $\alpha_{j,1} \neq \pm 1$). Если же $\alpha_{j,\nu} = \alpha_{k,\mu} q^n$ при $n \neq 0$, то многочлены

$$x^2 - a_k x + 1, \quad q^{2n} x^2 - a_j q^n x + 1$$

имеют общий корень, поэтому их результат равен нулю, что противоречит условию (ii) теоремы 1.3.

Определим многочлены $W_n$ с помощью равенств

$$W_n(\bar{x}) = W_n(x_0, x_{j,\sigma}) = V_n(q, \bar{y}(\bar{x}))(\Delta_n(q))^{-1},$$

где $\Delta_n(z)$ определено в (3.32) (при соответствии значениях параметров),

$$y_0(\bar{x}) = x_0, \quad y_{j,\nu,\sigma}(\bar{x}) = C_{j,\sigma}(\alpha_{j,\nu}, \bar{x}),$$

а $C_{j,\sigma}$ определены в (6.5).

Заметим, что $\widetilde{u}_n := u_n\left(\bar{y}(\bar{x})\right) \in \mathbb{K}[\bar{x}]$, поскольку для любого элемента $\sigma$ группы Галуа Gal($\mathbb{L}/\mathbb{K}$), где $\mathbb{L} = \mathbb{K}\left(\alpha_{j,\nu}\right)_{1 \leq j \leq m},$ выполнение $\widetilde{u}_n^\sigma = \widetilde{u}_n;$ следовательно, $W_n \in \mathbb{K}[\bar{x}]$.

Аналогично доказательству предложения 6.1 с учетом равенства (6.4) получаем следующие утверждения.

Предложение 6.2. Многочлен $W_n$ либо равен нулю, либо является однопrodным многочленом стелени $n$, причем при $n \to \infty$ справедливо асимптотическую оценку

$$H(W_n) \leqslant (H(q))^{(2/3-\gamma+o(1))n^3}, \quad H_w(W_n) \leqslant (H(q))^{((1-1/\lambda)(2/3-\gamma)+o(1))n^3},$$

еде $\lambda$ и $\gamma$ определяны в (1.1) $u$ (1.24). Далее, равномерно по $\bar{\omega} = (\omega_0, \bar{\omega}_1) = (\omega_0, \omega_{j,\sigma}) \in \mathbb{C}_w^{1+s}$, удовлетворяющим условиям

$$\omega_0 + \sum_{j=1}^{m} \sum_{\sigma=0}^{s_j-1} \omega_{j,\sigma} h^{(\sigma)}(a_j) = 0,$$

при $n \to \infty$ выполняно

$$|W_n(\bar{\omega})|_w \leqslant |\bar{\omega}_1|_w^n |q|_w^{-(\alpha+\gamma+o(1))n^3},$$

еде $\alpha$ определяно в (1.23). Кроме того, для любых $\bar{\omega} \in \mathbb{C}_w^{1+s} \setminus \{\bar{0}\}$ $u n_0 \in \mathbb{Z}_{>0}$ найдется $n \in \mathbb{Z}_{>0}$ из промежутка $n_0 \leqslant n \leqslant n_0 + 2s$, для которого $W_n(\bar{\omega}) \neq 0$.

С помощью леммы 5.1 из предложения 6.2 получаем утверждение теоремы 1.3 (см. заключительный часть п. 6.1).

Замечание 6.1. Небольшие изменения в ходе доказательства позволяют уличить оценки меры линейной независимости в основных теоремах и их следствия. В настоящее момент автор готовит соответствующие результаты к публикации (см. [17]).

Замечание 6.2. В случае, когда $\mathbb{K} = \mathbb{Q}$ и $|\cdot|_\omega = |\cdot|$, качественная часть теоремы 1.2 следует по сути из результатов работы [18].

Автор выражает благодарность В. В. Зудилину за проявленный интерес к работе и ценные указания.

Список литературы

1. M. Amou, K. Väänänen, “Linear independence of the values of $q$-hypergeometric series and related functions”, Ramanujan J., 9:3 (2005), 317–339.
2. M. Amou, M. Katsurada, “Irrationality results for values of generalized Tschakaloff series. II”, J. Number Theory, 104:1 (2004), 132–155.
3. J.-P. Bézivin, “Independance lineaire des valeurs des solutions transcendantes de certaines equations fonctionnelles”, Manuscripta Math., 61:1 (1988), 103–129.
4. J.-P. Bézivin, “Sur les Propriétés Arithmétiques d’une Fonction Entière”, Math. Nachr., 190:1 (1998), 31–42.
5. R. Choulet, “Des résultats d’irrationalité pour deux fonctions particulières”, Collect. Math., 52:1 (2001), 1–20.

6. Ch. Krattenthaler, I. Rochev, K. Väänänen, W. Zudilin, “On the non-quadraticity of values of the q-exponential function and related q-series”, Acta Arith., 136:3 (2009), 243–269.

7. K. Väänänen, “On linear independence of the values of generalized Heine series”, Math. Ann., 325:1 (2003), 123–136.

8. K. Väänänen, W. Zudilin, “Baker-type estimates for linear forms in the values of q-series”, Canad. Math. Bull., 48:1 (2005), 147–160.

9. O. Sankilampi, K. Väänänen, “On the values of Heine series at algebraic points”, Results Math., 50:1–2 (2007), 141–153.

10. T. Matala-Aho, K. Väänänen, “On approximation measures of q-logarithms”, Bull. Austral. Math. Soc., 58:1 (1998), 15–31.

11. M. Haas, “Über die lineare Unabhängigkeit von werten einer speziellen Reihe”, Arch. Math. (Basel), 56:2 (1991), 148–162.

12. J.-P. Bézivin, “Irrationalité de certaines sommes de séries”, Manuscripta Math., 126:1 (2008), 41–47.

13. Г. Харди, Дж. Литтлвуд, Г. Полина, Нерабенстба, ИЛ, М., 1948; пер. с англ.: G.H. Hardy, J.E. Littlewood, G. Polya, Inequalities, Cambridge Univ. Press, Cambridge, 1934.

14. Р. Стенли, Перечислительная комбинаторика, Мир, М., 1990; пер. с англ.: R.P. Stanley, Enumerative combinatorics, Wadsworth Brooks/Cole Math. Ser., Wadsworth & Brooks, Monterey, CA, 1986.

15. Y. Amice, Les nombres p-adiques, Presses Universitaires de France, Paris, 1975.

16. Г. Полина, Г. Серё, Задачи и теоремы из анализа. Ч. 2. Теория функций. Распределение пуляей. Полиномы. Определенели. Теория чисел, Мир, М., 1956; пер. с нем.: G. Polya, G. Szegő, Aufgaben und Lehrsätze aus der Analysis. Zweiter Band. Funktionentheorie, Nullstellen, Polynome, Determinanten, Zahlentheorie, Julius Springer, Berlin, 1925.

17. I. Rochev, New linear independence measures for values of q-hypergeometric series, arXiv:math/1006.5413v1.

18. J.-P. Bézivin, “Indépendance linéaire des valeurs des solutions transcendantes de certaines équations fonctionnelles. Π”, Acta Arith., 55:3 (1990), 233–240.

И. П. Рочев (I. P. Rochev) Поступило в редакцию Московский государственный университет 26.11.2008 им. М.В. Ломоносова 22.10.2009 механико-mатематический факультет E-mail: justrip@rambler.ru
