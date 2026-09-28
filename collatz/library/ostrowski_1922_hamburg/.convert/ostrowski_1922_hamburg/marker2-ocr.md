# Bemerkungen zur Theorie der Diophantischen Approximationen.

Von ALEXANDER OSTROWSKI in Hamburg.

(Aus Mitteilungen an Herrn E. HECKE.)

## I.

Nach unserer letzten Unterhaltung habe ich versucht, das Problem der Abschätzung der Summen  $S(x)$  mit Hilfe der Kettenbruchtheorie in Angriff zu nehmen, und bin zu sehr einfachen Resultaten gelangt. Insbesondere hat sich ein äußerst elementarer Beweis für den von den Herren HARDY und LITTLEWOOD ausgesprochenen Satz ergeben, daß  $\sum_{n=1}^x \left( R(n\alpha) - \frac{1}{2} \right) = O(\log x)$  ist im Falle einer Irrationalität mit beschränkten Kettenbruchnennern, also insbesondere für jede reelle quadratische Irrationalität<sup>1</sup>.

Es sei  $\alpha$  eine positive Irrationalzahl mit der Kettenbruchentwickelung<sup>2</sup>

$$\alpha = a_0 + \frac{1}{a_1 + \frac{1}{a_2 + \dots + 1}}$$

Ich bilde die Reihe der Näherungsbrüche von  $\alpha$ :  $\frac{p_i}{q_i}$ . Dann gilt

$$q_{i+1} = a_{i+1} q_i + q_{i-1}, \quad q_0 = 1, \quad q_1 = a_1. \quad (p_i, q_i) = 1$$

Ferner gilt bekanntlich

$$\alpha - \frac{p_i}{q_i} = \frac{\vartheta_i}{q_i q_{i+1}}, \quad |\vartheta_i| < 1.$$

Ich bezeichne nun durch  $R(\beta)$  die nicht negative Zahl  $\beta - [\beta]$  und betrachte für ganze  $x \geq 1$  die Summe

$$S(x) = \sum_{n=1}^x \left( R(n\alpha) - \frac{1}{2} \right).$$

<sup>1)</sup> G. H. HARDY and J. E. LITTLEWOOD. Some Problems of Diophantine Approximation. Proceedings of the fifth int. congress of math. in Cambridge. 1913. Vol. I, p. 229. Der HARDY-LITTLEWOODsche Beweis dieses Satzes ist meines Wissens bisher noch nicht veröffentlicht worden.

<sup>2)</sup> Über die benutzten Sätze der Kettenbruchtheorie vergleiche man etwa O. PERRON, Die Lehre von den Kettenbrüchen, Leipzig und Berlin, 1913, besonders das zweite Kapitel.

Es gibt einen Index  $i$ , für den

$$q_i \leq x < q_{i+1}$$

ist, und  $x$  läßt sich dann in der Form schreiben

$$(1) \quad x = bq_i + x', \quad x' = b'q_{i+1} + x'', \dots, \quad x^{(k)} = b^{(k)}q_{i+1} + x^{(k+1)},$$

wo  $b = b^{(0)}$ ,  $b', \dots$  ganze positive Zahlen sind und

$$q_i \geq q_{i+1} > x' \geq q_{i+1}, \quad q_{i+1} \geq q_{i+2} > x'' \geq q_{i+2}, \dots$$

ist. Die Reihe der  $x^{(e)}$  bricht mit einem  $x^{(k+1)} = 0$  ab.

Für die Summe  $S(x)$  erhalte ich nun die folgende Zerlegung

$$S(x) = \sum_{n=1}^x \left( R(n\alpha) - \frac{1}{2} \right) = \sum_{n=1}^{bq_i} \left( R(n\alpha) - \frac{1}{2} \right) + \sum_{bq_{i+1}} \left( R(n\alpha) - \frac{1}{2} \right) = S_1 + S_2.$$

Hier ist  $S_1$  gegeben durch:

$$S_1 = \sum_1^{bq_i} \left( R(n\alpha) - \frac{1}{2} \right) = -\frac{bq_i}{2} + \sum_1^{bq_i} R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right).$$

Wir unterscheiden nun zwei Fälle:

1.  $\vartheta_i > 0$ . In diesem Falle ist stets

$$R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_iq_{i+1}} = R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right), \quad 1 \leq n \leq bq_i,$$

da  $\frac{n\vartheta_i}{q_iq_{i+1}} < \frac{1}{q_i}$  ist. Daher erhalten wir

$$\begin{aligned} \sum_1^{bq_i} R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right) &= \sum_1^{bq_i} R\left(\frac{np_i}{q_i}\right) + \sum_1^{bq_i} \frac{n\vartheta_i}{q_iq_{i+1}} = \\ &= \frac{b}{2} \frac{q_i(q_i-1)}{q_i} + \frac{bq_i(bq_i+1)\vartheta_i}{2q_iq_{i+1}} = \frac{bq_i}{2} - \frac{b}{2} + \frac{b}{2} \frac{(bq_i+1)\vartheta_i}{q_{i+1}}, \end{aligned}$$

da  $np_i$  modulo  $q_i$  bmal die Reste  $1, 2, \dots, q_i-1, 0$  durchläuft, falls  $n$  von 1 bis  $bq_i$  läuft. Daher folgt für  $S_1$ 

$$S_1 = -\frac{b}{2} + \frac{b}{2} \frac{(bq_i+1)}{q_{i+1}} \vartheta_i. \quad \vartheta_i > 0$$

2.  $\vartheta_i < 0$ . In diesem Falle ist, solange  $n \not\equiv 0 \pmod{q_i}$ ,

$$R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right) = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_iq_{i+1}}, \quad \left| \frac{n\vartheta_i}{q_iq_{i+1}} \right| < \frac{1}{q_i}.$$

Ist aber  $n \equiv 0 \pmod{q_i}$  (und dies findet bmal statt), so ist offenbar

$$R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right) = 1 + \frac{n\vartheta_i}{q_iq_{i+1}}.$$

Bei der Summation kommt also noch bmal der Summand 1 vor, der im ersten Falle nicht auftrat. Daher ist jetzt

$$S_1 = -\frac{b}{2} + \frac{b}{2} \frac{bq_i + 1}{q_i + 1} \vartheta_i + b = \frac{b}{2} + \frac{b}{2} \frac{bq_i + 1}{q_i + 1} \vartheta_i. \quad \vartheta_i < 0$$

Bei der Behandlung von  $S_2$  werden wir wieder die Fälle  $\vartheta_i \geq 0$  zu unterscheiden haben:

$$S_2 = \sum_{bq_i+1}^x \left( R(n\alpha) - \frac{1}{2} \right) = \sum_1^x R(bq_i\alpha + n\alpha) - \frac{x'}{2}.$$

1.  $\vartheta_i > 0$ . Dann ist

$$R(bq_i\alpha + n\alpha) = R(bq_i\alpha) + R(n\alpha).$$

In der Tat ist allgemein  $R(\beta + \gamma) = R(\beta) + R(\gamma)$ , wenn  $R(\beta) + R(\gamma) < 1$  ist. Nun ist aber

$$\begin{aligned} R(bq_i\alpha) &= R\left(\frac{bq_ip_i}{q_i} + bq_i \frac{\vartheta_i}{q_iq_i+1}\right) = \frac{bq_i\vartheta_i}{q_iq_i+1}, \\ R(n\alpha) &= R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_i+1}\right) = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_iq_i+1}, \\ &= R(bq_i\alpha) + R(n\alpha) = \\ &= R\left(\frac{np_i}{q_i}\right) + \frac{bq_i}{q_iq_i+1} \vartheta_i + \frac{n\vartheta_i}{q_iq_i+1} = R\left(\frac{np_i}{q_i}\right) + \frac{(bq_i + n)\vartheta_i}{q_iq_i+1}. \end{aligned}$$

Und dies ist sicher  $< 1$ , da  $R\left(\frac{np_i}{q_i}\right)$  jedenfalls um  $\frac{1}{q_i}$  kleiner ist als 1 und  $\frac{\vartheta_i}{q_i} \frac{bq_i + n}{q_iq_i+1} < \frac{1}{q_i}$  ist, da  $bq_i + n \leq x < q_i + 1$  ist. Daher erhalten wir schließlich:

$$\begin{aligned} R(bq_i\alpha + n\alpha) &= \frac{bq_i\vartheta_i}{q_iq_i+1} + R(n\alpha), \\ \sum_1^x R(bq_i\alpha + n\alpha) &= \frac{x'bq_i\vartheta_i}{q_iq_i+1} + S(x') + \frac{x'}{2}, \\ S_2 &= \frac{x'b\vartheta_i}{q_i+1} + S(x'), \quad \vartheta_i > 0 \end{aligned}$$

2.  $\vartheta_i < 0$ . Dann ist

$$R(bq_i\alpha + n\alpha) = R(bq_i\alpha) + R(n\alpha) - 1.$$

In der Tat ist, da  $0 < n < q_i$  ist,

$$\begin{aligned} R(bq_i\alpha) &= R\left(\frac{bq_ip_i}{q_i} + \frac{bq_i\vartheta_i}{q_iq_i+1}\right) = 1 + \frac{bq_i\vartheta_i}{q_iq_i+1}, \\ R(n\alpha) &= R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_i+1}\right) = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_iq_i+1}, \\ R(bq_i\alpha) + R(n\alpha) &= R\left(\frac{np_i}{q_i}\right) + 1 + \frac{(bq_i + n)\vartheta_i}{q_iq_i+1} > 1, \end{aligned}$$

da  $R\left(\frac{np_i}{q_i}\right) \geq \frac{1}{q_i}$  und  $\left|\frac{(bq_i+n)\vartheta_i}{q_iq_{i+1}}\right| < \frac{1}{q_i}$  ist, wegen  $bq_i+n \leq x < q_{i+1}$ .

Daher ist jetzt:

$$\begin{aligned} \sum_1^x R((bq_i+n)\alpha) - \frac{x'}{2} &= \sum_1^x R(n\alpha) - \frac{x'}{2} + \frac{x'bq_i\vartheta_i}{q_iq_{i+1}} = S(x') + \frac{x'bq_i\vartheta_i}{q_iq_{i+1}}, \\ S_2 &= \frac{x'b\vartheta_i}{q_{i+1}} + S(x'). \end{aligned} \quad \vartheta_i < 0$$

Zusammenfassend erhalten wir für  $S(x)$ :

$$\begin{cases} S(x) = -\frac{b^{(0)}}{2} + \frac{(b^{(0)}q_i + 2x' + 1)b^{(0)}\vartheta_i}{2q_{i+1}} + S(x'), & \vartheta_i > 0 \\ S(x) = \frac{b^{(0)}}{2} + \frac{(b^{(0)}q_i + 2x' + 1)b^{(0)}\vartheta_i}{2q_{i+1}} + S(x') & \vartheta_i < 0 \end{cases}$$

oder

$$(2) \quad S(x) = \nu_i + S(x'), \quad \nu_i = -\frac{b^{(0)}}{2} \left(1 - \frac{(bq_i + 2x' + 1)|\vartheta_i|}{q_{i+1}}\right) \text{ sign } \vartheta_i.$$

Und hier ist, wegen  $bq_i + 2x' + 1 < q_{i+1} + q_i \leq 2q_{i+1}$ ,

$$|\nu_i| < \frac{b^{(0)}}{2}.$$

Daher ist insbesondere

$$|S(x)| = \left| \sum_{e=0}^{e=k} \nu_i \right| \leq \frac{1}{2} \sum_{e=0}^k b^{(e)} \leq \frac{1}{2} \sum_{e=0}^k a_{i_e+1},$$

da  $b^{(e)} \leq a_{i_e+1}$  ist.

Um unsere Formel anzuwenden, nehmen wir zunächst an, daß alle Kettenbruchnenner  $a_i$  von  $\alpha$  beschränkt sind:

$$a_i \leq A.$$

Daher erhalten wir für  $S(x)$  wegen  $b^{(e)} \leq a_{i_e+1} \leq A$  die Abschätzung (für  $x > 10$ )

$$|S(x)| \leq \frac{A}{2} (n(q_i) + 1),$$

wo  $n(x)$  die Anzahl der  $a_i$  ( $i > 0$ ) bedeutet, die in der Kettenbruchentwicklung von  $\frac{p_i}{q_i}$  vorkommen. Für  $n(q_i)$  besteht aber bekanntlich die leicht beweisbare Abschätzung

$$n(q_i) \leq \frac{\log q_i}{\log \frac{1+\sqrt{5}}{2}} \text{ s).}$$

<sup>3)</sup> Vgl. P. BACHMANN. Niedere Zahlentheorie I, p. 117. Übrigens folgt aus  $q_i = a_i q_{i-1} + q_{i-2} > 2q_{i-2} > 4q_{i-4} > \dots > 2^{\frac{i-1}{2}}$  ohne weiteres  $n(q_i) \leq \frac{2}{\log 2} \log q_i + 1$ .

So ergibt sich schließlich die Abschätzung (für  $x > 10$ )

$$|S(x)| \leq \frac{3}{2} A \log x,$$

in der die Hardy-Littlewoodsche Behauptung enthalten ist.

Wir wollen nun die allgemeinere Annahme machen, daß für feste  $c, r$  und für alle  $i$  stets

$$q_{i+1} < c q_i^r. \quad c > 0, \quad r > 1$$

Wollen wir dann  $x$  nach den  $q_i$  zu entwickeln, so suchen wir vor allem ein  $i$ , für welches

$$q_i \leq x < q_{i+1}, \text{ also auch } q_i \leq x < c q_i^r$$

ist. Daraus folgt aber

$$q_i \leq \left(\frac{x}{c}\right)^{\frac{1}{r}} = \frac{1}{c_1} x^{\frac{1}{r}},$$

wo  $c_1$  (ebenso wie weiter  $c_2, c_3, \dots$ ) eine weitere nur von  $c$  und  $r$  abhängige positive Konstante ist. Daher folgt für  $b^{(0)}$ 

$$b^{(0)} \leq \frac{x}{q_i} < c_1 x^{1-\frac{1}{r}}$$

und entsprechend für  $b', b'', \dots, b^{(e)}, \dots$ 

$$b^{(e)} < c_1 (x^{(e)})^{1-\frac{1}{r}} < c_1 x^{1-\frac{1}{r}}.$$

Da die Anzahl der  $b^{(e)}$  nach dem Obigen  $\leq 3 \log x$  ist, erhält man hieraus bereits die rohe Abschätzung (für  $x > 10$ ):

$$|S(x)| \leq \frac{3}{2} c_1 x^{1-\frac{1}{r}} \log x.$$

Man kann den Faktor  $\log x$  aber durch die folgende Überlegung wegschaffen: Wir bezeichnen durch  $\epsilon$  die positive Zahl  $\frac{1}{2} \left(1 - \frac{1}{r}\right)$  und

suchen nach denjenigen  $b^{(e)}$ , die  $\geq x^{1-\frac{1}{r}-\epsilon}$  sind. Gibt es keine solche, so erhalten wir für  $S(x)$ 

$$|S(x)| \leq 5 x^{\frac{1}{2} \left(1 - \frac{1}{r}\right)} \log x \leq c_2 x^{1-\frac{1}{r}}.$$

Gibt es aber solche, so sei  $b^{(e)}$  das erste derartige  $b$ . Dann gilt

$$\frac{x^{(e)}}{q_{i_*}} > x^{1-\frac{1}{r}-\epsilon}, \quad q_{i_*} < \frac{x^{(e)}}{x^{1-\frac{1}{r}-\epsilon}} \leq \frac{x}{x^{1-\frac{1}{r}-\epsilon}} = x^{\frac{1}{2} \left(1 + \frac{1}{r}\right)}.$$

Daher gilt

$$x^{(e+1)} < x^{\frac{1}{2}(1+\frac{1}{r})}, \quad |S(x^{(e+1)})| < c_3 x^{\frac{1}{2}(1-\frac{1}{r})} (1+\frac{1}{r}) \log x < 2 c_4 x^{1-\frac{1}{r}}.$$

Ebenso gilt für die Summe der  $b$  vor  $b^{(e)}$ :

$$\sum_{i=0}^{e-1} b^{(i)} \leq 8 x^{\frac{1}{2}(1-\frac{1}{r})} \log x < 2 c_5 x^{1-\frac{1}{r}}.$$

Endlich gilt auch für  $b^{(e)}$ 

$$b^{(e)} < 2 c_1 x^{1-\frac{1}{r}}.$$

Zusammenfassend erhalten wir für  $S(x)$ 

$$|S(x)| < c_4 x^{1-\frac{1}{r}} + c_5 x^{1-\frac{1}{r}} + c_1 x^{1-\frac{1}{r}} = c_6 x^{1-\frac{1}{r}}.$$

Es sei z. B.  $\alpha$  eine algebraische Zahl  $n^{\text{ten}}$  Grades. Dann gilt nach einem Satze von Herrn C. SIEGEL<sup>4)</sup> für ganze  $p, q$  ( $q > 0$ ) stets die Ungleichung

$$\left| \alpha - \frac{p}{q} \right| > \frac{\gamma}{q^{2\sqrt{n}}},$$

wo  $\gamma$  eine nur von  $\alpha$  abhängige Konstante  $> 0$  ist. Ist andererseits  $\frac{p_i}{q_i}$  ein Näherungswert von  $\alpha$ , der sich aus der Kettenbruchentwickelung ergibt, so gilt

$$\left| \alpha - \frac{p_i}{q_i} \right| < \frac{1}{q_i q_{i+1}}.$$

Aus diesen beiden Ungleichungen folgt

$$q_{i+1} < \frac{1}{\gamma} q_i^{2\sqrt{n}-1}.$$

Daher ist für eine algebraische Irrationalität  $n^{\text{ten}}$  Grades  $r \leq 2\sqrt{n} - 1$  und

$$|S(x)| < c_6 x^{1-\frac{1}{2\sqrt{n}-1}}.$$

Herr C. STÖRMER hat für Verhältnisse von Logarithmen algebraischer Zahlen und für Verhältnisse von Werten inverser trigonometrischer Funktionen (arcsin, arctg) von algebraischen Zahlen eine ähnliche Ungleichung bewiesen<sup>5)</sup>:

<sup>4)</sup> C. SIEGEL. Approximation algebraischer Zahlen. Math. Zeitschrift, Bd. 10 (1921), pp. 173–213. Der Exponent von  $q$  läßt sich sogar, wie Herr SIEGEL beweist, durch  $\min_{\lambda=1, \dots, n} \left( \frac{n}{\lambda+1} + \lambda \right) + \epsilon$  ersetzen, wo  $\epsilon$  eine beliebige positive Zahl ist.

<sup>5)</sup> C. STÖRMER. Quelques proprétés arithmétiques des intégrales elliptiques et leurs applications à la théorie des fonctions entières transcendantes. Acta math., Bd. 27 (1903), pp. 185–208.

$$\left| \alpha - \frac{p}{q} \right| > e^{-\lambda q}, \quad (p, q \text{ ganz; } q \text{ positiv})$$

wo  $\lambda$  eine positive, nur von  $\alpha$  abhängige Konstante ist. Sind nun  $\frac{p_i}{q_i}$  die Näherungsbrüche, die sich aus der Kettenbruchentwickelung einer solchen Zahl  $\alpha$  ergeben, so gilt dann

$$q_{i+1} < e^{\lambda q_i}.$$

Man erhält hieraus leicht durch die Anwendung derselben Schlußweise wie oben

$$|S(x)| = \left| \sum_{j=1}^{\infty} \left( R(n\alpha) - \frac{1}{2} \right) \right| < c \frac{x}{\log x},$$

wenn  $\alpha$  eine Irrationalität ist, auf welche sich der STÖRMERSCHE Satz bezieht.

Ebenso hat Herr STÖRMER<sup>6)</sup> für solche reelle Irrationalitäten, die sich in der Form darstellen lassen

$$\alpha = \frac{\int_{z_1}^{z_1'} \frac{dz}{\sqrt{4z^3 - g_2 z - g_8}}}{\int_{z_2}^{z_2'} \frac{dz}{\sqrt{4z^3 - g_3 z - g_8}}},$$

wo  $z_1, z_1', z_2, z_2', g_2, g_8$  algebraische Zahlen sind, das Bestehen einer ähnlichen Ungleichung

$$\left| \alpha - \frac{p}{q} \right| > e^{-\lambda q}$$

für ganze  $p, q$  ( $q > 0$ ) mit einem nur von  $\alpha$  abhängigen  $\lambda$ . Unsere Schlußweise ergibt für solche  $\alpha$ 

$$|S(x)| < c \frac{x}{\sqrt{\log x}}. -$$

Man kann aus den obigen Resultaten noch ein weiteres Resultat herleiten, welches sich auf die Summen von der Form bezieht<sup>7)</sup>:

$$\bar{S}_\alpha(x) = \sum_{i=1}^{\infty} (-1)^i R(n\alpha) = - \sum_{i=1}^{\infty} \left( R(n\alpha) - \frac{1}{2} \right) + 2 \sum_{i=1}^{\infty} \left( R(n \cdot 2\alpha) - \frac{1}{2} \right) + \delta_x,$$

<sup>6)</sup> A. a. O.

<sup>7)</sup> Solche Summen erwähnen die Herren HARDY und LITTLEWOOD am Schlusse ihrer großen Acta-Abhandlung: Some Problems of Diophantine Approximation. Acta math., Bd. 37 (1914), pp. 155–239.

wo  $\delta_x$  gleich 0 oder  $-\frac{1}{2}$  ist, je nachdem, ob das ganze positive  $x$  gerade oder ungerade ist.

Um für  $\bar{S}(x)$  dieselben Abschätzungen herzuleiten wie für  $S(x)$ , brauchen wir nur folgendes zu beweisen:

Gilt für die Nenner  $q_i$  der Näherungsbrüche von  $\alpha$  die Abschätzung

$$q_{i+1} < \varphi(q_i),$$

wo  $\varphi(y)$  eine nicht abnehmende Funktion von  $y$  ist, die für positive  $y > 1$  die Eigenschaften besitzt:  $\varphi(y) \geq y$ ,  $\varphi(2y) \geq 2\varphi(y)$ , so gilt eine analoge Abschätzung  $\bar{q}_{i+1} < \varphi(4\bar{q}_i)$  auch für die Nenner  $\bar{q}_i$  der Näherungsbrüche  $\frac{\bar{p}_i}{q_i}$  von  $2\alpha$ .

Denn angenommen, es wäre für ein  $i$ 

$$\bar{q}_{i+1} \geq \varphi(4\bar{q}_i).$$

Dann würde

$$\left| 2\alpha - \frac{\bar{p}_i}{q_i} \right| < \frac{1}{\bar{q}_i \varphi(4\bar{q}_i)}, \quad \left| \alpha - \frac{\bar{p}}{2\bar{q}} \right| < \frac{1}{2\bar{q}_i \varphi(4\bar{q}_i)} < \frac{1}{2 \cdot (2\bar{q}_i)^2}.$$

sein, daher müßte bekanntlich  $\frac{\bar{p}_i}{2\bar{q}_i}$  ein Näherungsbruch  $\frac{p_i}{q_i}$  von  $\alpha$  sein<sup>8)</sup>.

Nun ist aber bekanntlich<sup>9)</sup>

$$\left| \alpha - \frac{p_i}{q_i} \right| > \frac{1}{q_i(q_{i+1} + q_i)} > \frac{1}{q_i(\varphi(q_i) + q_i)} > \frac{1}{\frac{3}{2}q_i \varphi(q_i)}.$$

Daher müßte

$$\frac{1}{\frac{3}{2}q_i \varphi(q_i)} < \frac{1}{2\bar{q}_i \varphi(4\bar{q}_i)}$$

sein. Nun ist aber  $\bar{q}_i$  gleich  $q_i$  oder  $\frac{q_i}{2}$ . Daher ist

$$\frac{1}{2\bar{q}_i \varphi(4\bar{q}_i)} \leq \frac{1}{q_i \varphi(2q_i)} \leq \frac{1}{2q_i \varphi(q_i)}.$$

Dies widerspricht aber der obigen Ungleichung. Die hiermit bewiesene Tatsache gestattet nun ohne weiteres alle Abschätzungen, die wir für  $S(x)$  hergeleitet haben, auf  $\bar{S}(x)$  zu übertragen. Hat z. B.  $\alpha$  beschränkte Kettenbruchnenner  $a_i \leq A$ , so ist  $q_{i+1} \leq (A+1)q_i$ . Für  $2\alpha$  gilt dann

<sup>8)</sup> PERRON, a. a. 0., p. 45.

<sup>9)</sup> PERRON, a. a. 0., p. 44.

 $\bar{q}_{i+1} \leq (4A+4)q_i$ , so daß auch die Kettenbruchnenner von  $2\alpha$  beschränkt und  $< 4A+4$  sind. Daher erhalten wir für  $\bar{S}(x)$  für  $x > 10$ 

$$|\bar{S}(x)| \leq 27A \log x = O(\log x).$$

Und auch in allen anderen von uns behandelten Fällen erhalten wir eine Abschätzung für  $\bar{S}(x)$  von derselben Größenordnung wie für  $S(x)$ .

II.

Inzwischen habe ich gefunden, daß man mit derselben Methode, die ich zum Beweise der HARDY-LITTLEWOODschen Behauptung über  $S(x)$  für Irrationalitäten mit beschränkten Kettenbruchnennern angewandt habe, noch eine weitere Frage vollständig erledigen kann, nämlich inwiefern diese Abschätzung die beste ist. Diese Frage werfen die Herren HARDY und LITTLEWOOD in ihrem Cambridger Vortrag mit folgenden Worten auf<sup>10)</sup>: *We are not able to show, that, for every irrational  $\Theta$  (or even for every  $\Theta$  of the special class of Theorem 5 [es sind dies reelle Irrationalitäten mit beschränkten Kettenbruchnennern]).  $s_n$  [durch  $s_n$  bezeichnen HARDY und LITTLEWOOD die hier mit  $S(n)$  bezeichneten Summen] is sometimes effectively of the order of  $\log n$ . The class in question includes values of  $\Theta$  for which this is so, but for anything we have proved to the contrary, there may be values of  $\Theta$  for which  $s_n = O(1)$ . And when we consider, instead of  $s_n$ , the corresponding Cesàro means of order 1, this phenomenon does actually occur.... Ich werde nämlich beweisen: Ist  $\alpha$  eine beliebige reelle Irrationalität, so gibt es eine solche unendliche Folge ganzer positiver Zahlen  $x_1, x_2, \dots, x_n, \dots$  ( $x_n < x_{n+1}$ ), daß*

$$\overline{\lim} \frac{|S(x_n)|}{\log x_n} > 0$$

*ist. Ist aber  $\alpha$  eine reelle Irrationalität mit beschränkten Kettenbruchnennern, so werde ich sogar beweisen:*

$$\overline{\lim} \frac{S(x)}{\log x} > 0, \quad \overline{\lim} \frac{S(x)}{\log x} < 0.$$

Es möge zunächst ein Hilfssatz beweisen werden: *Ist*

$$\frac{p}{q} = a_0 + \frac{1}{a_1} + \dots + \frac{1}{a_n} \quad ((p, q) = 1, q > 0)$$

die Kettenbruchentwickelung von  $\frac{p}{q}$ , so gilt für die Summe der  $a_k$ :

$$\sum_1^n a_k > \log q.$$

<sup>10)</sup> Am zuerst (in der Fußnote !)) zitierten Orte, p. 229.

In der Tat sei  $\frac{p_0}{q_0}, \frac{p_1}{q_1}, \dots, \frac{p_{n-1}}{q_{n-1}}, \frac{p_n}{q_n} = \frac{p}{q}$  die Folge der Näherungsbrüche von  $\frac{p}{q}$ . Dann folgt aus  $q_i = a_i q_{i-1} + q_{i-2}$  ( $i \geq 2$ )

$$\begin{aligned} q_i &\leq (a_i + 1) q_{i-1} \leq (a_i + 1) (a_{i-1} + 1) q_{i-2} \leq \dots \\ &\leq (a_i + 1) (a_{i-1} + 1) \dots (a_2 + 1) (a_1 + 1) < e^{a_i} e^{a_{i-1}} \dots e^{a_1} \leq e^{\sum_{i=1}^i a_i}, \\ &\sum_1^i a_i > \log q_i. \end{aligned}$$

Hieraus folgt unsere Behauptung für  $n = i \geq 2$ , und für  $n = 1$  ergibt sie sich direkt ohne weiteres.

Hieraus folgt insbesondere, daß für eine reelle Irrationalität

$$\alpha = a_0 + \frac{1}{a_1} + \dots$$

mit beschränkten Kettenbruchnennern ( $a_n \leq A$ ) der Index  $n$  eines Nenners  $q_n$  der Näherungsbrüche die Ungleichung befriedigt:

$$n \geq \frac{1}{A} \log q_n.$$

Wir beweisen zunächst unsere oben ausgesprochenen Behauptungen für den Fall einer reellen Irrationalität  $\alpha = a_0 + \frac{1}{a_1} + \dots$  mit beschränkten

Kettenbruchnennern  $a_i \leq A$ . Wir bezeichnen die Nenner der zugehörigen Näherungsbrüche wieder durch

$$q_0 = 1, q_1 = a_1, q_2, q_3, \dots$$

und betrachten die Folge der Zahlen  $x_i$ , die durch die Gleichungen definiert sind:

$$x_1 = q_4, x_2 = q_8 + q_4, x_3 = q_{12} + x_2, \dots, x_i = q_{4i} + x_{i-1}, \dots$$

Dann besteht für jedes  $i$  die Ungleichung

$$x_i < q_{4i+1} < q_{4i+4}.$$

In der Tat gilt sie für  $i = 1$ . Gilt sie aber für die ersten  $i - 1$  Zahlen  $x$ , so gilt sie wegen

$$x_i = q_{4i} + x_{i-1} < q_{4i} + q_{4i-8} < q_{4i} + q_{4i-1} \leq a_{4i+1} q_{4i} + q_{4i-1} = q_{4i+1}$$
auch für das  $x_i$ .

Entwickelt man also  $x_i$  nach den  $q_n$  nach dem Schema (1), so sind alle  $b: b^{(0)}, b', b'', \dots$  gleich 1 zu setzen, und es gilt dann

$$x' = x_{i-1}, x'' = x_{i-2}, \dots, x^{(e)} = x_{i-e}, x^{(i)} = 0; i_1 = 4(i-1), \dots, i_e = 4(i-e), \dots$$

Daher ergibt die Formel (2), wegen sign  $\vartheta_n = (-1)^n$ , sign  $\vartheta_{4n} = +1$ :

$$\begin{aligned} S(x_i) &= - \left( \frac{1}{2} - \frac{(q_{4i} + 2x_{i-1} + 1)\vartheta_{4i}}{2q_{4i+1}} \right) + S(x_{i-1}) = \\ &= - \sum_{n=1}^i \left( \frac{1}{2} - \frac{(q_{4n} + 2x_{n-1} + 1)\vartheta_{4n}}{2q_{4n+1}} \right). \end{aligned}$$

Nun ist aber für jedes  $n \geq 1$  (für  $n = 1$  ist  $x_0 = 0$  zu setzen)

$$\begin{aligned} 1 - \frac{(q_{4n} + 2x_{n-1} + 1)\vartheta_{4n}}{q_{4n+1}} &> \frac{q_{4n+1} - q_{4n} - 2x_{n-1} - 1}{q_{4n+1}} > \\ &> \frac{q_{4n} + q_{4n-1} - q_{4n} - 2q_{4n-8}}{q_{4n+1}} \geq \frac{q_{4n-2} - q_{4n-8}}{q_{4n+1}} \geq \\ &\geq \frac{q_{4n-4}}{q_{4n+1}} > \frac{q_{4n-4}}{q_{4n-4}(A+1)^6} = \frac{1}{(A+1)^6}. \end{aligned}$$

Folglich ist

$$S(x_i) < - \sum_{n=1}^{n=i} \frac{1}{2(A+1)^6} = \frac{-i}{2(A+1)^6}.$$

Andererseits ist  $x_i < q_{4i+1}$  und  $\log q_{4i+1} \leq A(4i+1)$ . Daher folgt, wenn  $x$  ganze positive Werte durchläuft:

$$\frac{\lim_{x \rightarrow \infty} S(x)}{\log x} \leq \frac{\lim_{i \rightarrow \infty} S(x_i)}{\log x_i} \leq \lim_{i \rightarrow \infty} \frac{-i}{2(A+1)^6(4i+1)} = -\frac{1}{8(A+1)^6}.$$

Genau ebenso beweist man, mit Hilfe der Folge

$$y_1 = q_5, y_2 = q_9 + q_5, y_3 = q_{13} + y_2, \dots, y_i = q_{4i+1} + y_{i-1}, \dots,$$

daß

$$\frac{\lim_{x \rightarrow \infty} S(x)}{\log x} \geq \frac{\lim_{x \rightarrow \infty} S(y_i)}{\log y_i} = \frac{1}{8(A+1)^6},$$

womit unsere Behauptungen, sofern sie sich auf reelle Irrationalitäten mit beschränkten Kettenbruchnennern beziehen, erwiesen sind.

Es sei nunmehr  $\alpha = a_0 + \frac{1}{a_1 + \frac{1}{a_2 + \dots}}$  eine beliebige reelle Irrationalität.

Wir betrachten für irgendein hinreichend großes gerades  $i$  die Folge der Kettenbruchnenner

$$a_1, a_2, \dots, a_i.$$

Nach dem vorhin Bewiesenen ist

$$\sum_1^i a_k > \log q_i.$$

Wir fassen eine von den beiden Summen

$$(3) \quad a_1 + a_3 + a_5 + \dots + a_{i-1}, \quad a_2 + a_4 + \dots + a_i$$

ins Auge, die nicht kleiner ist als die andere. Es sei dies etwa für die erste Summe der Fall. Dann muß

$$a_1 + a_3 + \dots + a_{i-1} > \frac{1}{2} \log q_i$$

sein. Wir streichen nun unter den Zahlen  $a_1, a_3, \dots, a_{i-1}$  alle diejenigen  $a_k$ , die selbst den Wert 1 haben und denen dabei ein  $a_{k-1} > 1$  oder überhaupt kein  $a_k$  unmittelbar vorangeht. Wir ordnen sodann die übriggebliebenen  $a_k$  mit ungeraden Indizes  $k$  nach den wachsenden Indizes

$$a^{(1)}, a^{(2)}, \dots, a^{(e)}$$

und behaupten, daß

$$\sum_1^e a^{(k)} > \frac{1}{4} \log q_i - 1$$

ist. Wäre dies nicht der Fall, so würde die Anzahl der weggelassenen  $a_k$ 

größer als  $\frac{1}{2} \sum_0^{\frac{i}{2}-1} a_{2k+1} + 1$  sein. Die Summe derjenigen  $a_k$ , die den weg-

gelassenen unmittelbar vorangehen, wäre dann  $> \sum_0^{\frac{i}{2}-1} a_{2k+1}$ , daher wäre  $a_2 + a_4 + \dots + a_i > a_1 + a_3 + \dots + a_{i-1}$ , entgegen der Annahme.

Wir betrachten nun die Summen aus den  $a^{(1)}, \dots, a^{(e)}$ :  $s_1 = a^{(1)} + a^{(5)} + a^{(9)} + \dots, s_2 = a^{(2)} + a^{(6)} + \dots, s_3 = a^{(8)} + a^{(7)} + \dots, s_4 = a^{(4)} + a^{(8)} + \dots$ 

Wegen  $s_1 + s_2 + s_3 + s_4 = \sum_1^e a^{(k)} > \frac{1}{4} \log q_i - 1 > \frac{1}{5} \log q_i$  muß wenigstens

eine von diesen Summen größer als  $\frac{1}{20} \log q_i$  sein. Es sei dies etwa für die erste der Fall. Dann haben wir in der Folge der Kettenbruchnenner, die in dieser Summe auftreten (es sei ihre Anzahl etwa durch  $\nu$  bezeichnet):

$$a^{(4\nu-8)} = a_{i_1}, \quad a^{(4\nu-7)} = a_{i_2}, \dots, \quad a^{(5)} = a_{i_{\nu-1}}, \quad a^{(1)} = a_{i_\nu}$$

eine Folge mit folgenden Eigenschaften: 1. Die Differenzen  $a_{i_k} - a_{i_{k+1}}$  sind wenigstens gleich 8. 2. Ist ein  $a_{i_k}$  unter diesen gleich 1, so ist das vorhergehende  $a(a_{i_k-1})$  auch gleich 1. 3. Die Summe der  $a_{i_k}$  ist größer als  $\frac{1}{20} \log q_i$ , wo  $i$  nicht kleiner ist als alle Indizes  $i_k$ . 4. Alle  $i_k$  sind ungerade (oder alle gerade). Wir ordnen nun jedem  $a_{i_k}$  eine Zahl  $b_k$  zu, indem wir setzen

$$b_k = \left[ \frac{a_{i_k}}{2} \right] (a_{i_k} \geq 2), \quad b_k = 1 (a_{i_k} = 1).$$

Weiter setzen wir

$$x = b_1 q_{i_1-1} + b_2 q_{i_2-1} + \dots + b_\nu q_{i_\nu-1}, \quad x = b_1 q_{i_1-1} + x', \quad x' = b_2 q_{i_2-1} + x'', \dots$$

Dann gilt, wie wir nun zeigen wollen, allgemein

$$x^{(k)} < q_{i_{k+1}}.$$

Denn für  $k = \nu - 1$  ist dies richtig, wegen  $x^{(\nu-1)} = b_\nu q_{i_\nu-1} \leq a_{i_\nu} q_{i_\nu-1} \leq q_{i_\nu}$ .

Ist aber dies für  $k = \nu - 1, \nu - 2, \dots, \nu - k$  richtig, so folgt für  $x^{(\nu-k-1)}$ :

$$\begin{aligned} x^{(\nu-k-1)} &= b_{\nu-k} q_{i_{\nu-k}-1} + x^{(\nu-k)} \leq a_{i_{\nu-k}} q_{i_{\nu-k}-1} + q_{i_{\nu-k+1}} < \\ &< a_{i_{\nu-k}} q_{i_{\nu-k}-1} + q_{i_{\nu-k}-2} = q_{i_{\nu-k}}. \end{aligned}$$

Daher erhalten wir für  $S(x)$ , da alle  $\mathcal{F}_{i-1}$  dasselbe Vorzeichen haben (nach unserer Annahme sind alle  $\mathcal{F}_{i_k-1}$  positiv):

$$S(x) = - \sum_{k=1}^{\nu} \frac{b_k}{2} \left( 1 - \frac{(b_k q_{i_k-1} + 2 x^{(k)} + 1) |\mathcal{F}_{i_k-1}|}{q_{i_k}} \right),$$

wo  $x^{(\nu)} = 0$  zu setzen ist.

Der Koeffizient von  $\frac{b_k}{2}$  ist aber für  $k < \nu$  größer als

$$\frac{(a_{i_k} - b_k) q_{i_k-1} + q_{i_k-2} - 2 q_{i_k+1}}{q_{i_k}}$$

und dies ist für  $a_{i_k} \geq 2$ , da  $q_{i_k-2} > 2 q_{i_k-4} > 2 q_{i_k+1}$  ist,

$$> \frac{\frac{a_{i_k}}{2} q_{i_k-1}}{a_{i_k} q_{i_k-1} + q_{i_k-2}} > \frac{1}{4}.$$

Für  $a_{i_k} = 1$  aber ist nach unserer Annahme auch  $a_{i_k-1} = 1$ . Daher ist dann

$$1 - \frac{(b_k q_{i_k-1} + 2 x^{(k)} + 1) |\mathcal{F}_{i_k-1}|}{q_{i_k}} > \frac{q_{i_k-2} - 2 q_{i_k+1}}{q_{i_k-1} + q_{i_k-2}} = \frac{q_{i_k-2} - 2 q_{i_k+1}}{2 q_{i_k-2} + q_{i_k-3}}.$$

$$q_{i_k-2} > 2 q_{i_k-4} > 4 q_{i_k-6} > 4 q_{i_k+1}, \quad q_{i_k-3} < q_{i_k-2}$$

ist aber dieser Ausdruck

$$> \frac{q_{i_k-2} - \frac{q_{i_k-2}}{2}}{3q_{i_k-2}} = \frac{1}{6}.$$

Der Wert der Klammer ist also in beiden Fällen  $> \frac{1}{6}$  und dasselbe gilt auch für  $k = \nu(x^{(\nu)} = 0)$ . So folgt

$$|S(x)| > \sum_{k=1}^{\nu} \frac{b_k}{12} \geq \sum_{k=1}^{\nu} \frac{a_{i_k}}{36} > \frac{1}{36 \cdot 20} \log q_{i_k}.$$

Andererseits ist  $x = x^{(0)} < q_{i_k} \leq q_{i_k}$ . Daher gilt

$$|S(x)| > \frac{1}{720} \log x.$$

Und zu derselben Ungleichung führt die Annahme, daß von den Summen (3) die zweite größer ist als die erste. Da wir nun beliebig große  $q$  zugrunde legen können, ergibt sich daher

$$\overline{\lim} \frac{|S(x)|}{\log x} \geq \frac{1}{720} > 0.$$

Unsere Überlegung gestattet aber nicht etwa zu beweisen, daß beide Relationen

$$\overline{\lim} \frac{S(x)}{\log x} > 0, \quad \overline{\lim} \frac{S(x)}{\log x} < 0$$

gelten. Es folgt vielmehr aus unserem Resultat nur, daß eine von diesen Relationen stets notwendig gelten muß. Wir werden nun beweisen, daß beide Relationen zugleich bei einer festen reellen Irrationalität  $\alpha$  nicht notwendig erfüllt sein müssen. Es kann vorkommen, daß die positiven oder die negativen Werte der Summe  $S(x)$  von wesentlich kleinerer Ordnung sind als  $\log x$ . Wir wollen beweisen, daß wenn  $\varphi(x)$  eine monoton, aber noch so langsam ins Unendliche wachsende Funktion von  $x$  ist, sich stets solche  $\alpha$  finden lassen, daß

$$\overline{\lim}_{x=\infty} \frac{S(x)}{\varphi(x)} \leq 0$$

$$\overline{\lim} \frac{S(x)}{\varphi(x)} \geq 0$$

ist. Zu dem Zwecke definieren wir  $\alpha$  durch den Kettenbruch:

$$\alpha = \frac{1}{1 + \frac{1}{a_2 + \frac{1}{1 + \frac{1}{a_4 + \frac{1}{1 + \frac{1}{a_6 + \dots}}}}}}$$
Hier sind also alle Kettenbruchnenner mit ungeraden Indizes gleich 1. Für die Kettenbruchnenner mit geraden Indizes wählen wir aber solche Zahlen, die sehr rasch anwachsen. Ist nun ein  $x$  durch seine Entwickelung nach den zugehörigen  $q_i$  gegeben:

$$x = b q_i + x', x' = b' q_{i_1} + x'', \dots, x^{(k-1)} = b^{(k-1)} q_{i_{k-1}} + x^{(k)}, x^{(k)} = 0, (b = b^{(0)}),$$

so ergibt sich dann für  $S(x)$  aus der Formel (2)

$$S(x) = \sum_{e=0}^{k-1} \nu_{i_e} \nu_{i_e} = -\frac{b^{(e)}}{2} \left( 1 - \frac{(b^{(e)} q_{i_e} + 2x^{(e+1)} + 1) |\mathcal{F}_{i_e}|}{q_{i_e+1}} \right) \text{ sign } \mathcal{F}_{i_e}.$$

Ist  $\mathcal{F}_{i_e} > 0$ ,  $i_e$  gerade, so ist  $b^{(e)}$  gleich 1. Da der Ausdruck in der Klammer in  $\nu_{i_e}$  absolut  $\leq 1$  ist, ist dann

$$\nu_{i_e} > -\frac{1}{2}.$$

Ist aber  $\mathcal{F}_{i_e} < 0$ , so ist  $i_e$  ungerade. Solange der Ausdruck in der Klammer  $> 0$  ist, ist  $\nu_{i_e} > 0$ . Ist aber  $\nu_{i_e}$  negativ, so gilt die Abschätzung

$$\begin{aligned} \nu_{i_e} &> \frac{b^{(e)}}{2} \left( \frac{q_{i_e+1} - b^{(e)} q_{i_e} - 2x^{(e+1)} - 1}{q_{i_e+1}} \right) = \\ &= \frac{b^{(e)}}{2} \left( \frac{(a_{i_e+1} - b^{(e)}) q_{i_e} + q_{i_e-1} - 2x^{(e+1)} - 1}{a_{i_e+1} q_{i_e} + q_{i_e-1}} \right) > \frac{b^{(e)}}{2} \left( \frac{-2 q_{i_e}}{a_{i_e+1} q_{i_e} + q_{i_e-1}} \right) > \\ &> \frac{-a_{i_e+1} q_{i_e}}{a_{i_e+1} q_{i_e} + q_{i_e-1}} > -1. \end{aligned}$$

Daher folgt für  $S(x)$ 

$$S(x) > -i.$$

Nun gilt aber für  $q_i$  die Ungleichung ( $i > 1$ )

$$q_i > a_1 a_2 a_3 \dots a_i = a_2 a_4 a_6 \dots$$

Aus ihr folgt, daß man die  $a_{2m}$  so rasch anwachsen lassen kann, daß  $i$  als Funktion des Näherungsnenners  $q_i$  beliebig langsam anwächst, so daß man für  $q_i \rightarrow \infty$ 

$$\frac{i}{\varphi(q_i)} \rightarrow 0$$

hat. Dann folgt aber, da  $x \geq q_i$  ist:

$$\lim \frac{S(x)}{\varphi(x)} \geq \lim \frac{-i}{\varphi(q_i)} = 0.$$

Und ebenso kann man erreichen, indem man alle  $a_i$  mit geraden Indizes gleich 1 annimmt und  $a_i$  mit ungeraden Indizes sehr stark anwachsen läßt, daß

$$\lim \frac{S(x)}{\varphi(x)} \leq 0$$

wird.

Es erhebt sich hier noch die Frage, ob es solche Irrationalitäten  $\alpha$  gibt, für die etwa die positiven oder die negativen Werte von  $S(x)$  absolut beschränkt bleiben, oder ob für jede reelle Irrationalität  $\alpha$   $S(x)$  beliebig großer positiver und beliebig großer negativer Werte fähig ist. Die Beantwortung dieser Frage mit meiner Methode scheint etwas komplizierter zu sein, und ich habe diese Frage nicht näher untersucht.

### III.

Mit Hilfe Ihrer Resultate über die Möglichkeit einer in bezug auf die einzelnen Intervalle *gleichmäßigen* Fehlerabschätzung in den Sätzen über die gleichmäßige Verteilung der Reste  $R(n\alpha)$  mod. Eins läßt sich die WEYLSCHE METHODE<sup>11)</sup> zum Nachweis von

$$\sum_1^{\alpha} e^{2\pi i n^k \alpha} = o(x)$$

so ausbauen, daß sie im Falle  $k = 2$  zu schärferen Resultaten führt, unter spezielleren Annahmen über die Natur der Irrationalität  $\alpha$ . So kann man z. B. auf diesem Wege für Irrationalitäten  $\alpha$  mit beschränkten Kettenbruchnennern

$$\sum_1^{\alpha} e^{2\pi i n^k \alpha} = O(x^{\frac{8}{4}})$$

beweisen. Dies ist zwar nicht das genaue Ergebnis der Herren HARDY und LITTLEWOOD<sup>12)</sup>:

$$\sum_1^{\alpha} e^{2\pi i n^k \alpha} = O(x^{\frac{1}{2}}),$$

welches von ihnen mit Hilfe einer asymptotischen Transformationsformel für die Partialsummen der Thetafunktionen hergeleitet wurde. Es ist indessen wohl von Interesse, auch den im folgenden dargelegten Weg

<sup>11)</sup> H. WEYL. Über die Gleichverteilung von Zahlen modulo Eins. Math. Ann., Bd. 77, p. 313—352.

<sup>12)</sup> In den beiden oben zitierten Abhandlungen.

zu gehen, weil diese Methode in vielen anderen Fällen sehr rasch zu Resultaten führt, wo die Methode der Herren HARDY und LITTLEWOOD sich nur sehr umständlich anwenden läßt.

Ich will zunächst zeigen, daß meine Methode sich nicht nur zur Abschätzung von  $S(x)$ , sondern auch zur direkten Abschätzung der Anzahl der  $R(n\alpha)$  in einem vorgegebenen Intervall verwenden läßt.

Es sei  $\alpha = a_0 + \frac{1}{a_1 + \frac{1}{a_2 + \dots}}$  die Kettenbruchentwickelung der reellen

Irrationalität  $\alpha$ ,

$$\frac{p_0}{q_0}, \frac{p_1}{q_1}, \dots, \frac{p_i}{q_i}, \dots \quad (q_0 = 1, q_1 = a_1, \dots)$$

die Folge der Näherungsbrüche von  $\alpha$ . Man entwickle ein ganzes  $x > 1$  nach dem Schema (1)

$$x = bq_i + x', \quad x' = b'q_{i_1} + x'', \dots, \quad x^{(k-1)} = b^{(k-1)}q_{i_{k-1}}.$$

Nun sei

$$(I) \quad 0 \dots q, \quad q \leq 1$$

ein festes Intervall, zu dem 0 und  $q$  mitgerechnet werden.

Wir nehmen zunächst an, daß  $[q_i q] \geq 1$ ,  $[q_i(1-q)] \geq 1$  ist. Es ist

$$\alpha = \frac{p_i}{q_i} + \frac{\mathcal{S}_i}{q_i q_{i+1}}, \quad R(n\alpha) = R\left(\frac{np_i}{q_i} + \frac{n\mathcal{S}_i}{q_i q_{i+1}}\right).$$

Für  $0 < n < q_{i+1}$  liegt nun  $R(n\alpha)$  für positive  $\mathcal{S}_i$  sicher dann in  $I$ , wenn  $R\left(\frac{np_i}{q_i}\right) < q - \frac{1}{q_i}$  ist und jedenfalls nur dann, wenn  $R\left(\frac{np_i}{q_i}\right) < q$  ist.

Für  $0 < n \leq bq_i$  kommt das erste wenigstens  $b([q_i q] - 2)$  mal und das letzte höchstens  $b([q_i q] + 1)$  mal vor. Für negative  $\mathcal{S}_i$  liegt  $R(n\alpha)$  sicher in  $I$ ,

wenn  $R\left(\frac{np_i}{q_i}\right) \neq 0$  und in  $I$  liegt, und jedenfalls nur dann, wenn

 $R\left(\frac{np_i}{q_i}\right) < q + \frac{1}{q_i}$ , also wenigstens  $b[q_i q]$  mal und höchstens  $b([q_i q] + 2)$  mal.

Daher liegen für  $0 < n \leq bq_i$  im ganzen  $bq_i q + \mathcal{O}$  Reste  $R(n\alpha)$  in  $I$ , wo  $|\mathcal{O}| \leq 3b$  ist.

Wir betrachten nun  $R(n'\alpha)$  für  $bq_i < n' \leq bq_i + x'$ . Läuft  $n$  von 1 bis  $x'$ , so gilt

$$R((bq + n)\alpha) = R\left(n\alpha + \frac{bq_i p_i}{q_i} + \frac{bq_i \mathcal{S}_i}{q_i q_{i+1}}\right) = R\left(n\alpha + \frac{bq_i \mathcal{S}_i}{q_i q_{i+1}}\right).$$

Dies liegt nun im allgemeinen zugleich mit  $R(n\alpha)$  in  $I$ . Eine Ausnahme könnte nur eintreten, wenn

1. 1.  $\vartheta_i > 0$  ist, und ein Wert von  $R(n\alpha)$  in  $I$  in der Nähe von  $\varrho$  liegt, näher als  $\frac{b\vartheta_i}{q_i+1}$ , also jedenfalls näher als  $\frac{1}{q_i}$ ,
2. 2.  $\vartheta_i > 0$  ist, und ein Wert von  $R(n\alpha)$  in der Nähe von 1 liegt, näher als  $\frac{b\vartheta_i}{q_i+1}$ ,
3. 3.  $\vartheta_i < 0$  ist, und ein Wert von  $R(n\alpha)$  in der Nähe von 0 liegt, näher als  $\frac{b|\vartheta_i|}{q_i+1}$ ,
4. 4.  $\vartheta_i < 0$  ist, und ein Wert von  $R(n\alpha)$  außerhalb  $I$  in der Nähe von  $\varrho$  liegt, näher als  $\frac{b|\vartheta_i|}{q_i+1}$ .

Jede von diesen Möglichkeiten kann aber höchstens zweimal eintreten. Denn liegen zwei Reste  $R(n'\alpha)$  und  $R(n''\alpha)$  für  $n' < n'' \leq x' < q_i$  in einem und demselben Intervall von der Länge  $\frac{1}{q_i}$ , so muß der absolut kleinste Rest von  $n''\alpha - n'\alpha = \frac{(n'' - n')p_i}{q_i} + \frac{(n'' - n')\vartheta_i}{q_i q_i + 1}$  modulo 1 absolut  $< \frac{1}{q_i}$  sein. Dann muß aber  $(n'' - n')p_i \equiv \pm 1 \pmod{q_i}$  sein, da  $(n'' - n')|\vartheta_i| < q_i + 1$ , und zwar gilt das Pluszeichen, wenn  $\vartheta_i < 0$ , das Minuszeichen, wenn  $\vartheta_i > 0$  ist.

Bezeichnen wir also die Anzahl der Reste  $R(n\alpha)$  für  $0 < n \leq x$ , die innerhalb  $I$  liegen, durch  $N(x)$ , so folgt

$$N(x) = bq_i \varrho + \Theta_1 + N(x'), \quad (|\Theta_1| < 3b + 2 \leq 5b)$$

Ist aber  $[q_i \varrho] < 1$ , so können innerhalb  $I$  höchstens  $2b + 2$  Reste  $R(n\alpha)$  ( $n \leq x$ ) liegen. Denn liegt für  $n'$  und  $n''$  ( $n'' > n'$ )  $R(n\alpha)$  in demselben Intervall von der Länge  $< \frac{1}{q_i}$ , so ist der absolut kleinste Rest von

$$n''\alpha - n'\alpha = \frac{(n'' - n')p_i}{q_i} + \frac{(n'' - n')\vartheta_i}{q_i q_i + 1}$$

modulo 1 absolut kleiner als  $\frac{1}{q_i}$ . Dann muß aber entweder

$$n'' - n' \equiv 0 \text{ oder } (n'' - n')p_i \equiv -\text{sign } \vartheta_i \pmod{q_i}$$

sein, und für  $n'' \leq x < (b+1)q_i$  sind diese Kongruenzen höchstens  $(2b+1)$ -mal erfüllt, ja durch  $x > bq_i$  sogar höchstens 2mal. Daher gilt in diesem Falle

$$N(x) \leq 2b + 2, \quad N(x') \leq 2,$$

$$N(x) = bq_i \varrho + \Theta_1 + N(x'), \quad |\Theta_1| < 4b.$$

Ist endlich  $[q_i(1-\varrho)] < 1$ , so liegen fast alle  $R(n\alpha)$  ( $n \leq x$ ) innerhalb  $I$ , höchstens bis auf  $2b+2$ , und ebenso liegen alle  $R(n\alpha)$  ( $n \leq x'$ ) innerhalb  $I$ , höchstens bis auf 2. Daher gilt

$$\begin{aligned} N(x) &= x - \Theta_2, \quad |\Theta_2| \leq 2b+2, \quad N(x') = x' - \Theta_8, \quad |\Theta_8| \leq 2, \\ N(x) &= bq_i + N(x') - \Theta_2 + \Theta_8 = bq_i \varrho + N(x') + bq_i(1-\varrho) - \Theta_2 + \Theta_8 = \\ &= N(x) = bq_i \varrho + N(x') + \Theta_1, \quad |\Theta_1| \leq 5b \end{aligned}$$

womit diese Formel in allen Fällen bewiesen ist. Nunmehr folgt

$$N(x) = \sum_{e=0}^{e=k-1} b^{(e)} q_i \varrho + \Theta_4 \sum_{e=0}^{e=k-1} b^{(e)} = x\varrho + \Theta_4 \sum_{e=0}^{e=k-1} b^{(e)}. \quad |\Theta_4| \leq 5$$

Wollen wir nun allgemeiner die Anzahl der  $R(n\alpha)$  berechnen, die in einem Intervall  $\varrho_1 \dots \varrho_2$  ( $0 \leq \varrho_1 < \varrho_2 \leq 1$ ) von der Länge  $\varrho$  liegen, so ist sie offenbar gleich der Differenz der Anzahlen  $N(x)$ , die sich auf die Intervalle  $0 \dots \varrho_1$ ,  $0 \dots \varrho_2$  beziehen, mit einem Fehler, der absolut höchstens gleich 2 ist. Bezeichnen wir diese Anzahl wieder durch  $N(x)$ , so gilt

$$N(x) = x\varrho + \Theta_5 \sum_{e=0}^{e=k-1} b^{(e)}. \quad |\Theta_5| \leq 12$$

Für die Summe  $\sum b^{(e)}$  haben wir aber bereits unter verschiedenen Annahmen über  $\alpha$  Abschätzungen hergeleitet.

Sind alle  $a_n$  beschränkt,  $\leq A$ , so gilt für die Summe der  $b^{(e)}$ :

$$\sum_{e=0}^{e=k-1} b^{(e)} \leq 3A \log x. \quad (x > 10)$$

Daher ist dann

$$N(x) = x\varrho + \Theta_6 A \log x. \quad |\Theta_6| \leq 36$$

Hat aber  $\alpha$  die Eigenschaft, daß für ein positives festes  $r$ 

$$q_{i+1} = O(q_i^r),$$

so gilt, wie wir gesehen haben, für  $\sum b^{(e)}$ 

$$\sum_{e=0}^{e=k-1} b^{(e)} = O\left(x^{1-\frac{1}{r}}\right).$$

Daher gilt für solche Irrationalitäten  $\alpha$  — zu ihnen gehören nach LIOUVILLE-THUE-SIEGEL alle reellen algebraischen Irrationalitäten —

$$N(x) = x\varrho + O\left(x^{1-\frac{1}{r}}\right).$$

Für Irrationalitäten  $\alpha$ , die der ersten STÖRMERSCHEN Bedingung genügen:

$$q_{i+1} < e^{\lambda q_i},$$

erhalten wir ganz analog

$$N(x) = x \varrho + O\left(\frac{x}{\log x}\right)$$

und endlich für Irrationalitäten, die der zweiten STÖRMERSCHEN Bedingung genügen:

$$q_{i+1} < e^{\lambda q_i^*},$$

erhalten wir

$$N(x) = x \varrho + O\left(\frac{x}{\sqrt{\log x}}\right).$$

Und in allen diesen Abschätzungen ist  $O$  gleichmäßig in bezug auf alle Intervalle, so daß man die Länge  $\varrho$  des Intervalls auch von  $x$  abhängig machen kann, wovon wir sofort Gebrauch machen werden.

Wir betrachten nun für eine reelle Irrationalität  $\alpha$  die Summe:

$$\sigma_x = \sum_0^x e^{2\pi i(\alpha n^2 + \beta n)} \quad (\alpha, \beta \text{ reell})$$

und wenden auf sie die WEYLSCHE Umformung<sup>18)</sup> an.

Die Konjugierte von  $\sigma_x$  ist

$$\bar{\sigma}_x = \sum_0^x e^{-2\pi i(\alpha n^2 + \beta n)}.$$

Daher ist

$$|\sigma_x|^2 = \sum_0^x e^{2\pi i(\alpha m^2 + \beta m - \alpha n^2 - \beta n)} = \sum_\nu \sum_n e^{2\pi i\nu(2\alpha n + \alpha \nu + \beta)}.$$

Hier ist  $m = n + \nu$  gesetzt, so daß, wenn über  $\nu$  und  $n$  summiert wird, die Bedingungen  $0 \leq n \leq x$ ,  $0 \leq n + \nu \leq x$  Summationsintervalle für  $n$  und  $\nu$  definieren. Hier nimmt also  $\nu$  alle ganzen Werte von  $-x$  bis  $+x$  an, und für ein festes  $\nu$  nimmt  $n$  alle Werte zwischen 0 und  $n - |\nu|$  oder zwischen  $|\nu|$  und  $n$ , je nachdem  $\nu \geq 0$  oder  $\leq 0$  ist. Wir erhalten daher für  $|\sigma_x|^2$ 

$$|\sigma_x|^2 \leq \sum_\nu |S_\nu|, \quad S_\nu = \sum_n e^{2\pi i\nu 2\alpha n},$$

wo  $n$  in der Summe  $S_\nu$  das durch  $\nu$  festgelegte Summationsintervall durchläuft. Wir schätzen nun die Summen  $S_\nu$  verschieden ab, je nachdem  $2\nu\alpha$  modulo 1 zwischen den Grenzen  $-\varepsilon \dots +\varepsilon$  liegt oder nicht. Dabei ist  $\varepsilon$  eine beliebige positive Zahl  $< \frac{1}{2}$ , die wir später von  $x$ 

<sup>13)</sup> Vgl. WEYL a. a. O.

abhängig machen werden. Ist  $2\nu\alpha$  modulo 1 nicht zwischen den Grenzen  $-\varepsilon\dots+\varepsilon$  enthalten, so summieren wir  $S_\nu$  als eine geometrische Reihe und erhalten

$$|S_\nu| < \frac{1}{\sin \pi \varepsilon}.$$

Liegt aber  $2\nu\alpha$  modulo 1 zwischen den Grenzen  $-\varepsilon\dots+\varepsilon$ , so ist  $S_\nu$  jedenfalls absolut kleiner als  $x+1$ . So erhalten wir schließlich, wenn wir durch  $N_\varepsilon(x)$  die Anzahl der  $\nu$  bezeichnen, für die  $2\nu\alpha$  modulo 1 zwischen den Grenzen  $-\varepsilon\dots+\varepsilon$  liegt,

$$|\sigma_x|^2 \leq \frac{(2x+1-N_\varepsilon(x))}{\sin \pi \varepsilon} + N_\varepsilon(x)(x+1).$$

Wir setzen nun  $\varepsilon = \frac{1}{\sqrt{x}}$ . Dann erhalten wir, wegen

$$\sqrt{x} \sin \frac{\pi}{\sqrt{x}} > \pi, \quad (x > 4)$$

$$|\sigma_x|^2 \leq x^{\frac{8}{2}} + N_\varepsilon(x)x.$$

Es bleibt nur noch  $N_\varepsilon(x)$  abzuschätzen. Aus unserem obigen Ergebnis folgt

$$N_\varepsilon(x) = 4\sqrt{x} + O\left(\sum_0^{k-1} b^{(e)}\right) + O\left(\sum_0^{k-1} \bar{b}^{(e)}\right),$$

denn es sind erstens zwei Intervalle von der Länge  $\frac{1}{\sqrt{x}}$  zu berücksichtigen,

zweitens handelt es sich um die Reste von  $\nu 2\alpha$  und von  $\nu(-2\alpha)$  für nicht negative  $\nu$ . Dementsprechend beziehen sich die Zahlen  $\bar{k}, \bar{b}^{(e)}$  auf die Näherungsbrüche von  $-2\alpha$ . Es ist aber sofort einzusehen, daß wenn für die Nenner  $q_i$  der Näherungsbrüche einer reellen Irrationalität  $\alpha$  die Relation gilt

$$q_{i+1} < \varphi(q_i),$$

wo die nicht abnehmende Funktion  $\varphi(y) > 2y$  ( $y \geq 1$ ) ist, eine ähnliche Relation  $\bar{q}_{i+1} < 2\varphi(\bar{q}_i)$  auch für die Nenner der Näherungsbrüche  $\frac{-\bar{p}_i}{\bar{q}_i}$  von  $-\alpha$  gilt. Denn wäre  $\bar{q}_{i+1} > 2\varphi(\bar{q}_i) > 2\bar{q}_i$ , so würde

$$\left| -\alpha + \frac{\bar{p}_i}{\bar{q}_i} \right| < \frac{1}{\bar{q}_i \bar{q}_{i+1}} < \frac{1}{2\bar{q}_i \varphi(\bar{q}_i)}, \quad \left| \alpha - \frac{\bar{p}_i}{\bar{q}_i} \right| < \frac{1}{2\bar{q}_i \varphi(\bar{q}_i)} < \frac{1}{2\bar{q}_i^2}$$

sein,  $\frac{\bar{p}_i}{q_i}$  würde dann ein Näherungsbruch  $\frac{p_i}{q_i}$  von  $\alpha$  sein, dann gilt aber

$$\left| \alpha - \frac{p_i}{q_i} \right| > \frac{1}{q_i(\varphi(q_i) + 2q_i)} > \frac{1}{2q_i\varphi(q_i)},$$

und dies widerspricht der obigen Ungleichung.

Erhalten wir nun für  $\sum b^{(e)}$  und  $\sum \bar{b}^{(e)}$  Abschätzungen  $O(\sqrt{x})$ , so gilt dann

$$|\sigma_x|^2 = O(x^{\frac{8}{2}}), \quad \sigma_x = O(x^{\frac{3}{4}}).$$

Diese Abschätzung gilt nun stets, wenn  $\alpha$  beschränkte Kettenbruchnenner hat, oder allgemeiner, wenn  $q_{i+1} = O(q_i^2)$ . Dies findet man insbesondere nach den Sätzen von Herrn SIEGEL für alle reellen algebraischen Zahlen vom 2. und 3. Grade.

Kann man aber  $\sum b^{(e)}$  und  $\sum \bar{b}^{(e)}$  nicht durch  $O(\sqrt{x})$  abschätzen, so erhalten wir schwächere Abschätzungen für  $\sigma_x$ . Ist allgemein  $q_{i+1} = O(q_i^r)$ ,  $r > 2$ , so ist, wie wir gesehen haben,

$$\sum_0^{k-1} b^{(e)} = O(x^{1-\frac{1}{r}}), \quad \sum_0^{k-1} \bar{b}^{(e)} = O(x^{1-\frac{1}{r}}).$$

Daher ist in diesem Fall

$$|\sigma_x|^2 = O(x^{2-\frac{1}{r}}), \quad \sigma_x = O(x^{1-\frac{1}{2r}}), \quad (r > 2)$$

Ist aber  $q_{i+1} = O(e^{\lambda q_i})$ ,  $\lambda > 0$ , so erhalten wir

$$|\sigma_x|^2 = O\left(\frac{x^2}{\log x}\right), \quad \sigma_x = O\left(\frac{x}{\sqrt{\log x}}\right).$$

Für  $q_{i+1} = O(e^{\lambda q_i^2})$ ,  $\lambda > 0$ , erhalten wir schließlich

$$\sigma_x = O\left(\frac{x}{\sqrt{\log x}}\right).$$

Hamburg, Juli 1921.

**Mathematisches Seminar der Universität.**