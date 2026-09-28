Bemerkungen zur Theorie der Diophantischen Approximationen.

Von ALEXANDER OSTROWSKI in Hamburg.
(Aus Mitteilungen an Herrn E. HECKE.)

I.

Nach unserer letzten Unterhaltung habe ich versucht, das Problem der Abschätzung der Summen $S(x)$ mit Hilfe der Kettenbruchtheorie in Angriff zu nehmen, und bin zu sehr einfachen Resultaten gelangt. Insbesondere hat sich ein äußerst elementarer Beweis für den von den Herren HARDY und LITTLEWOOD ausgesprochenen Satz ergeben, daß $\sum_{n=1}^{x} \left( R(n\alpha) - \frac{1}{2} \right) = O(\log x)$ ist im Falle einer Irrationalität mit beschränkten Kettenbruchnennern, also insbesondere für jede reelle quadratische Irrationalität$^1$).

Es sei $\alpha$ eine positive Irrationalzahl mit der Kettenbruchentwickelung$^2$

$$\alpha = a_0 + \frac{1}{a_1} + \frac{1}{a_2} + \dots.$$

Ich bilde die Reihe der Näherungsbrüche von $\alpha$: $\frac{p_i}{q_i}$. Dann gilt

$$q_{i+1} = a_{i+1} q_i + q_{i-1}, \quad q_0 = 1, \quad q_1 = a_1.$$

$(p_i, q_i) = 1$

Ferner gilt bekanntlich

$$\alpha - \frac{p_i}{q_i} = \frac{9_i}{q_i q_{i+1}}, |9_i| < 1.$$

Ich bezeichne nun durch $R(\beta)$ die nicht negative Zahl $\beta - [\beta]$ und betrachte für ganze $x \geq 1$ die Summe

$$S(x) = \sum_{n=1}^{x} \left( R(n\alpha) - \frac{1}{2} \right).$$

$^1)$ G. H. HARDY and J. E. LITTLEWOOD. Some Problems of Diophantine Approximation. Proceedings of the fifth int. congress of math. in Cambridge. 1913. Vol. I, p. 229. Der HARDY-LITTLEWOODsche Beweis dieses Satzes ist meines Wissens bisher noch nicht veröffentlicht worden.

$^2)$ Über die benutzten Sätze der Kettenbruchtheorie vergleiche man etwa O. PERRON, Die Lehre von den Kettenbrüchen, Leipzig und Berlin, 1913, besonders das zweite Kapitel.

Es gibt einen Index $i$, für den

$$q_i \leq x < q_{i+1}$$

ist, und $x$ läßt sich dann in der Form schreiben

(1) $$x = b q_i + x', x' = b' q_{i+1} + x''', \ldots x^{(k)} = b^{(k)} q_{i+1} + x^{(k+1)},$$

wo $b = b^{(0)}$, $b'$, ... ganze positive Zahlen sind und

$$q_i \geq q_{i+1} > x' \geq q_{i+1}, \quad q_{i+1} \geq q_{i+1} > x'' \geq q_{i+1}, \ldots$$

ist. Die Reihe der $x^{(e)}$ bricht mit einem $x^{(k+1)} = 0$ ab.

Für die Summe $S(x)$ erhalte ich nun die folgende Zerlegung

$$S(x) = \sum_{n=1}^{b q_i} \left(R(n\alpha) - \frac{1}{2}\right) = \sum_{n=1}^{b q_i} \left(R(n\alpha) - \frac{1}{2}\right) + \sum_{b q_i+1}^{x} \left(R(n\alpha) - \frac{1}{2}\right) = S_1 + S_2.$$

Hier ist $S_1$ gegeben durch:

$$S_1 = \sum_{1}^{b q_i} \left(R(n\alpha) - \frac{1}{2}\right) = -\frac{b q_i}{2} + \sum_{1}^{b q_i} R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_i q_{i+1}}\right).$$

Wir unterscheiden nun zwei Fälle:

1. $\vartheta_i > 0$. In diesem Falle ist stets

$$R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}} = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}}, \quad 1 \leq n \leq b q_i,$$

da $\frac{n\vartheta_i}{q_i q_{i+1}} < \frac{1}{q_i}$ ist. Daher erhalten wir

$$\sum_{1}^{b q_i} R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}}\) = $\sum_{1}^{b q_i} R\left(\frac{np_i}{q_i}\right) + \sum_{1}^{b q_i} \frac{n\vartheta_i}{q_i q_{i+1}} = b \frac{q_i(q_i-1)}{2q_i} + \frac{b q_i(bq_i+1)\vartheta_i}{2q_i q_{i+1}} = \frac{b q_i}{2} - \frac{b}{2} + \frac{b}{2} \frac{(bq_i+1)\vartheta_i}{q_{i+1}},$$

da $np_i$ modulo $q_i$ bmal die Reste 1, 2, ... $q_i-1$, 0 durchläuft, falls $n$ von 1 bis $bq_i$ läuft. Daher folgt für $S_1$

$$S_1 = -\frac{b}{2} + \frac{b}{2} \frac{(bq_i+1)}{q_{i+1}}\vartheta_i. \quad \vartheta_i > 0$$

2. $\vartheta_i < 0$. In diesem Falle ist, solange $n \neq 0$ (mod $q_i$),

$$R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}}\) = $R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}}, \quad |\frac{n\vartheta_i}{q_i q_{i+1}}| < \frac{1}{q_i}.$$

Ist aber $n \equiv 0$ (mod $q_i$) (und dies findet bmal statt), so ist offenbar

$$R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}}\) = $1 + \frac{n\vartheta_i}{q_i q_{i+1}}.$$

Bei der Summation kommt also noch $b$mal der Summand 1 vor, der im ersten Falle nicht auftrat. Daher ist jetzt

$$S_1 = -\frac{b}{2} + \frac{b}{2} \frac{bq_i + 1}{q_{i+1}} \vartheta_i + b = \frac{b}{2} + \frac{b}{2} \frac{bq_i + 1}{q_{i+1}} \vartheta_i. \quad \vartheta_i < 0$$

Bei der Behandlung von $S_2$ werden wir wieder die Fälle $\vartheta_i \geq 0$ zu unterscheiden haben:

$$S_2 = \sum_{i=1}^{x'} \left( R(n\alpha) - \frac{1}{2} \right) = \sum_{i=1}^{x'} R(bq_i \alpha + n\alpha) - \frac{x'}{2}.$$

1. $\vartheta_i > 0$. Dann ist

$$R(bq_i \alpha + n\alpha) = R(bq_i \alpha) + R(n\alpha).$$

In der Tat ist allgemein $R(\beta + \gamma) = R(\beta) + R(\gamma)$, wenn $R(\beta) + R(\gamma) < 1$ ist. Nun ist aber

$$R(bq_i \alpha) = R\left(\frac{bq_i p_i}{q_i} + bq_i \frac{\vartheta_i}{q_i q_{i+1}}\right) = \frac{bq_i \vartheta_i}{q_i q_{i+1}},$$

$$R(n\alpha) = R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_i q_{i+1}}\right) = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}},$$

$$R(bq_i \alpha) + R(n\alpha) =$$

$$= R\left(\frac{np_i}{q_i}\right) + \frac{bq_i}{q_i q_{i+1}} \vartheta_i + \frac{n\vartheta_i}{q_i q_{i+1}} = R\left(\frac{np_i}{q_i}\right) + \frac{(bq_i + n)\vartheta_i}{q_i q_{i+1}}.$$

Und dies ist sicher < 1, da $R\left(\frac{np_i}{q_i}\right)$ jedenfalls um $\frac{1}{q_i}$ kleiner ist als 1 und $\frac{\vartheta_i}{q_i} \frac{bq_i + n}{q_{i+1}} < \frac{1}{q_i}$ ist, da $bq_i + n \leq x < q_{i+1}$ ist. Daher erhalten wir schließlich:

$$R(bq_i \alpha + n\alpha) = \frac{bq_i \vartheta_i}{q_i q_{i+1}} + R(n\alpha),$$

$$\sum_{i=1}^{x'} R(bq_i \alpha + n\alpha) = \frac{x' bq_i \vartheta_i}{q_i q_{i+1}} + S(x') + \frac{x'}{2},$$

$$S_2 = \frac{x' bq_i \vartheta_i}{q_i q_{i+1}} + S(x'). \quad \vartheta_i > 0$$

2. $\vartheta_i < 0$. Dann ist

$$R(bq_i \alpha + n\alpha) = R(bq_i \alpha) + R(n\alpha) - 1.$$

In der Tat ist, da $0 < n < q_i$ ist,

$$R(bq_i \alpha) = R\left(\frac{bq_i p_i}{q_i} + \frac{bq_i \vartheta_i}{q_i q_{i+1}}\right) = 1 + \frac{bq_i \vartheta_i}{q_i q_{i+1}},$$

$$R(n\alpha) = R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_i q_{i+1}}\right) = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_i q_{i+1}},$$

$$R(bq_i \alpha) + R(n\alpha) = R\left(\frac{np_i}{q_i}\right) + 1 + \frac{(bq_i + n)\vartheta_i}{q_i q_{i+1}} > 1,$$

da $R\left(\frac{n p_i}{q_i}\right) \geq \frac{1}{q_i}$ und $\left|\frac{(b q_i + n) \vartheta_i}{q_i q_{i+1}}\right| < \frac{1}{q_i}$ ist, wegen $b q_i + n \leq x < q_{i+1}$.

Daher ist jetzt:

$$\sum_1^{x'} R((b q_i + n) \alpha) - \frac{x'}{2} = \sum_1^{x'} R(n \alpha) - \frac{x'}{2} + \frac{x' b q_i \vartheta_i}{q_i q_{i+1}} = S(x') + \frac{x' b q_i \vartheta_i}{q_i q_{i+1}},$$

$$S_2 = \frac{x' b \vartheta_i}{q_{i+1}} + S(x').$$

$\vartheta_i < 0$

Zusammenfassend erhalten wir für $S(x)$:

$$\begin{cases}
S(x) = -\frac{b^{(0)}}{2} + \frac{(b^{(0)} q_i + 2 x' + 1) b^{(0)} \vartheta_i}{2 q_{i+1}} + S(x'), & \vartheta_i > 0 \\
S(x) = \frac{b^{(0)}}{2} + \frac{(b^{(0)} q_i + 2 x' + 1) b^{(0)} \vartheta_i}{2 q_{i+1}} + S(x') & \vartheta_i < 0
\end{cases}$$

oder

(2) $S(x) = \nu_i + S(x')$, $\nu_i = -\frac{b^{(0)}}{2} \left(1 - \frac{(b q_i + 2 x' + 1) |\vartheta_i|}{q_{i+1}}\right)$ sign $\vartheta_i$.

Und hier ist, wegen $b q_i + 2 x' + 1 < q_{i+1} + q_i \leq 2 q_{i+1}$,

$$|\nu_i| < \frac{b^{(0)}}{2}$$.

Daher ist insbesondere

$$|S(x)| = \left| \sum_{e=0}^{k} \nu_{i_e} \right| \leq \frac{1}{2} \sum_{e=0}^{k} b^{(e)} \leq \frac{1}{2} \sum_{e=0}^{k} a_{i_e+1},$$

da $b^{(e)} \leq a_{i_e+1}$ ist.

Um unsere Formel anzuwenden, nehmen wir zunächst an, daß alle Kettenbruchnenner $a_i$ von $\alpha$ beschränkt sind:

$$a_i \leq A.$$

Daher erhalten wir für $S(x)$ wegen $b^{(e)} \leq a_{i_e+1} \leq A$ die Abschätzung (für $x > 10$)

$$|S(x)| \leq \frac{A}{2} (n(q_i) + 1),$$

wo $n(x)$ die Anzahl der $a_i (i > 0)$ bedeutet, die in der Kettenbruchentwicklung von $\frac{p_i}{q_i}$ vorkommen. Für $n(q_i)$ besteht aber bekanntlich die leicht beweisbare Abschätzung

$$n(q_i) \leq \frac{\log q_i}{\log \frac{1+\sqrt{5}}{2}}^3).$$

3) Vgl. P. BACHMANN. Niedere Zahlentheorie I, p. 117. Übrigens folgt aus $q_i = a_i q_{i-1} + q_{i-2} > 2 q_{i-2} > 4 q_{i-1} > \ldots > 2^{\frac{i-1}{2}}$ ohne weiteres $n(q_i) \leq \frac{2}{\log 2} \log q_i + 1$.

So ergibt sich schließlich die Abschätzung (für $x > 10$)

$$|S(x)| \leq \frac{3}{2} A \log x,$$

in der die Hardy-Littlewoodsche Behauptung enthalten ist.

Wir wollen nun die allgemeinere Annahme machen, daß für feste $c$, $r$ und für alle $i$ stets

$$q_{i+1} < c q_i^r. \quad c > 0, r > 1$$

Wollen wir dann $x$ nach den $q_i$ zu entwickeln, so suchen wir vor allem ein $i$, für welches

$$q_i \leq x < q_{i+1}$, also auch $q_i \leq x < c q_i^r$$

ist. Daraus folgt aber

$$q_i \leq \left( \frac{x}{c} \right)^{\frac{1}{r}} = \frac{1}{c_1} x^{\frac{1}{r}},$$

wo $c_1$ (ebenso wie weiter $c_2, c_3, \ldots$) eine weitere nur von $c$ und $r$ abhängige positive Konstante ist. Daher folgt für $b^{(0)}$

$$b^{(0)} \leq \frac{x}{q_i} < c_1 x^{1-\frac{1}{r}}$$

und entsprechend für $b'$, $b''$, $\ldots b^{(e)}$, $\ldots$

$$b^{(e)} < c_1 \left(x^{(e)}\right)^{1-\frac{1}{r}} < c_1 x^{1-\frac{1}{r}}.$$

Da die Anzahl der $b^{(e)}$ nach dem Obigen $\leq 3 \log x$ ist, erhält man hieraus bereits die rohe Abschätzung (für $x > 10$):

$$|S(x)| \leq \frac{3}{2} c_1 x^{1-\frac{1}{r}} \log x.$$

Man kann den Faktor $\log x$ aber durch die folgende Überlegung wegschaffen: Wir bezeichnen durch $\varepsilon$ die positive Zahl $\frac{1}{2} \left(1 - \frac{1}{r}\right)$ und suchen nach denjenigen $b^{(e)}$, die $\geq x^{1-\frac{1}{r}-\varepsilon}$ sind. Gibt es keine solche, so erhalten wir für $S(x)$

$$|S(x)| \leq 5 x^{\frac{1}{2} \left(1-\frac{1}{r}\right)} \log x \leq c_2 x^{1-\frac{1}{r}}.$$

Gibt es aber solche, so sei $b^{(e)}$ das erste derartige $b$. Dann gilt

$$\frac{x^{(e)}}{q_{i_e}} > x^{1-\frac{1}{r}-\varepsilon}, \quad q_{i_e} < \frac{x^{(e)}}{x^{1-\frac{1}{r}-\varepsilon}} \leq \frac{x}{x^{1-\frac{1}{r}-\varepsilon}} = x^{\frac{1}{2} \left(1+\frac{1}{r}\right)}.$$

Daher gilt

$$x^{(e+1)} < x^{\frac{1}{2}\left(1 + \frac{1}{r}\right)}, \quad |S(x^{(e+1)})| < c_3 x^{\frac{1}{2}\left(1 - \frac{1}{r}\right)\left(1 + \frac{1}{r}\right)} \log x < 2c_4 x^{1 - \frac{1}{r}}.$$

Ebenso gilt für die Summe der $b$ vor $b^{(e)}$:

$$\sum_{i=0}^{e-1} b^{(i)} \leq 8 x^{\frac{1}{2}\left(1 - \frac{1}{r}\right)} \log x < 2c_5 x^{1 - \frac{1}{r}}.$$

Endlich gilt auch für $b^{(e)}$

$$b^{(e)} < 2c_1 x^{1 - \frac{1}{r}}.$$

Zusammenfassend erhalten wir für $S(x)$

$$|S(x)| < c_4 x^{1 - \frac{1}{r}} + c_5 x^{1 - \frac{1}{r}} + c_1 x^{1 - \frac{1}{r}} = c_6 x^{1 - \frac{1}{r}}.$$

Es sei z. B. $\alpha$ eine algebraische Zahl $n^{\text{ten}}$ Grades. Dann gilt nach einem Satze von Herrn C. SIEGEL$^4$ für ganze $p, q (q > 0)$ stets die Ungleichung

$$\left| \alpha - \frac{p}{q} \right| > \frac{\gamma}{q^2 \sqrt{n}},$$

wo $\gamma$ eine nur von $\alpha$ abhängige Konstante $> 0$ ist. Ist andererseits $\frac{p_i}{q_i}$ ein Näherungswert von $\alpha$, der sich aus der Kettenbruchentwickelung ergibt, so gilt

$$\left| \alpha - \frac{p_i}{q_i} \right| < \frac{1}{q_i q_i + 1}.$$

Aus diesen beiden Ungleichungen folgt

$$q_{i+1} < \frac{1}{\gamma} q_i^{2 \sqrt{n} - 1}.$$

Daher ist für eine algebraische Irrationalität $n^{\text{ten}}$ Grades $r \leq 2\sqrt{n} - 1$ und

$$|S(x)| < c_6 x^{1 - \frac{1}{2\sqrt{n} - 1}}.$$

Herr C. STÖRMER hat für Verhältnisse von Logarithmen algebraischer Zahlen und für Verhältnisse von Werten inverser trigonometrischer Funktionen (arcsin, arctg) von algebraischen Zahlen eine ähnliche Ungleichung bewiesen$^5$:

$^4)$ C. SIEGEL. Approximation algebraischer Zahlen. Math. Zeitschrift, Bd. 10 (1921), pp. 173–213. Der Exponent von $q$ läßt sich sogar, wie Herr SIEGEL beweist, durch Min $\lambda=1,\ldots,n \left(\frac{n}{\lambda+1} + \lambda\right) + \varepsilon$ ersetzen, wo $\varepsilon$ eine beliebige positive Zahl ist.

$^5)$ C. STÖRMER. Quelques propriétés arithmetiques des intégrales elliptiques et leurs applications à la théorie des fonctions entières transcendants. Acta math., Bd. 27 (1903), pp. 185–208.

$$\left| \alpha - \frac{p}{q} \right| > e^{-\lambda q}, \quad (p, q \text{ ganz; } q \text{ positiv})$$

wo $\lambda$ eine positive, nur von $\alpha$ abhängige Konstante ist. Sind nun $\frac{p_i}{q_i}$ die Näherungsbrüche, die sich aus der Kettenbruchentwicklung einer solchen Zahl $\alpha$ ergeben, so gilt dann

$$q_{i+1} < e^{\lambda q_i}.$$

Man erhält hieraus leicht durch die Anwendung derselben Schlußweise wie oben

$$|S(x)| = \left| \sum_{1}^{x} \left( R(n\alpha) - \frac{1}{2} \right) \right| < c \frac{x}{\log x},$$

wenn $\alpha$ eine Irrationalität ist, auf welche sich der STÖRMERsche Satz bezieht.

Ebenso hat Herr STÖRMER⁶) für solche reelle Irrationalitäten, die sich in der Form darstellen lassen

$$\alpha = \frac{\int_{z_1}^{z_1'} \frac{dz}{\sqrt{4z^3 - g_2 z - g_3}}}{\int_{z_2}^{z_2'} \frac{dz}{\sqrt{4z^3 - g_2 z - g_3}}},$$

wo $z_1, z'_1, z_2, z'_2, g_2, g_3$ algebraische Zahlen sind, das Bestehen einer ähnlichen Ungleichung

$$\left| \alpha - \frac{p}{q} \right| > e^{-\lambda q^2}$$

für ganze $p, q (q > 0)$ mit einem nur von $\alpha$ abhängigen $\lambda$. Unsere Schlußweise ergibt für solche $\alpha$

$$|S(x)| < c \frac{x}{\sqrt{\log x}}.$$

Man kann aus den obigen Resultaten noch ein weiteres Resultat herleiten, welches sich auf die Summen von der Form bezieht⁷):

$$\bar{S}_\alpha(x) = \sum_{1}^{x} (-1)^n R(n\alpha) = -\sum_{1}^{x} \left( R(n\alpha) - \frac{1}{2} \right) + 2 \sum_{1}^{x} \left( R(n \cdot 2\alpha) - \frac{1}{2} \right) + \delta_x,$$

⁶) A. a. O.

⁷) Solche Summen erwähnen die Herren HARDY und LITTLEWOOD am Schlusse ihrer großen Acta-Abhandlung: Some Problems of Diophantine Approximation. Acta math., Bd. 37 (1914), pp. 155—239.

wo $\delta_x$ gleich 0 oder $-\frac{1}{2}$ ist, je nachdem, ob das ganze positive $x$ gerade oder ungerade ist.

Um für $\bar{S}(x)$ dieselben Abschätzungen herzuleiten wie für $S(x)$, brauchen wir nur folgendes zu beweisen:

Gilt für die Nenner $q_i$ der Näherungsbrüche von $\alpha$ die Abschätzung

$$q_{i+1} < \varphi(q_i),$$

wo $\varphi(y)$ eine nicht abnehmende Funktion von $y$ ist, die für positive $y > 1$ die Eigenschaften besitzt: $\varphi(y) \geq y$, $\varphi(2y) \geq 2\varphi(y)$, so gilt eine analoge Abschätzung $\bar{q}_{i+1} < \varphi(4\bar{q}_i)$ auch für die Nenner $\bar{q}_i$ der Näherungsbrüche $\frac{\bar{p}_i}{\bar{q}_i}$ von $2\alpha$.

Denn angenommen, es wäre für ein $i$

$$\bar{q}_{i+1} \geq \varphi(4\bar{q}_i).$$

Dann würde

$$\left| 2\alpha - \frac{\bar{p}_i}{\bar{q}_i} \right| < \frac{1}{\bar{q}_i \varphi(4\bar{q}_i)}, \quad \left| \alpha - \frac{\bar{p}}{2\bar{q}} \right| < \frac{1}{2\bar{q}_i \varphi(4\bar{q}_i)} < \frac{1}{2 \cdot (2\bar{q}_i)^2}.$$

sein, daher müßte bekanntlich $\frac{\bar{p}_i}{2\bar{q}_i}$ ein Näherungsbruch $\frac{p_i}{q_i}$ von $\alpha$ sein$^8$).

Nun ist aber bekanntlich$^9$

$$\left| \alpha - \frac{p_i}{q_i} \right| > \frac{1}{q_i(q_{i+1}+q_i)} > \frac{1}{q_i(\varphi(q_i)+q_i)} > \frac{1}{\frac{3}{2}q_i\varphi(q_i)}$$

Daher müßte

$$\frac{1}{\frac{3}{2}q_i\varphi(q_i)} < \frac{1}{2\bar{q}_i \varphi(4\bar{q}_i)}$$

sein. Nun ist aber $\bar{q}_i$ gleich $q_i$ oder $\frac{q_i}{2}$. Daher ist

$$\frac{1}{2\bar{q}_i \varphi(4\bar{q}_i)} \leq \frac{1}{q_i\varphi(2q_i)} \leq \frac{1}{2q_i\varphi(q_i)}$$

Dies widerspricht aber der obigen Ungleichung. Die hiermit bewiesene Tatsache gestattet nun ohne weiteres alle Abschätzungen, die wir für $S(x)$ hergeleitet haben, auf $\bar{S}(x)$ zu übertragen. Hat z. B. $\alpha$ beschränkte Kettenbruchnenner $a_i \leq A$, so ist $q_{i+1} \leq (A+1)q_i$. Für $2\alpha$ gilt dann

$^8)$ PERRON, a. a. 0., p. 45.
$^9)$ PERRON, a. a. 0., p. 44.

$\bar{q}_{i+1} \leq (4A + 4) q_i$, so daß auch die Kettenbruchnenner von $2\alpha$ beschränkt und $<4A + 4$ sind. Daher erhalten wir für $\bar{S}(x)$ für $x > 10$
$$|\bar{S}(x)| \leq 27 A \log x = O(\log x).$$

Und auch in allen anderen von uns behandelten Fällen erhalten wir eine Abschätzung für $\bar{S}(x)$ von derselben Größenordnung wie für $S(x)$.

II.

Inzwischen habe ich gefunden, daß man mit derselben Methode, die ich zum Beweise der HARDY-LITTLEWOODschen Behauptung über $S(x)$ für Irrationalitäten mit beschränkten Kettenbruchnennern angewandt habe, noch eine weitere Frage vollständig erledigen kann, nämlich inwiefern diese Abschätzung die beste ist. Diese Frage werfen die Herren HARDY und LITTLEWOOD in ihrem Cambridger Vortrag mit folgenden Worten auf$^{10}$): We are not able to show, that, for every irrational $\Theta$ (or even for every $\Theta$ of the special class of Theorem 5 [es sind dies reelle Irrationalitäten mit beschränkten Kettenbruchnennern]).
$s_n$ [durch $s_n$ bezeichnen HARDY und LITTLEWOOD die hier mit $S(n)$ bezeichneten Summen] is sometimes effectively of the order of $\log n$. The class in question includes values of $\Theta$ for which this is so, but for anything we have proved to the contrary, there may be values of $\Theta$ for which $s_n = O(1)$. And when we consider, instead of $s_n$, the corresponding Cesàro means of order 1, this phenomenon does actually occur... Ich werde nämlich beweisen: Ist $\alpha$ eine beliebige reelle Irrationalität, so gibt es eine solche unendliche Folge ganzer positiver Zahlen $x_1, x_2, \ldots, x_n, \ldots (x_n < x_{n+1})$, daß
$$\lim_{\log x_n} |S(x_n)| > 0$$

ist. Ist aber $\alpha$ eine reelle Irrationalität mit beschränkten Kettenbruchnennern, so werde ich sogar beweisen:
$$\lim_{\log x} S(x) > 0, \quad \lim_{\log x} S(x) < 0.$$

Es möge zunächst ein Hilfssatz bewiesen werden: Ist
$$\frac{p}{q} = a_0 + \frac{1}{a_1} + \dots + \frac{1}{a_n}$$

die Kettenbruchentwicklung von $\frac{p}{q}$, so gilt für die Summe der $a_k$:
$$\sum_{k=1}^{n} a_k > \log q.$$

$^{10}$ Am zuerst (in der Fußnote $^1$)) zitierten Orte, p. 229.

In der Tat sei $\frac{p_0}{q_0}, \frac{p_1}{q_1}, \ldots, \frac{p_{n-1}}{q_{n-1}}, \frac{p_n}{q_n} = \frac{p}{q}$ die Folge der Näherungsbrüche von $\frac{p}{q}$. Dann folgt aus $q_i = a_i q_{i-1} + q_{i-2} (i \geq 2)$

$$q_i \leq (a_i + 1) q_{i-1} \leq (a_i + 1) (a_{i-1} + 1) q_{i-2} \leq \ldots$$

$$\leq (a_i + 1) (a_{i-1} + 1) \ldots (a_2 + 1) (a_1 + 1) < e^{a_i} e^{a_{i-1}} \ldots e^{a_1} \leq e^{\sum_{i=1}^{i} a_k},$$

$$\sum_{i=1}^{i} a_k > \log q_i.$$

Hieraus folgt unsere Behauptung für $n = i \geq 2$, und für $n = 1$ ergibt sie sich direkt ohne weiteres.

Hieraus folgt insbesondere, daß für eine reelle Irrationalität

$$\alpha = a_0 + \frac{1}{a_1} + \ldots$$

mit beschränkten Kettenbruchnennern $(a_n \leq A)$ der Index $n$ eines Nenners $q_n$ der Näherungsbrüche die Ungleichung befriedigt:

$$n \geq \frac{1}{A} \log q_n.$$

Wir beweisen zunächst unsere oben ausgesprochenen Behauptungen für den Fall einer reellen Irrationalität $\alpha = a_0 + \frac{1}{a_1} + \ldots$ mit beschränkten Kettenbruchnennern $a_i \leq A$. Wir bezeichnen die Nenner der zugehörigen Näherungsbrüche wieder durch

$$q_0 = 1, q_1 = a_1, q_2, q_3, \ldots$$

und betrachten die Folge der Zahlen $x_i$, die durch die Gleichungen definiert sind:

$$x_1 = q_4, x_2 = q_8 + q_4, x_3 = q_{12} + x_2, \ldots, x_i = q_{4i} + x_{i-1}, \ldots$$

Dann besteht für jedes $i$ die Ungleichung

$$x_i < q_{4i+1} < q_{4i+4}.$$

In der Tat gilt sie für $i = 1$. Gilt sie aber für die ersten $i - 1$ Zahlen $x$, so gilt sie wegen

$$x_i = q_{4i} + x_{i-1} < q_{4i} + q_{4i-8} < q_{4i} + q_{4i-1} \leq a_{4i+1} q_{4i} + q_{4i-1} = q_{4i+1}$$

auch für das $x_i$.

Entwickelt man also $x_i$ nach den $q_n$ nach dem Schema (1), so sind alle $b : b^{(0)}, b', b''$, ... gleich 1 zu setzen, und es gilt dann

$$x' = x_{i-1}, x'' = x_{i-2}, \ldots, x^{(e)} = x_{i-e}, x^{(i)} = 0; i_1 = 4(i-1), \ldots, i_e = 4(i-e), \ldots$$

Daher ergibt die Formel (2), wegen sign $\vartheta_n = (-1)^n$, sign $\vartheta_{4n} = +1$:

$$S(x_i) = -\left(\frac{1}{2} - \frac{(q_{4i}+2x_{i-1}+1)\vartheta_{4i}}{2q_{4i+1}}\right) + S(x_{i-1}) = -\sum_{n=1}^{i}\left(\frac{1}{2} - \frac{(q_{4n}+2x_{n-1}+1)\vartheta_{4n}}{2q_{4n+1}}\right).$$

Nun ist aber für jedes $n \geq 1$ (für $n = 1$ ist $x_0 = 0$ zu setzen)

$$1 - \frac{(q_{4n}+2x_{n-1}+1)\vartheta_{4n}}{q_{4n+1}} > \frac{q_{4n+1}-q_{4n}-2x_{n-1}-1}{q_{4n+1}} > \frac{q_{4n}+q_{4n-1}-q_{4n}-2q_{4n-8}}{q_{4n+1}} \geq \frac{q_{4n-2}-q_{4n-8}}{q_{4n+1}} \geq \frac{q_{4n-4}}{q_{4n+1}} > \frac{q_{4n-4}}{q_{4n-4}(A+1)^5} = \frac{1}{(A+1)^5}.$$

Folglich ist

$$S(x_i) < -\sum_{n=1}^{i}\frac{1}{2(A+1)^5} = \frac{-i}{2(A+1)^5}.$$

Andererseits ist $x_i < q_{4i+1}$ und $\log q_{4i+1} \leq A(4i+1)$. Daher folgt, wenn $x$ ganze positive Werte durchläuft:

$$\lim_{x=\infty} \frac{S(x)}{\log x} \leq \lim_{i=\infty} \frac{S(x_i)}{\log x_i} \leq \lim_{i=\infty} \frac{-i}{2(A+1)^6(4i+1)} = -\frac{1}{8(A+1)^6}.$$

Genau ebenso beweist man, mit Hilfe der Folge

$$y_1 = q_5, y_2 = q_9 + q_5, y_3 = q_{13} + y_2, \ldots, y_i = q_{4i+1} + y_{i-1}, \ldots,$$

daß

$$\lim_{x=\infty} \frac{S(x)}{\log x} \geq \lim_{x=\infty} \frac{S(y_i)}{\log y_i} = \frac{1}{8(A+1)^6},$$

womit unsere Behauptungen, sofern sie sich auf reelle Irrationalitäten mit beschränkten Kettenbruchnennern beziehen, erwiesen sind.

Es sei nunmehr $\alpha = a_0 + \frac{1}{a_1} + \frac{1}{a_2} + \dots$ eine beliebige reelle Irrationalität.

Wir betrachten für irgendein hinreichend großes gerades $i$ die Folge der Kettenbruchnener

$$a_1, a_2, \ldots, a_i.$$

Nach dem vorhin Bewiesenen ist

$$\sum_{1}^{i} a_k > \log q_i.$$

Wir fassen eine von den beiden Summen

(3) $$a_1 + a_3 + a_5 + \ldots + a_{i-1}, \quad a_2 + a_4 + \ldots + a_i$$

ins Auge, die nicht kleiner ist als die andere. Es sei dies etwa für die erste Summe der Fall. Dann muß

$$a_1 + a_3 + \ldots + a_{i-1} > \frac{1}{2} \log q_i$$

sein. Wir streichen nun unter den Zahlen $a_1, a_3, \ldots, a_{i-1}$ alle diejenigen $a_k$, die selbst den Wert 1 haben und denen dabei ein $a_{k-1} > 1$ oder überhaupt kein $a_k$ unmittelbar vorangeht. Wir ordnen sodann die übriggebliebenen $a_k$ mit ungeraden Indizes $k$ nach den wachsenden Indizes

und behaupten, daß

$$\sum_{1}^{e} a^{(k)} > \frac{1}{4} \log q_i - 1$$

ist. Wäre dies nicht der Fall, so würde die Anzahl der weggelassenen $a_k$ größer als $\frac{1}{2} \sum_{0}^{i-1} a_{2k+1} + 1$ sein. Die Summe derjenigen $a_k$, die den weggelassenen unmittelbar vorangehen, wäre dann $> \sum_{0}^{i-1} a_{2k+1}$, daher wäre $a_2 + a_4 + \ldots + a_i > a_1 + a_8 + \ldots + a_{i-1}$, entgegen der Annahme.

Wir betrachten nun die Summen aus den $a^{(1)}, \ldots, a^{(e)}$: $s_1 = a^{(1)} + a^{(5)} + a^{(9)} + \ldots, s_2 = a^{(2)} + a^{(6)} + \ldots, s_3 = a^{(8)} + a^{(7)} + \ldots, s_4 = a^{(4)} + a^{(8)} + \ldots$

Wegen $s_1 + s_2 + s_3 + s_4 = \sum_{1}^{e} a^{(k)} > \frac{1}{4} \log q_i - 1 > \frac{1}{5} \log q_i$ muß wenigstens eine von diesen Summen größer als $\frac{1}{20} \log q_i$ sein. Es sei dies etwa für die erste der Fall. Dann haben wir in der Folge der Kettenbruchnener, die in dieser Summe auftreten (es sei ihre Anzahl etwa durch $\nu$ bezeichnet):

$$a^{(4\nu-8)} = a_{i_1}, \quad a^{(4\nu-7)} = a_{i_2}, \ldots, \quad a^{(5)} = a_{i_{\nu-1}}, \quad a^{(1)} = a_{i_\nu}$$

eine Folge mit folgenden Eigenschaften: 1. Die Differenzen $a_{i_k} - a_{i_{k+1}}$ sind wenigstens gleich 8. 2. Ist ein $a_{i_k}$ unter diesen gleich 1, so ist das vorhergehende $a(a_{i_k}-1)$ auch gleich 1. 3. Die Summe der $a_{i_k}$ ist größer als $\frac{1}{20} \log q_i$, wo $i$ nicht kleiner ist als alle Indizes $i_k$. 4. Alle $i_k$ sind ungerade (oder alle gerade). Wir ordnen nun jedem $a_{i_k}$ eine Zahl $b_k$ zu, indem wir setzen

$$b_k = \left[ \frac{a_{i_k}}{2} \right] (a_{i_k} \geq 2), \quad b_k = 1 (a_{i_k} = 1).$$

Weiter setzen wir

$$x = b_1 q_{i_1-1} + b_2 q_{i_2-1} + \ldots + b_\nu q_{i_\nu-1}, x = b_1 q_{i_1-1} + x', x' = b_2 q_{i_2-1} + x'',\ldots$$

Dann gilt, wie wir nun zeigen wollen, allgemein

$$x^{(k)} < q_{i_k+1}.$$

Denn für $k = \nu-1$ ist dies richtig, wegen $x^{(\nu-1)} = b_\nu q_{i_\nu-1} \leq a_{i_\nu} q_{i_\nu-1} \leq q_{i_\nu}$.

Ist aber dies für $k = \nu-1, \nu-2, \ldots, \nu-k$ richtig, so folgt für $x^{(\nu-k-1)}$:

$$x^{(\nu-k-1)} = b_{\nu-k} q_{i_\nu-k-1} + x^{(\nu-k)} \leq a_{i_\nu-k} q_{i_\nu-k-1} + q_{i_\nu-k+1} < a_{i_\nu-k} q_{i_\nu-k-1} + q_{i_\nu-k-2} = q_{i_\nu-k}.$$

Daher erhalten wir für $S(x)$, da alle $\vartheta_{i-1}$ dasselbe Vorzeichen haben (nach unserer Annahme sind alle $\vartheta_{i_k-1}$ positiv):

$$S(x) = -\sum_{k=1}^{\nu} \frac{b_k}{2} \left( 1 - \frac{\left(b_k q_{i_k-1} + 2 x^{(k)} + 1\right) |\vartheta_{i_k-1}|}{q_{i_k}} \right),$$

wo $x^{(\nu)} = 0$ zu setzen ist.

Der Koeffizient von $\frac{b_k}{2}$ ist aber für $k < \nu$ größer als

$$\frac{(a_{i_k}-b_k) q_{i_k-1} + q_{i_k-2} - 2 q_{i_k+1}}{q_{i_k}}$$

und dies ist für $a_{i_k} \geq 2$, da $q_{i_k-2} > 2 q_{i_k-4} > 2 q_{i_k+1}$ ist,

$$> \frac{\frac{a_{i_k}}{2} q_{i_k-1}}{a_{i_k} q_{i_k-1} + q_{i_k-2}} > \frac{1}{4}.$$

Für $a_{i_k} = 1$ aber ist nach unserer Annahme auch $a_{i_k-1} = 1$. Daher ist dann

$$1 - \frac{\left(b_k q_{i_k-1} + 2 x^{(k)} + 1\right) |\vartheta_{i_k-1}|}{q_{i_k}} > \frac{q_{i_k-2} - 2 q_{i_k+1}}{q_{i_k-1} + q_{i_k-2}} = \frac{q_{i_k-2} - 2 q_{i_k+1}}{2 q_{i_k-2} + q_{i_k-3}}.$$

Wegen

$$q_{i_k-2} > 2 q_{i_k-4} > 4 q_{i_k-6} > 4 q_{i_k+1}, \quad q_{i_k-3} < q_{i_k-2}$$

ist aber dieser Ausdruck

$$\frac{q_{i_k}-2}{3 q_{i_k}-2} = \frac{1}{6}$$

Der Wert der Klammer ist also in beiden Fällen $> \frac{1}{6}$ und dasselbe gilt auch für $k=\nu(x^{(\nu)}=0)$. So folgt

$$|S(x)| > \sum_{k=1}^{\nu} \frac{b_k}{12} \geq \sum_{k=1}^{\nu} \frac{a_{i_k}}{36} > \frac{1}{36 \cdot 20} \log q_i.$$

Andererseits ist $x=x^{(0)} < q_{i_1} \leq q_i$. Daher gilt

$$|S(x)| > \frac{1}{720} \log x.$$

Und zu derselben Ungleichung führt die Annahme, daß von den Summen (3) die zweite größer ist als die erste. Da wir nun beliebig große $q$ zugrunde legen können, ergibt sich daher

$$\lim_{\log x} |S(x)| \geq \frac{1}{720} > 0.$$

Unsere Überlegung gestattet aber nicht etwa zu beweisen, daß beide Relationen stets notwendig gelten muß. Wir werden nun beweisen, daß beide Relationen zugleich bei einer festen reellen Irrationalität $\alpha$ nicht notwendig erfüllt sein müssen. Es kann vorkommen, daß die positiven oder die negativen Werte der Summe $S(x)$ von wesentlich kleinerer Ordnung sind als $\log x$. Wir wollen beweisen, daß wenn $\varphi(x)$ eine monoton, aber noch so langsam ins Unendliche wachsende Funktion von $x$ ist, sich stets solche $\alpha$ finden lassen, daß

$$\lim_{x=\infty} S(x)/\varphi(x) \leq 0$$

ist, und ebenso solche, für die

$$\lim_{x=\infty} S(x)/\varphi(x) \geq 0$$

ist. Zu dem Zwecke definieren wir $\alpha$ durch den Kettenbruch:

$$\alpha = \frac{1}{1} + \frac{1}{a_2} + \frac{1}{1} + \frac{1}{a_4} + \frac{1}{1} + \frac{1}{a_6} + \dots.$$

Hier sind also alle Kettenbruchnner mit ungeraden Indizes gleich 1. Für die Kettenbruchnner mit geraden Indizes wählen wir aber solche Zahlen, die sehr rasch anwachsen. Ist nun ein $x$ durch seine Entwicklung nach den zugehörigen $q_i$ gegeben:

$$x = b q_i + x', x' = b' q_i + x'' , \ldots , x^{(k-1)} = b^{(k-1)} q_{i-k-1} + x^{(k)}, x^{(k)} = 0, (b = b^{(0)}),$$

so ergibt sich dann für $S(x)$ aus der Formel (2)

$$S(x) = \sum_{e=0}^{k-1} v_{i_e}, v_{i_e} = -\frac{b^{(e)}}{2} \left( 1 - \frac{(b^{(e)} q_{i_e} + 2 x^{(e+1)} + 1) |\vartheta_{i_e}|}{q_{i_e}+1} \right) \text{sign } \vartheta_{i_e}.$$

Ist $\vartheta_{i_e} > 0$, $i_e$ gerade, so ist $b^{(e)}$ gleich 1. Da der Ausdruck in der Klammer in $v_{i_e}$ absolut $\leq 1$ ist, ist dann

$$v_{i_e} > -\frac{1}{2}.$$

Ist aber $\vartheta_{i_e} < 0$, so ist $i_e$ ungereade. Solange der Ausdruck in der Klammer $> 0$ ist, ist $v_{i_e} > 0$. Ist aber $v_{i_e}$ negativ, so gilt die Abschätzung

$$v_{i_e} > \frac{b^{(e)}}{2} \left( \frac{q_{i_e+1} - b^{(e)} q_{i_e} - 2 x^{(e+1)} - 1}{q_{i_e+1}} \right) =$$

$$= \frac{b^{(e)}}{2} \left( \frac{(a_{i_e+1} - b^{(e)} q_{i_e} + q_{i_e}-1 - 2 x^{(e+1)} - 1)}{a_{i_e+1} q_{i_e} + q_{i_e}-1} \right) > \frac{-2 q_{i_e}}{a_{i_e+1} q_{i_e} + q_{i_e}-1}$$

$$> \frac{-a_{i_e+1} q_{i_e}}{a_{i_e+1} q_{i_e} + q_{i_e}-1} > -1.$$

Daher folgt für $S(x)$

$$S(x) > -i.$$

Nun gilt aber für $q_i$ die Ungleichung ($i > 1$)

$$q_i > a_1 a_2 a_3 \ldots a_i = a_2 a_4 a_5 \ldots$$

Aus ihr folgt, daß man die $a_{2m}$ so rasch anwachsen lassen kann, daß $i$ als Funktion des Näherungsnenners $q_i$ beliebig langsam anwächst, so daß man für $q_i \to \infty$

$$\frac{i}{\varphi(q_i)} \to 0$$

hat. Dann folgt aber, da $x \geq q_i$ ist:

$$\lim_{x \to 0} \frac{S(x)}{\varphi(x)} \geq \lim_{x \to 0} \frac{-i}{\varphi(q_i)} = 0.$$

Und ebenso kann man erreichen, indem man alle $a_i$ mit geraden Indizes gleich 1 annimmt und $a_i$ mit ungeraden Indizes sehr stark anwachsen läßt, daß

$$\lim_{x \to 0} \frac{S(x)}{\varphi(x)} \leq 0$$

wird.

Es erhebt sich hier noch die Frage, ob es solche Irrationalitäten $\alpha$ gibt, für die etwa die positiven oder die negativen Werte von $S(x)$ absolut beschränkt bleiben, oder ob für jede reelle Irrationalität $\alpha S(x)$ beliebig großer positiver und beliebig großer negativer Werte fähig ist. Die Beantwortung dieser Frage mit meiner Methode scheint etwas komplizierter zu sein, und ich habe diese Frage nicht näher untersucht.

III.

Mit Hilfe Ihrer Resultate über die Möglichkeit einer in bezug auf die einzelnen Intervalle gleichmäßigen Fehlerabschätzung in den Sätzen über die gleichmäßig Verteilung der Reste $R(n\alpha)$ mod. Eins läßt sich die WEYLsche Methode$^{11}$ zum Nachweis von

$$\sum_{1}^{x} e^{2\pi i n^k \alpha} = o(x)$$

so ausbauen, daß sie im Falle $k = 2$ zu schärferen Resultaten führt, unter spezielleren Annahmen über die Natur der Irrationalität $\alpha$. So kann man z. B. auf diesem Wege für Irrationalitäten $\alpha$ mit beschränkten Kettenbruchnennern

$$\sum_{1}^{x} e^{2\pi i n^3 \alpha} = O\left(x^{\frac{3}{4}}\right)$$

beweisen. Dies ist zwar nicht das genaue Ergebnis der Herren HARDY und LITTLEWOOD$^{12}$):

$$\sum_{1}^{x} e^{2\pi i n^5 \alpha} = O\left(x^{\frac{1}{2}}\right),$$

welches von ihnen mit Hilfe einer asymptotischen Transformationsformel für die Partialsummen der Thetafunktionen hergeleitet wurde. Es ist indessen wohl von Interesse, auch den im folgenden dargelegten Weg

---

$^{11}$ H. WEYL. Über die Gleichverteilung von Zahlen modulo Einsatz. Math. Ann., Bd. 77, p. 313—352.

$^{12}$ In den beiden oben zitierten Abhandlungen.

zu gehen, weil diese Methode in vielen anderen Fällen sehr rasch zu Resultaten führt, wo die Methode der Herren HARDY und LITTLEWOOD sich nur sehr umständlich anwenden läßt.

Ich will zunächst zeigen, daß meine Methode sich nicht nur zur Abschätzung von $S(x)$, sondern auch zur direkten Abschätzung der Anzahl der $R(n\alpha)$ in einem vorgegebenen Intervall verwenden läßt.

Es sei $\alpha = a_0 + \frac{1}{a_1} + \frac{1}{a_2} + \dots$ die Kettenbruchentwicklung der reellen

$$\frac{p_0}{q_0}, \frac{p_1}{q_1}, \ldots, \frac{p_i}{q_i}, \ldots \quad (q_0 = 1, q_1 = a_1, \ldots)$$

die Folge der Näherungsbrüche von $\alpha$. Man entwickle ein ganzes $x > 1$ nach dem Schema (1)

$$x = bq_i + x', x' = b'q_{i+1} + x''', \ldots, x^{(k-1)} = b^{(k-1)}q_{i-k-1}$$

Nun sei

$(I) \quad 0 \ldots \varrho, \varrho \leq 1$$

ein festes Intervall, zu dem 0 und $\varrho$ mitgerechnet werden.

Wir nehmen zunächst an, daß $[q_i\varrho] \geq 1$, $[q_i(1-\varrho)] \geq 1$ ist. Es ist

$$\alpha = \frac{p_i}{q_i} + \frac{\vartheta_i}{q_i q_{i+1}}, R(n\alpha) = R\left(\frac{n p_i}{q_i} + \frac{n \vartheta_i}{q_i q_{i+1}}\right).$$

Für $0 < n < q_{i+1}$ liegt nun $R(n\alpha)$ für positive $\vartheta_i$ sicher dann in $I$, wenn

$$R\left(\frac{n p_i}{q_i}\right) < \varrho - \frac{1}{q_i} \text{ ist und jedenfalls nur dann, wenn } R\left(\frac{n p_i}{q_i}\right) < \varrho \text{ ist.}$$

Für $0 < n \leq bq_i$ kommt das erste wenigstens $b([q_i\varrho]-2)$ mal und das letzte höchstens $b([q_i\varrho]+1)$mal vor. Für negative $\vartheta_i$ liegt $R(n\alpha)$ sicher in $I$, wenn

$$R\left(\frac{n p_i}{q_i}\right) \neq 0 \text{ und in } I \text{ liegt, und jedenfalls nur dann, wenn } R\left(\frac{n p_i}{q_i}\right) < \varrho + \frac{1}{q_i}, \text{ also wenigstens } b[q_i\varrho] \text{mal und höchstens } b([q_i\varrho]+2)\text{mal.}$$

Daher liegen für $0 < n \leq bq_i$ im ganzen $bq_i\varrho + \Theta$ Reste $R(n\alpha)$ in $I$, wo $|\Theta| \leq 3b$ ist.

Wir betrachten nun $R(n'\alpha)$ für $bq_i < n' \leq bq_i+x'$. Läuft $n$ von 1 bis $x'$, so gilt

$$R((bq+n)\alpha) = R\left(n\alpha + \frac{bq_i p_i}{q_i} + \frac{bq_i \vartheta_i}{q_i q_{i+1}}\right) = R\left(n\alpha + \frac{bq_i \vartheta_i}{q_i q_{i+1}}\right).$$

Dies liegt nun im allgemeinen zugleich mit $R(n\alpha)$ in $I$. Eine Ausnahme könnte nur eintreten, wenn

1. $\vartheta_i > 0$ ist, und ein Wert von $R(n\alpha)$ in $I$ in der Nähe von $\varrho$ liegt, näher als $\frac{b \vartheta_i}{q_{i+1}}$, also jedenfalls näher als $\frac{1}{q_i}$,

2. $\vartheta_i > 0$ ist, und ein Wert von $R(n\alpha)$ in der Nähe von 1 liegt, näher als $\frac{b \vartheta_i}{q_{i+1}}$,

3. $\vartheta_i < 0$ ist, und ein Wert von $R(n\alpha)$ in der Nähe von 0 liegt, näher als $\frac{b |\vartheta_i|}{q_{i+1}}$,

4. $\vartheta_i < 0$ ist, und ein Wert von $R(n\alpha)$ außerhalb $I$ in der Nähe von $\varrho$ liegt, näher als $\frac{b |\vartheta_i|}{q_{i+1}}$.

Jede von diesen Möglichkeiten kann aber höchstens zweimal eintrreten. Denn liegen zwei Reste $R(n'\alpha)$ und $R(n''\alpha)$ für $n' < n'' \leq x' < q_i$ in einem und demselben Intervall von der Länge $\frac{1}{q_i}$, so muß der absolut kleinste Rest von $n''\alpha - n''\alpha = \frac{(n'' - n')p_i}{q_i} + \frac{(n'' - n')\vartheta_i}{q_i q_{i+1}}$ modulo 1 absolut $< \frac{1}{q_i}$ sein. Dann muß aber $(n'' - n')p_i \equiv \pm 1 (\text{mod } q_i)$ sein, da $(n'' - n')|\vartheta_i| < q_{i+1}$, und zwar gilt das Pluszeichen, wenn $\vartheta_i < 0$, das Minuszeichen, wenn $\vartheta_i > 0$ ist.

Bezeichnen wir also die Anzahl der Reste $R(n\alpha)$ für $0 < n \leq x$, die innerhalb $I$ liegen, durch $N(x)$, so folgt

$$N(x) = bq_i\varrho + \Theta_1 + N(x'). \quad (|\Theta_1| < 3b + 2 \leq 5b)$$

Ist aber $[q_i\varrho] < 1$, so können innerhalb $I$ höchstens $2b + 2$ Reste $R(n\alpha)$ ($n \leq x$) liegen. Denn liegt für $n'$ und $n''(n'' > n')R(n\alpha)$ in demselben Intervall von der Länge $< \frac{1}{q_i}$, so ist der absolut kleinste Rest von

$$n''\alpha - n''\alpha = \frac{(n'' - n')p_i}{q_i} + \frac{(n'' - n')\vartheta_i}{q_i q_{i+1}}$$

modulo 1 absolut kleiner als $\frac{1}{q_i}$. Dann muß aber entweder

$$n'' - n' \equiv 0 \text{ oder } (n'' - n')p_i \equiv -\text{sign}\vartheta_i(\text{mod } q_i)$$

sein, und für $n'' \leq x < (b+1)q_i$ sind diese Kongruenzen höchstens $(2b+1)$-mal erfüllt, ja durch $x > bq_i$ sogar höchstens 2mal. Daher gilt in diesem Falle

$$N(x) \leq 2b + 2, \quad N(x') \leq 2,$$

$$N(x) = bq_i\varrho + \Theta_1 + N(x'), \quad |\Theta_1| < 4b.$$

Ist endlich $[q_i(1 - \varrho)] < 1$, so liegen fast alle $R(n\alpha)(n \leq x)$ innerhalb $I$, höchstens bis auf $2b + 2$, und ebenso liegen alle $R(n\alpha)(n \leq x')$ innerhalb $I$, höchstens bis auf 2. Daher gilt

$$N(x) = x - \Theta_2, |\Theta_2| \leq 2b + 2, N(x') = x' - \Theta_8, |\Theta_8| \leq 2, N(x) = b q_i + N(x') - \Theta_2 + \Theta_8 = b q_i \varrho + N(x') + b q_i (1 - \varrho) - \Theta_2 + \Theta_8 = N(x) = b q_i \varrho + N(x') + \Theta_1, |\Theta_1| \leq 5b$$

womit diese Formel in allen Fällen bewiesen ist. Nunmehr folgt

$$N(x) = \sum_{e=0}^{e=k-1} b^{(e)} q_i \varrho + \Theta_4 \sum_{e=0}^{e=k-1} b^{(e)} = x \varrho + \Theta_4 \sum_{e=0}^{e=k-1} b^{(e)}. |\Theta_4| \leq 5$$

Wollen wir nun allgemeiner die Anzahl der $R(n\alpha)$ berechnen, die in einem Intervall $\varrho_1 \ldots \varrho_2$ ($0 \leq \varrho_1 < \varrho_2 \leq 1$) von der Länge $\varrho$ liegen, so ist sie offenbar gleich der Differenz der Anzahlen $N(x)$, die sich auf die Intervalle $0 \ldots \varrho_1, 0 \ldots \varrho_2$ beziehen, mit einem Fehler, der absolut höchstens gleich 2 ist. Bezeichnen wir diese Anzahl wieder durch $N(x)$, so gilt

$$N(x) = x \varrho + \Theta_5 \sum_{e=0}^{e=k-1} b^{(e)}. |\Theta_5| \leq 12$$

Für die Summe $\sum b^{(e)}$ haben wir aber bereits unter verschiedenen Annahmen über $\alpha$ Abschätzungen hergeleitet.

Sind alle $a_n$ beschränkt, $\leq A$, so gilt für die Summe der $b^{(e)}$:

$$\sum_{e=0}^{e=k-1} b^{(e)} \leq 3A \log x. (x > 10)$$

Daher ist dann

$$N(x) = x \varrho + \Theta_6 A \log x. |\Theta_6| \leq 36$$

Hat aber $\alpha$ die Eigenschaft, daß für ein positives festes $r$

$$q_{i+1} = O(q_i^r),$$

so gilt, wie wir gesehen haben, für $\sum b^{(e)}$$

$$\sum_{e=0}^{e=k-1} b^{(e)} = O\left(x^{1-\frac{1}{r}}\right).$$

Daher gilt für solche Irrationalitäten $\alpha$ — zu ihnen gehören nach LIOUVILLE-THUE-SIEGEL alle reellen algebraischen Irrationalitäten —

$$N(x) = x \varrho + O\left(x^{1-\frac{1}{r}}\right).$$

Für Irrationalitäten $\alpha$, die der ersten STÖRMERschen Bedingung genügen:

$$q_{i+1} < e^{\lambda q_i},$$

erhalten wir ganz analog

$$N(x) = x\varrho + O\left(\frac{x}{\log x}\right)$$

und endlich für Irrationalitäten, die der zweiten STÖRMERschen Bedingung genügen:

$$q_{i+1} < e^{\lambda q_i^2},$$

erhalten wir

$$N(x) = x\varrho + O\left(\frac{x}{\sqrt{\log x}}\right).$$

Und in allen diesen Abschätzungen ist $O$ gleichmäßig in bezug auf alle Intervalle, so daß man die Länge $\varrho$ des Intervalls auch von $x$ abhängig machen kann, wovon wir sofort Gebrauch machen werden.

Wir betrachten nun für eine reelle Irrationalität $\alpha$ die Summe:

$$\sigma_x = \sum_0^n e^{2\pi i(\alpha n^2 + \beta n)} \quad (\alpha, \beta \text{ reell})$$

und wenden auf sie die WEYLsche Umformung$^{13}$ an.

Die Konjugierte von $\sigma_x$ ist

$$\bar{\sigma}_x = \sum_0^n e^{-2\pi i(\alpha n^2 + \beta n)}.$$

Daher ist

$$|\sigma_x|^2 = \sum_0^n m e^{2\pi i(\alpha m^2 + \beta m - \alpha n^2 - \beta n)} = \sum_\nu \sum_n e^{2\pi i\nu(2\alpha n + \alpha\nu + \beta)}.$$

Hier ist $m = n + \nu$ gesetzt, so daß, wenn über $\nu$ und $n$ summiert wird, die Bedingungen $0 \leq n \leq x$, $0 \leq n + \nu \leq x$ Summationsintervalle für $n$ und $\nu$ definieren. Hier nimmt also $\nu$ alle ganzen Werte von $-x$ bis $+x$ an, und für ein festes $\nu$ nimmt $n$ alle Werte zwischen 0 und $n - |\nu|$ oder zwischen $|\nu|$ und $n$, je nachdem $\nu \geq 0$ oder $\leq 0$ ist. Wir erhalten daher für $|\sigma_x|^2$

$$|\sigma_x|^2 \leq \sum_\nu |S_\nu|, \quad S_\nu = \sum_n e^{2\pi i\nu 2\alpha n},$$

wo $n$ in der Summe $S_\nu$ das durch $\nu$ festgelegte Summationsintervall durchläuft. Wir schätzen nun die Summen $S_\nu$ verschiedene ab, je nach dem $2\nu\alpha$ modulo 1 zwischen den Grenzen $-\varepsilon \ldots +\varepsilon$ liegt oder nicht.

Dabei ist $\varepsilon$ eine beliebige positive Zahl $< \frac{1}{2}$, die wir später von $x$

$^{13)}$ Vgl. WEYL a. a. O.

abhängig machen werden. Ist $2\nu\alpha$ modulo 1 nicht zwischen den Grenzen $-\varepsilon \ldots +\varepsilon$ enthalten, so summieren wir $S_\nu$ als eine geometrische Reihe und erhalten

$$|S_\nu| < \frac{1}{\sin \pi \varepsilon}.$$

Liegt aber $2\nu\alpha$ modulo 1 zwischen den Grenzen $-\varepsilon \ldots +\varepsilon$, so ist $S_\nu$ jedenfalls absolut kleiner als $x+1$. So erhalten wir schließlich, wenn wir durch $N_\varepsilon(x)$ die Anzahl der $\nu$ bezeichnen, für die $2\nu\alpha$ modulo 1 zwischen den Grenzen $-\varepsilon \ldots +\varepsilon$ liegt,

$$|\sigma_x|^2 \leq \frac{(2x+1-N_\varepsilon(x))}{\sin \pi \varepsilon} + N_\varepsilon(x)(x+1).$$

Wir setzen nun $\varepsilon = \frac{1}{\sqrt{x}}$. Dann erhalten wir, wegen

$$\sqrt{x} \sin \frac{\pi}{\sqrt{x}} > \pi,$$

$(x > 4)$

$$|\sigma_x|^2 \leq x^{\frac{8}{2}} + N_\varepsilon(x)x.$$

Es bleibt nur noch $N_\varepsilon(x)$ abzuschätzen. Aus unserem obigen Ergebnis folgt

$$N_\varepsilon(x) = 4\sqrt{x} + O\left(\sum_{0}^{k-1} b^{(e)}\right) + O\left(\sum_{0}^{k-1} \bar{b}^{(e)}\right),$$

denn es sind erstens zwei Intervalle von der Länge $\frac{1}{\sqrt{x}}$ zu berücksichtigen, zweitens handelt es sich um die Reste von $\nu 2\alpha$ und von $\nu(-2\alpha)$ für nicht negative $\nu$. Dementsprechend beziehen sich die Zahlen $\overline{k}, \overline{b}^{(e)}$ auf die Näherungsbrüche von $-2\alpha$. Es ist aber sofort einzusehen, daß wenn für die Nenner $q_i$ der Näherungsbrüche einer reellen Irrationalität $\alpha$ die Relation gilt

$$q_{i+1} < \varphi(q_i),$$

wo die nicht abnehmende Funktion $\varphi(y) > 2y (y \geq 1)$ ist, eine ähnliche Relation $\overline{q}_{i+1} < 2\varphi(\overline{q}_i)$ auch für die Nenner der Näherungsbrüche $\frac{-\overline{p}_i}{\overline{q}_i}$ von $-\alpha$ gilt. Denn wäre $\overline{q}_{i+1} > 2\varphi(\overline{q}_i) > 2\overline{q}_i$, so würde

$$\left| -\alpha + \frac{\overline{p}_i}{\overline{q}_i} \right| < \frac{1}{\overline{q}_i \overline{q}_{i+1}} < \frac{1}{2\overline{q}_i \varphi(\overline{q}_i)}, \quad \left| \alpha - \frac{\overline{p}_i}{\overline{q}_i} \right| < \frac{1}{2\overline{q}_i \varphi(\overline{q}_i)} < \frac{1}{2\overline{q}_i^2}$$

sein, $\frac{\bar{p}_i}{\bar{q}_i}$ würde dann ein Näherungsbruch $\frac{p_i}{q_i}$ von $\alpha$ sein, dann gilt aber

$$\left| \alpha - \frac{p_i}{q_i} \right| > \frac{1}{q_i(\varphi(q_i) + 2q_i)} > \frac{1}{2q_i\varphi(q_i)},$$

und dies widerspricht der obigen Ungleichung.

Erhalten wir nun für $\sum b^{(e)}$ und $\sum \bar{b}^{(e)}$ Abschätzungen $O(\sqrt{x})$, so gilt dann

$$|\sigma_x|^2 = O\left(x^{\frac{8}{2}}\right), \sigma_x = O\left(x^{\frac{3}{4}}\right).$$

Diese Abschätzung gilt nun stets, wenn $\alpha$ beschränkte Kettenbruchnener hat, oder allgemeiner, wenn $q_{i+1} = O(q_i^2)$. Dies findet man insbesondere nach den Sätzen von Herrn SIEGEL für alle reellen algebraischen Zahlen vom 2. und 3. Grade.

Kann man aber $\sum b^{(e)}$ und $\sum \bar{b}^{(e)}$ nicht durch $O(\sqrt{x})$ abschätzen, so erhalten wir schwächere Abschätzungen für $\sigma_x$. Ist allgemein $q_{i+1} = O(q_i^r)$, $r > 2$, so ist, wie wir gesehen haben,

$$\sum_0^{k-1} b^{(e)} = O\left(x^{1-\frac{1}{r}}\right), \sum_0^{k-1} \bar{b}^{(e)} = O\left(x^{1-\frac{1}{2r}}\right).$$

Daher ist in diesem Fall

$$|\sigma_x|^2 = O\left(x^{2-\frac{1}{r}}\right), \sigma_x = O\left(x^{1-\frac{1}{2r}}\right).$$

Ist aber $q_{i+1} = O(e^{\lambda q_i})$, $\lambda > 0$, so erhalten wir

$$|\sigma_x|^2 = O\left(\frac{x^2}{\log x}\right), \sigma_x = O\left(\frac{x}{\sqrt{\log x}}\right).$$

Für $q_{i+1} = O(e^{\lambda q_i^2})$, $\lambda > 0$, erhalten wir schließlich

$$\sigma_x = O\left(\frac{x}{\sqrt{\log x}}\right).$$

Hamburg, Juli 1921.

Mathematisches Seminar der Universität.
