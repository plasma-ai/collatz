## **Bemerkungen zur Theorie der Diophantischen Approximationen.**

**Von ALEXANDER 0STROWSKI in Hamburg.** 

**(Aus Mitteilungen an Herrn E. HECKE,)** 

I,

Nach unserer letzten Unterhaltung habe ieh versucht, das Problem der Absch'atzung der Summen ~q(x) mit Hilfe der Kettenbruchtheorie in Angriff zu nehmen, und bin zu sehr einfachen Resultaten gelangt. Insbesondere hat sich ein ~tulierst elementarer Beweis flit den yon den Herren HARDY und LITTLEW00D ausgesprochenen Satz ergeben, daft **2(** *R(na)---* ~ O(logx) ist im Falle einer Irrationalit~t mit besehr~nkten Kettenbruehnennern, also insbesondere ffir jede reelle quadratisehe Irrationalit~tl).

Es sei a eine positive Irrationalzahl mit der Kettenbmehentwiekelung ~)

$$\alpha = a_0 + \frac{1}{a_1} + \frac{1}{a_2} + \dots$$

Ich bilde die Reihe der N~therungsbriiehe yon a: pi. Dann gilt *qi* 

$$q_{i+1} = a_{i+1} q_i + q_{i-1}, \quad q_0 = 1, \quad q_1 = a_1. \quad (p_i, q_i) = 1$$

Ferner gilt bekanntlich

$$\alpha - \frac{p_i}{q_i} = \frac{\vartheta_i}{q_i q_{i+1}}, |\vartheta_i| < 1.$$

Ieh bezeiehne nun dureh R(\$) die nieht negative Zahl B--[a] und betraehte ffir ganze x> 1 die Summe

$$S(x) = \sum_{n=1}^{x} \left( R(n\alpha) - \frac{1}{2} \right).$$

<sup>1)</sup> G. H. HARDY and a. E. LITTLEWOOD. Some Problems of Diophantine Approximation. Proceedings of the fifth int. congress of math. in Cambridge. 1913. Vol. I, p. 229. Der I-IARDY-LITTLEWOODsche Beweis dieses Satzes ist meines Wissens bisher noeh nieht veriJffentlicht worden.

<sup>2)</sup> Cber die benutzten Siitze der Kettenbruchtheorie vergleiche man etwa 0. PERRON, Die Lehre yon den Kettenbrtichen, Leipzig und Berlin, 1913, besonders das zweite Kapitel.

Es gibt einen Index i, für den

$$q_i \leq x < q_{i+1}$$

ist, und x läßt sich dann in der Form schreiben

(1) 
$$x = b q_i + x', x' = b' q_{i_1} + x'', \dots x^{(k)} = b^{(k)} q_{i_k} + x^{(k+1)},$$

wo  $b = b^{(0)}, b', \ldots$  ganze positive Zahlen sind und

$$q_{i} \ge q_{i_{1}+1} > x' \ge q_{i_{1}}, \quad q_{i_{1}} \ge q_{i_{2}+1} > x'' \ge q_{i_{2}}, \dots$$

ist. Die Reihe der  $x^{(e)}$  bricht mit einem  $x^{(k+1)} = 0$  ab. Für die Summe S(x) erhalte ich nun die folgende Zerlegung

$$S(x) = \sum_{n=1}^{x} \left( R(n\alpha) - \frac{1}{2} \right) = \sum_{n=1}^{bq_i} \left( R(n\alpha) - \frac{1}{2} \right) + \sum_{bq_i+1}^{x} \left( R(n\alpha) - \frac{1}{2} \right) = S_1 + S_2.$$

Hier ist  $S_1$  gegeben durch:

$$S_1 = \sum_{1}^{bq_i} \left( R(n\alpha) - \frac{1}{2} \right) = -\frac{bq_i}{2} + \sum_{1}^{bq_i} R\left( \frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}} \right).$$

Wir unterscheiden nun zwei Fälle:

1.  $\vartheta_i > 0$ . In diesem Falle ist stets

$$R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_iq_{i+1}} = R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right), \ 1 \leq n \leq bq_i,$$

da  $\frac{n\vartheta_i}{q_iq_{i+1}} < \frac{1}{q_i}$  ist. Daher erhalten wir

$$\sum_{1}^{bq_{i}} R\left(\frac{n p_{i}}{q_{i}} + \frac{n \vartheta_{i}}{q_{i} q_{i+1}}\right) = \sum_{1}^{bq_{i}} R\left(\frac{n p_{i}}{q_{i}}\right) + \sum_{1}^{bq_{i}} \frac{n \vartheta_{i}}{q_{i} q_{i+1}} = b \frac{q_{i}(q_{i}-1)}{2 q_{i}} + \frac{b q_{i}(b q_{i}+1) \vartheta_{i}}{2 q_{i} q_{i+1}} = \frac{b q_{i}}{2} - \frac{b}{2} + \frac{b}{2} \frac{(b q_{i}+1) \vartheta_{i}}{q_{i+1}},$$

da  $np_i$  modulo  $q_i$  bmal die Reste 1, 2, ...  $q_i$  — 1, 0 durchläuft, falls n von 1 bis  $bq_i$  läuft. Daher folgt für  $S_1$ 

$$S_1 = -\frac{b}{2} + \frac{b}{2} \frac{(b q_i + 1)}{q_{i+1}} \vartheta_i. \qquad \vartheta_i > 0$$

2.  $\vartheta_i < 0$ . In diesem Falle ist, solange  $n \not\equiv 0 \pmod{q_i}$ ,

$$R\left(\frac{n\,p_i}{q_i} + \frac{n\,\vartheta_i}{q_i\,q_{i+1}}\right) = R\left(\frac{n\,p_i}{q_i}\right) + \frac{n\,\vartheta_i}{q_i\,q_{i+1}}, \quad \left|\frac{n\,\vartheta_i}{q_i\,q_{i+1}}\right| < \frac{1}{q_i}.$$

Ist aber  $n \equiv 0 \pmod{q_i}$  (und dies findet bmal statt), so ist offenbar

$$R\left(\frac{n\,p_i}{q_i} + \frac{n\,\vartheta_i}{q_i\,q_{i+1}}\right) = 1 + \frac{n\,\vartheta_i}{q_i\,q_{i+1}}.$$

Bei der Summation kommt also noch bmal der Summand 1 vor, der im ersten Falle nicht auftrat. Daher ist jetzt

$$S_1 = -\frac{b}{2} + \frac{b}{2} \frac{bq_i + 1}{q_{i+1}} \vartheta_i + b = \frac{b}{2} + \frac{b}{2} \frac{bq_i + 1}{q_{i+1}} \vartheta_i. \quad \vartheta_i < 0$$

Bei der Behandlung von  $S_2$  werden wir wieder die Fälle  $\mathfrak{F}_i \mathbb{Z} 0$  zu unterscheiden haben:

$$S_2 = \sum_{b \, q_i + 1}^x \Bigl( R(n \, \alpha) - \frac{1}{2} \Bigr) = \sum_1^{x'} R(b \, q_i \, \alpha + n \, \alpha) - \frac{x'}{2}.$$

1.  $\theta_i > 0$ . Dann ist

$$R(b q_i \alpha + n \alpha) = R(b q_i \alpha) + R(n \alpha).$$

In der Tat ist allgemein  $R(\beta + \gamma) = R(\beta) + R(\gamma)$ , wenn  $R(\beta) + R(\gamma) < 1$  ist. Nun ist aber

$$R(b q_i \alpha) = R\left(\frac{b q_i p_i}{q_i} + b q_i \frac{\vartheta_i}{q_i q_{i+1}}\right) = \frac{b q_i \vartheta_i}{q_i q_{i+1}},$$

$$R(n \alpha) = R\left(\frac{n p_i}{q_i} + \frac{n \vartheta_i}{q_i q_{i+1}}\right) = R\left(\frac{n p_i}{q_i}\right) + \frac{n \vartheta_i}{q_i q_{i+1}},$$

$$R(b q_i \alpha) + R(n \alpha) =$$

$$= R\left(\frac{n p_i}{q_i}\right) + \frac{b q_i}{q_i q_{i+1}} \vartheta_i + \frac{n \vartheta_i}{q_i q_{i+1}} = R\left(\frac{n p_i}{q_i}\right) + \frac{(b q_i + n) \vartheta_i}{q_i q_{i+1}}.$$

Und dies ist sicher < 1, da  $R\left(\frac{n\,p_i}{q_i}\right)$  jedenfalls um  $\frac{1}{q_i}$  kleiner ist als 1 und  $\frac{\vartheta_i}{q_i}\frac{b\,q_i+n}{q_{i+1}}<\frac{1}{q_i}$  ist, da  $b\,q_i+n\leq x< q_{i+1}$  ist. Daher erhalten wir schließlich:

$$R(b q_i \alpha + n \alpha) = \frac{b q_i \vartheta_i}{q_i q_{i+1}} + R(n \alpha),$$

$$\sum_{1}^{x'} R(b q_i \alpha + n \alpha) = \frac{x' b q_i \vartheta_i}{q_i q_{i+1}} + S(x') + \frac{x'}{2},$$

$$S_2 = \frac{x' b \vartheta_i}{q_{i+1}} + S(x'). \qquad \vartheta_i > 0$$

2.  $\vartheta_i < 0$ . Dann ist

$$R(b q_i \alpha + n \alpha) = R(b q_i \alpha) + R(n \alpha) - 1.$$

In der Tat ist, da  $0 < n < q_i$  ist,

$$R(bq_i\alpha) = R\left(\frac{bq_ip_i}{q_i} + \frac{bq_i\vartheta_i}{q_iq_{i+1}}\right) = 1 + \frac{bq_i\vartheta_i}{q_iq_{i+1}},$$

$$R(n\alpha) = R\left(\frac{np_i}{q_i} + \frac{n\vartheta_i}{q_iq_{i+1}}\right) = R\left(\frac{np_i}{q_i}\right) + \frac{n\vartheta_i}{q_iq_{i+1}},$$

$$R(bq_i\alpha) + R(n\alpha) = R\left(\frac{np_i}{q_i}\right) + 1 + \frac{(bq_i+n)\vartheta_i}{q_iq_{i+1}} > 1,$$

da 
$$R\left(\frac{n p_i}{q_i}\right) \ge \frac{1}{q_i}$$
 und  $\left|\frac{(b q_i + n) \vartheta_i}{q_i q_{i+1}}\right| < \frac{1}{q_i}$  ist, wegen  $b q_i + n \le x < q_{i+1}$ . Daher ist jetzt:

$$\sum_{1}^{x'} R((b q_{i} + n) \alpha) - \frac{x'}{2} = \sum_{1}^{x'} R(n \alpha) - \frac{x'}{2} + \frac{x' b q_{i} \vartheta_{i}}{q_{i} q_{i+1}} = S(x') + \frac{x' b q_{i} \vartheta_{i}}{q_{i} q_{i+1}},$$

$$S_{2} = \frac{x' b \vartheta_{i}}{q_{i+1}} + S(x'). \qquad \vartheta_{i} < 0$$

Zusammenfassend erhalten wir für S(x):

$$\begin{cases} S(x) = -\frac{b^{(0)}}{2} + \frac{(b^{(0)}q_i + 2x' + 1)b^{(0)}\vartheta_i}{2q_{i+1}} + S(x'), & \vartheta_i > 0 \\ S(x) = \frac{b^{(0)}}{2} + \frac{(b^{(0)}q_i + 2x' + 1)b^{(0)}\vartheta_i}{2q_{i+1}} + S(x') & \vartheta_i < 0 \end{cases}$$

oder

(2) 
$$S(x) = \nu_i + S(x'), \quad \nu_i = -\frac{b^{(0)}}{2} \left( 1 - \frac{(b q_i + 2 x' + 1) |\vartheta_i|}{q_{i+1}} \right) \operatorname{sign} \vartheta_i.$$

Und hier ist, wegen  $b q_i + 2x' + 1 < q_{i+1} + q_i \le 2 q_{i+1}$ ,

$$|\nu_i| < \frac{b^{(0)}}{2}.$$

Daher ist insbesondere

$$|S(x)| = \left|\sum_{e=0}^{e=k} \nu_{i_e}\right| \leq \frac{1}{2} \sum_{e=0}^{k} b^{(e)} \leq \frac{1}{2} \sum_{e=0}^{k} a_{i_e+1},$$

da  $b^{(e)} \leq a_{i_e+1}$  ist.

Um unsere Formel anzuwenden, nehmen wir zunächst an, daß alle Kettenbruchnenner  $a_i$  von  $\alpha$  beschränkt sind:

$$a_i \leq A$$
.

Daher erhalten wir für S(x) wegen  $b^{(e)} \leq a_{i_e+1} \leq A$  die Abschätzung (für x > 10)

$$|S(x)| \leq \frac{A}{2} (n(q_i) + 1),$$

wo n(x) die Anzahl der  $a_i$  (i>0) bedeutet, die in der Kettenbruchentwickelung von  $\frac{p_i}{q_i}$  vorkommen. Für  $n(q_i)$  besteht aber bekanntlich die leicht beweisbare Abschätzung

$$n(q_i) \leq \frac{\log q_i}{\log \frac{1+\sqrt{5}}{2}}^3).$$

³) Vgl. P. BACHMANN. Niedere Zahlentheorie I, p. 117. Übrigens folgt aus  $q_i = a_i q_{i-1} + q_{i-2} > 2 q_{i-2} > 4 q_{i-4} > ... > 2^{\frac{i-1}{2}}$  ohne weiteres  $n(q_i) \le \frac{2}{\log 2} \log q_i + 1$ .

*So ergibt sich schliefllich die Abschdtzung* (ftir x > 10)

$$|S(x)| \leq \frac{3}{2} A \log x,$$

*in der die Hardy-Littlewoodsche Behauptung enthalten ist.* 

*Wit wollen nun die allgemeinere Annahme machen, daft fiir feste c, r und fi~r alle i stets* 

$$q_{i+1} < cq_i^r$$
.  $c > 0, r > 1$ 

Wollen wir dann x nach den q~ zu entwickeln, so suchen wir vor allem ein i, fiir welches

$$q_i \leq x < q_{i+1}$$
, also auch  $q_i \leq x < cq_i$ 

ist. Daraus folgt aber

$$q_i \leq \left(\frac{x}{c}\right)^{\frac{1}{r}} = \frac{1}{c_1} x^{\frac{1}{r}},$$

wocl (ebenso wie weiter c~, cs, ...) eine weitere nur yon c und r abhingige positive Konstante ist. Daher folgt fiir b (o)

$$b^{(0)} \leq \frac{x}{q_i} < c_1 x^{1 - \frac{1}{r}}$$

und entsprechend ftir *b', b",.., b'e),...* 

$$b^{(e)} < c_1 (x^{(e)})^{1-\frac{1}{r}} < c_1 x^{1-\frac{1}{r}}$$

Da die Anzahl der *b (e)* nach dem 0bigen ~ 31ogx ist, erhilt man hieraus bereits die robe Abschitzung (ffir x ~ 10):

$$|S(x)| \leq \frac{3}{2} c_1 x^{1-\frac{1}{r}} \log x.$$

Man kann den Faktor logx aber durch die folgende Uberlegung weg- 1(1) schaffen: Wir bezeichnen durch 9 die positive Zahl --~ 1-- und

i-k-~ suchen nach denjenigen b (e), die ~x ~ sind. Gibt es keine solche, so erhalten wir ftir *S(x)* 

$$|S(x)| \le 5x^{\frac{1}{2}(1-\frac{1}{r})} \log x \le c_2 x^{1-\frac{1}{r}}$$

Gibt es aber solche, so sei b (~) das erste derartige b. Dann grit

$$\frac{x^{(e)}}{q_{i_e}} > x^{1-\frac{1}{r}-\epsilon}, \ q_{i_e} < \frac{x^{(e)}}{x^{1-\frac{1}{r}-\epsilon}} \leq \frac{x}{x^{1-\frac{1}{r}-\epsilon}} = x^{\frac{1}{2}\left(1+\frac{1}{r}\right)}.$$

Daher gilt

$$x^{(e+1)} < x^{\frac{1}{2}\left(1+\frac{1}{r}\right)}, \quad |S(x^{(e+1)})| < c_3 x^{\frac{1}{2}\left(1-\frac{1}{r}\right)\left(1+\frac{1}{r}\right)} \log x < 2 c_4 x^{1-\frac{1}{r}}.$$

Ebenso gilt für die Summe der b vor  $b^{(e)}$ :

$$\sum_{i=0}^{e-1} b^{(i)} \leq 8 x^{\frac{1}{2} \left(1 - \frac{1}{r}\right)} \log x < 2 c_5 x^{1 - \frac{1}{r}}.$$

Endlich gilt auch für  $b^{(e)}$ 

$$b^{(e)} < 2c_1 x^{1-\frac{1}{r}}$$
.

Zusammenfassend erhalten wir für S(x)

$$|S(x)| < c_4 x^{1-\frac{1}{r}} + c_5 x^{1-\frac{1}{r}} + c_1 x^{1-\frac{1}{r}} = c_6 x^{1-\frac{1}{r}}.$$

Es sei z. B.  $\alpha$  eine algebraische Zahl  $n^{\text{ten}}$  Grades. Dann gilt nach einem Satze von Herrn C. SIEGEL<sup>4</sup>) für ganze  $p, q \ (q > 0)$  stets die Ungleichung

$$\left|\alpha-\frac{p}{q}\right|>\frac{\gamma}{q^{2\sqrt{n}}},$$

wo  $\gamma$  eine nur von  $\alpha$  abhängige Konstante > 0 ist. Ist andererseits  $\frac{p_i}{q_i}$  ein Näherungswert von  $\alpha$ , der sich aus der Kettenbruchentwickelung ergibt, so gilt

$$\left|\alpha - \frac{p_i}{q_i}\right| < \frac{1}{q_i q_{i+1}}.$$

Aus diesen beiden Ungleichungen folgt

$$q_{i+1} < \frac{1}{\gamma} q_i^{2\sqrt{n}-1}.$$

Daher ist für eine algebraische Irrationalität  $n^{\text{ten}}$  Grades  $r \leq 2\sqrt{n} - 1$  und

$$|S(x)| < c_6 x^{1-\frac{1}{2\sqrt{n-1}}}.$$

Herr C. STÖRMER hat für Verhältnisse von Logarithmen algebraischer Zahlen und für Verhältnisse von Werten inverser trigonometrischer Funktionen (arcsin, arctg) von algebraischen Zahlen eine ähnliche Ungleichung bewiesen<sup>5</sup>):

<sup>4)</sup> C. Siegel. Approximation algebraischer Zahlen. Math. Zeitschrift, Bd. 10 (1921), pp. 173—213. Der Exponent von q läßt sich sogar, wie Herr Siegel beweist, durch Min  $\binom{n}{\lambda+1}+\lambda + \varepsilon$  ersetzen, wo  $\varepsilon$  eine beliebige positive Zahl ist.

<sup>&</sup>lt;sup>5</sup>) C. STÖRMER. Quelques proprétés arithmétiques des intégrales elliptiques et leurs applications à la théorie des fonctions entières transcendantes. Acta math., Bd. 27 (1903), pp. 185—208.

$$\left| \alpha - \frac{p}{q} \right| > e^{-\lambda q}, \quad (p, q \text{ ganz}; q \text{ positiv})$$

wo  $\lambda$  eine positive, nur von  $\alpha$  abhängige Konstante ist. Sind nun  $\frac{p_i}{q_i}$  die Näherungsbrüche, die sich aus der Kettenbruchentwickelung einer solchen Zahl  $\alpha$  ergeben, so gilt dann

$$q_{i+1} < e^{\lambda q_i}$$
.

Man erhält hieraus leicht durch die Anwendung derselben Schlußweise wie oben

$$|S(x)| = \left|\sum_{1}^{x} \left(R(n\alpha) - \frac{1}{2}\right)\right| < c\frac{x}{\log x},$$

wenn  $\alpha$  eine Irrationalität ist, auf welche sich der Störmersche Satz bezieht.

Ebenso hat Herr STÖRMER<sup>6</sup>) für solche reelle Irrationalitäten, die sich in der Form darstellen lassen

$$\alpha = \frac{\int_{z_1}^{z_1'} \frac{dz}{\sqrt{4z^3 - g_2z - g_8}}}{\int_{z_1}^{z_2'} \frac{dz}{\sqrt{4z^3 - g_2z - g_8}}},$$

wo  $z_1, z_1', z_2, z_2', g_2, g_3$  algebraische Zahlen sind, das Bestehen einer ähnlichen Ungleichung

$$\left| \alpha - \frac{p}{q} \right| > e^{-\lambda q^2}$$

für ganze  $p,\,q\,(q>0)$  mit einem nur von  $\alpha$  abhängigen  $\lambda$ . Unsere Schlußweise ergibt für solche  $\alpha$ 

$$|S(x)| < c \frac{x}{\sqrt{\log x}}.$$

Man kann aus den obigen Resultaten noch ein weiteres Resultat herleiten, welches sich auf die Summen von der Form bezieht<sup>7</sup>):

$$\overline{S}_{\alpha}(x) = \sum_{1}^{x} (-1)^{n} R(n\alpha) = -\sum_{1}^{x} \left( R(n\alpha) - \frac{1}{2} \right) + 2 \sum_{1}^{\frac{x}{2}} \left( R(n \cdot 2\alpha) - \frac{1}{2} \right) + \delta_{x},$$

<sup>6)</sup> A. a. O.

<sup>7)</sup> Solche Summen erwähnen die Herren HARDY und LITTLEWOOD am Schlusse ihrer großen Acta-Abhandlung: Some Problems of Diophantine Approximation. Acta math., Bd. 37 (1914), pp. 155—239.

1 wo ~x gleieh 0 oder ---~- ist, je naehdem, ob das ganze positive x gerade oder ungerade ist.

Um ftir *S(x)* dieselben Absehiitzungen herzuleiten wie ftir *S(x),*  brauchen wit nur folgendes zu beweisen:

Gilt fiir die Nenner ql der Niiherungsbriiehe yon a die Absch~ttzung

$$q_{i+1} < \varphi(q_i),$$

wo ~ (y) eine nieht abnehmende Funktion yon y ist, die fiir positive y~l die EigensehaRen besitzt: ~(y)>y, ~(2y)>2~(~), so gilt eine analoge Abschatzung ~+~ < ~ (4~) auch ftir die Nenner ~ der Ni~herungsbrtiche \_-=- p~ yon 2 a. q~

Denn angenommen, es ware ffir ein i

$$\overline{q}_{i+1} \geq \varphi (4 \overline{q}_i).$$

Dann wiirde

$$\left|2\alpha - \frac{\overline{p}_i}{\overline{q}_i}\right| < \frac{1}{\overline{q}_i \, \varphi \, (4\,\overline{q}_i)}, \, \left|\alpha - \frac{\overline{p}}{2\,\overline{q}}\right| < \frac{1}{2\,\overline{q}_i \, \varphi \, (4\,\overline{q}_i)} < \frac{1}{2\cdot (2\,\overline{q}_i)^2}.$$

sein, daher mtigte bekanntlich ~ Pi ein Niiherungsbrueh -- pi von a seinS). ql Nun ist aber bekanntlieh 9)

$$\left|\alpha - \frac{p_i}{q_i}\right| > \frac{1}{q_i(q_{i+1} + q_i)} > \frac{1}{q_i(\varphi(q_i) + q_i)} > \frac{1}{\frac{3}{2}q_i\varphi(q_i)}.$$

Daher mtifite

$$\frac{1}{\frac{3}{2}\,q_i\,\varphi(q_i)} < \frac{1}{2\,\overline{q_i}\,\,\varphi(4\,\overline{q_i})}$$

*qi* sein. Nun ist aber ~ gleieh q~ oder ~-. Daher ist

$$\frac{1}{2\,\overline{q_i}\,\,\varphi(4\,\overline{q_i})} \leq \frac{1}{q_i\,\varphi(2\,q_i)} \leq \frac{1}{2\,q_i\,\varphi(q_i)}.$$

Dies widerspricht aber der obigen Ungleiehung. Die hiermit bewiesene Tatsaehe gestattet nun ohne weiteres alle Absehatzungen, die wir far *S(x)* hergeleitet haben, auf 8(x) zu tibertragen. Hat z.B. a besehrankte Kettenbruchnenner *a~<A,* so ist q~+l< (A-l-1)ql. Far 2a gilt dann

s) PERRON, a. a. 0., p. 45.

<sup>9)</sup> PEliON, a. a. 0., p. 44.

~+~ ~ (4 A -}- 4) q~, so daft auch die Kettenbruchnenner von 2a beschr~tnkt und ~ 4A % 4 sind. Daher erhalten wit fiir S(x) fiir x ~ 10

$$|\overline{S}(x)| \leq 27 A \log x = O(\log x).$$

Und auch in allen anderen yon uns behandelten Fi~llen erhalten wir eine Absch~tzung fiir *S(x)* von derselben Gr(lfienordnung wie ffir *S(x).* 

II.

Inzwischen habe ich gefunden, da~ man mit derselben Methode, die ich zum Beweise der HARDY-LITTLEW00Dschen Behauptung fiber *S(x)* fiir Irrationalitaten mit beschri~nkten Kettenbruchnennern angewandt llabe, noch eine weitere Frage vollsti~ndig erledigen kann, ni~mlich inwiefern diese Absch~ttzung die beste ist. Diese Frage werfen die Herren HARDY und LITTLEW00D in ihrem Cambridger Vortrag mit folgenden Worten aufl~ *We are not able to show, that, for every irrational 0 (or even for every 0 of the special class of Theorem* 5 [es sind dies reelle Irrationaliti~ten mit beschri~nkten Kettenbruchnennern]). sn [durch sa bezeichnen HARDY und LITTLEW00D die hier mit *S(n)*  bezeichneten Summen] *is sometimes effectively of the order of* log n. *The clr in question includes values of 0 for which this is so, but for anything we have proved to the contrary, there may be values of 0 for which*  sn ~ 0(1). *And when we consider, instead of sn, the corre~onding Ces~ro means of order 1, this phenomenon does actually occur ....* Ich werde ni~mlich beweisen: *Ist a eine beliebige reelle Irrationalitdt, so gibt es eine solche unendliche Folge ganzer positiver Zahlen xl, xz, ... xn, ... (xn ~ x,,+ l), daft* 

$$\overline{\lim} \frac{|S(x_n)|}{\log x_n} > 0$$

*ist. Ist aber a eine reelle Irrationalitgt mit beschrdnkten Kettenbruchnennern, so werde ich sogar beweisen:* 

$$\overline{\lim} \frac{S(x)}{\log x} > 0$$
,  $\underline{\lim} \frac{S(x)}{\log x} < 0$ .

Es mtlge zunaehst ein Hilfssatz bewiesen werden: *Ist* 

$$\frac{p}{q} = a_0 + \frac{1}{a_1} + \dots$$
  $((p,q) = 1, q > 0)$ 

*die Kettenbruchentwickelung . von --, P so gilt fiir die Summe der ak: q* 

$$\sum_{1}^{n} a_{k} > \log q.$$

<sup>1</sup>o) Am zuerst (in der FuSnote ~)) zitierten 0rte, p. 229.

Po Pz *pn-1 Pn* In der Tat sei ~ ~ die Folge der Naherungsqo ~ qt' ''' ~ *qn-1 ~ qn q*  briiche yon fP--. Dann folgt aus q~ ~ at qi-t-t-qt-2 (i ~ 2) q

$$q_{i} \leq (a_{i}+1) q_{i-1} \leq (a_{i}+1) (a_{i-1}+1) q_{i-2} \leq \dots$$

$$\leq (a_{i}+1) (a_{i-1}+1) \dots (a_{2}+1) (a_{1}+1) < e^{a_{i}} e^{a_{i-1}} \dots e^{a_{1}} \leq e^{\sum_{i=1}^{i} a_{i}},$$

$$\sum_{i=1}^{i} a_{i} > \log q_{i}.$$

Hieraus folgt unsere Behauptung ftir n ~ i ~ 2, und fiirn---~ 1 ergibt sie sich direkt ohne weiteres.

Hieraus folgt insbesondere, dag fiir eine reelle Irrationalitat

$$\alpha = a_0 + \frac{1}{a_1} + .$$

mit beschrankten Kettenbruchnennern (a~ < A) der Index n eines Nenners qn der Nitherungsbrti~e die Ungleichung befriedigt:

$$n \geq \frac{1}{A} \log q_n$$
.

Wir beweisen zun~chst unsere oben ausgesproehenen Behauptungen fiir 1 den Fall einer reellen IrrationaUtat a ~- ao 2r -~[-b 9 mit beschr~nkten

Kettenbruchnennern ai~ A. Wir bezeichnen die Nenner der zugeh0rigen N~herungsbrfiche wieder durch

$$q_0 = 1, q_1 = a_1, q_2, q_3, \ldots$$

und betraehten die Folge der Zahlen x~, die dutch die Gleiehungen definiert sind:

$$x_1 = q_4, x_2 = q_8 + q_4, x_3 = q_{12} + x_2, \ldots, x_i = q_{4i} + x_{i-1}, \ldots$$

Dann besteht ftir jedes i die Ungleichung

$$x_i < q_{4i+1} < q_{4i+4}$$

In der Tat gilt sie fttr i ~ 1. Gilt sie aber ftir die ersten i-- 1 Zahlen *x,*  so gilt sie wegen

$$x_i = q_{4i} + x_{i-1} < q_{4i} + q_{4i-8} < q_{4i} + q_{4i-1} \le a_{4i+1} q_{4i} + q_{4i-1} = q_{4i+1}$$
 auch für das  $x_i$ .

Entwickelt man also x~ nach den q, nach dem Schema (1), so sind alle b : b (~ b', *b", ....* gleieh 1 zu setzen, un, d es gilt dann

$$x'=x_{i-1}, x''=x_{i-2},..., x^{(e)}=x_{i-e}, x^{(i)}=0; i_1=4(i-1),..., i_e=4(i-e),...$$

Daher ergibt die Formel (2), wegen sign 4~n ~ (--1)", sign,~4n ~ ~- 1:

$$S(x_i) = -\left(\frac{1}{2} - \frac{(q_{4i} + 2x_{i-1} + 1)\vartheta_{4i}}{2q_{4i+1}}\right) + S(x_{i-1}) =$$

$$= -\sum_{n=1}^{i} \left(\frac{1}{2} - \frac{(q_{4n} + 2x_{n-1} + 1)\vartheta_{4n}}{2q_{4n+1}}\right).$$

Nun ist aber ftir jedes n ~> 1 (ftir n ~--- 1 ist Xo ~ 0 zu setzen)

$$1 - \frac{(q_{4n} + 2x_{n-1} + 1)\vartheta_{4n}}{q_{4n+1}} > \frac{q_{4n+1} - q_{4n} - 2x_{n-1} - 1}{q_{4n+1}} > \frac{q_{4n+1} - q_{4n} - 2q_{4n-8}}{q_{4n+1}} \ge \frac{q_{4n-4} - 2q_{4n-8}}{q_{4n+1}} \ge \frac{q_{4n-4}}{q_{4n+1}} > \frac{q_{4n-4}}{q_{4n-4}(A+1)^5} = \frac{1}{(A+1)^5}.$$

Folglieh ist

$$S(x_i) < -\sum_{n=1}^{n=i} \frac{1}{2(A+1)^5} = \frac{-i}{2(A+1)^5}$$

Andererseits ist *xl* < q4~+x und logq4~+l ~ A(4 i -{- 1). Daher folgt, wenn x ganze positive Werte durchli~uft:

$$\lim_{x = \infty} \frac{S(x)}{\log x} \le \lim_{i = \infty} \frac{S(x_i)}{\log x_i} \le \lim_{i = \infty} \frac{-i}{2(A+1)^6 (4i+1)} = -\frac{1}{8(A+1)^6}.$$

Genau ebenso beweist man, mit Hilfe der Folge

$$y_1=q_5, \ y_2=q_9+q_5, \ y_8=q_{18}+y_2, \ldots, \ y_i=q_{4i+1}+y_{i-1}, \ldots,$$
daß

$$\overline{\lim_{x=\infty}} \frac{S(x)}{\log x} \ge \overline{\lim_{x=\infty}} \frac{S(y_i)}{\log y_i} = \frac{1}{8(A+1)^6},$$

womit unsere Behauptungen, sofern sie sich auf reelle Irrationaliti~ten mit beschriinkten Kettenbruchnennern beziehen, erwiesen sind.

Esseinunmehr a----- a o + 1 al+l eine beliebige reelle Irrationaliti~t. a221 - .

Wir betrachten fiir irgendein hinreichend grofies gerades i die Folge der Kettenbruchnenner

$$a_1, a_2, \ldots, a_i$$

Naeh dem vorhin Bewiesenen ist

$$\sum_{1}^{i} a_{k} > \log q_{i}.$$

Wir fassen eine yon den beiden Summen

(3) 
$$a_1+a_3+a_5+\ldots+a_{i-1}, a_2+a_4+\ldots+a_i$$

ins Auge, die nieht kleiner ist als die andere. Es sei dies etwa ftir die erste Summe der Fall. Dann muff

$$a_1 + a_3 + \ldots + a_{i-1} > \frac{1}{2} \log q_i$$

sein. Wir streichen nun unter den Zahlen *al, as,...7 at-~* alle diejenigen *ak, die* selbst den Wertl haben und denen dabei ein ak-~ :> 1 oder fiberhaupt kein ak unmittelbar vorangeht. Wir ordnen sodann die iibriggebliebenen ak mit ungeraden Indizes k nach den wachsenden Indizes

a(1), a(2),.., *a (e)* 

und behaupten~ daft

$$\sum_{1}^{e} a^{(k)} > \frac{1}{4} \log q_i - 1$$

ist. Wi~re dies nieht der Fall, so wiirde die Anzahl der weggelassenen ak **1 2**  gr(~fler als~-~ v a2k+l~-1 sein. Die Summe derjenigen ak, die den wegt

\$ gelassenen unmittelbar vorangehen, ware dann >~ *a2k+l,* daher ware o *a2 -}- a4 ~ ...+ ai ~ al ~ as ~ ... ~ ai-1,* entgegen der Annahme,

Wir betraehten nun die Summen aus den a(1),.., a(e): s~ ~ a(1)~ *~- a(5) + a(9)-]- . . ., s~ ---- a~2)-}- a(e) + . . ., sa ~ a(S) -~- a(7) +. . ., s4 ~- a(a) + a(S)-~- . . . e*  Wegen *sl +s2-]-sa-~s4 -~,~ a (k) > 1 1* -~ log *qi--1 ~-~* log qt muff wenigstens eine yon diesen Summen gr6Ber als ~ logq~ sein. Es sei dies etwa ftir die erste der Fall. Dann haben wir in der Folge tier Kettenbruehnenner, die in dieser Summe auftreten (es sei ihre Anzahl etwa durch u bezeichnet):

$$a^{(4\nu-8)} = a_{i_1}, \ a^{(4\nu-7)} = a_{i_2}, \ldots, \ a^{(5)} = a_{i_{\nu-1}}, \ a^{(1)} = a_{i_{\nu}}$$

eine Folge mit folgenden Eigenschaffen: 1. Die Differenzen *atk--at~+,*  sind wenigstens gleieh 8. 2. Ist ein ai, unter diesen gleich 1, so ist das vorhergehende a (ate-1) aueh gleieh 1. 3. Die Summe der *at~* ist grOl~er als log *qt,* wo i nicht kleiner ist als alle Indizes *ik.* 4. Alle *ik* sind

ungerade (oder alle gerade). Wir ordnen nun jedem *ai~* eine Zahl b~ zu, indem wir setzen

$$b_k = \left[\frac{a_{i_k}}{2}\right](a_{i_k} \ge 2), \quad b_k = 1 (a_{i_k} = 1).$$

Welter setzen wir

$$x = b_1 q_{i_1-1} + b_2 q_{i_2-1} + \ldots + b_{\nu} q_{i_{\nu}-1}, x = b_1 q_{i_1-1} + x', x' = b_2 q_{i_2-1} + x'', \ldots$$

Dann gilt, wie wir nun zeigen wollen, allgemein

$$x^{(k)} < q_{i_{k+1}}.$$

Denn ftir k ~ v--1 ist dies richtig, wegen x (~-1) ~-- *b~qi~-i ~ ai~ qi~-~ ~qi~.*  Ist aber dies ftir *k--~ v-- 1, v--2, ..., v--k* riehtig, so folgt ffir x(~-~-l):

$$x^{(\nu-k-1)} = b_{\nu-k} q_{i_{\nu-k}-1} + x^{(\nu-k)} \le a_{i_{\nu-k}} q_{i_{\nu-k}-1} + q_{i_{\nu-k+1}} < a_{i_{\nu-k}} q_{i_{\nu-k}-1} + q_{i_{\nu-k}-2} = q_{i_{\nu-k}}.$$

Daher erhalten wir ftir *S(x),* da alle ~\_~ dasselbe Vorzeiehen haben (nach unserer Annahme sind alle "~;k-~ positiv):

$$S(x) = -\sum_{k=1}^{\nu} \frac{b_k}{2} \left( 1 - \frac{(b_k q_{i_k-1} + 2 x^{(k)} + 1) |\vartheta_{i_k-1}|}{q_{i_k}} \right),$$

WO X (~) = 0 ZU setzen ist.

*bk* Der Koeffizient yon ~- ist aber ftir k < ~ gr01ter als

$$\frac{(a_{i_k} - b_k) \, q_{i_k-1} + q_{i_{k-2}} - 2 \, q_{i_{k+1}}}{q_{i_k}}$$

und dies ist ffir *ai~>~2,* da q~-2 ~2qi~-4 > 2q,~+1 ist,

$$> \frac{\frac{a_{i_k}}{2} q_{i_k-1}}{a_{i_k} q_{i_k-1} + q_{i_k-2}} > \frac{1}{4}.$$

Fiir a~ ~ 1 aber ist nach unserer Annahme auch a~-i ~ 1. Daher ist dann

$$1 - \frac{(b_k \, q_{i_k-1} + 2 \, x^{(k)} + 1) \, |\, \mathcal{Y}_{i_k-1}|}{q_{i_k}} > \frac{q_{i_k-2} - 2 \, q_{i_{k+1}}}{q_{i_k-1} + q_{i_k-2}} = \frac{q_{i_k-2} - 2 \, q_{i_{k+1}}}{2 \, q_{i_k-2} + q_{i_k-3}}.$$

Wegen

$$q_{i_k-2} > 2 q_{i_k-4} > 4 q_{i_k-6} > 4 q_{i_{k+1}}, \quad q_{i_k-3} < q_{i_k-2}$$

ist aber dieser Ausdruck

$$> \frac{q_{i_k-2} - \frac{q_{i_k-2}}{2}}{3 \, q_{i_k-2}} = \frac{1}{6}.$$

Der Wert der Klammer ist also in beiden Fällen  $> \frac{1}{6}$  und dasselbe gilt auch für  $k = \nu(x^{(\nu)} = 0)$ . So folgt

$$|S(x)| > \sum_{k=1}^{\nu} \frac{b_k}{12} \ge \sum_{k=1}^{\nu} \frac{a_{i_k}}{36} > \frac{1}{36 \cdot 20} \log q_i$$

Andererseits ist  $x = x^{(0)} < q_{i_1} \le q_{i_2}$ . Daher gilt

$$|S(x)| > \frac{1}{720} \log x.$$

Und zu derselben Ungleichung führt die Annahme, daß von den Summen (3) die zweite größer ist als die erste. Da wir nun beliebig große q zugrunde legen können, ergibt sich daher

$$\overline{\lim} \frac{|S(x)|}{\log x} \ge \frac{1}{720} > 0.$$

Unsere Überlegung gestattet aber nicht etwa zu beweisen, daß beide Relationen

$$\overline{\lim} \frac{S(x)}{\log x} > 0, \ \underline{\lim} \frac{S(x)}{\log x} < 0$$

gelten. Es folgt vielmehr aus unserem Resultat nur, daß eine von diesen Relationen stets notwendig gelten muß. Wir werden nun beweisen, daß beide Relationen zugleich bei einer festen reellen Irrationalität  $\alpha$  nicht notwendig erfüllt sein müssen. Es kann vorkommen, daß die positiven oder die negativen Werte der Summe S(x) von wesentlich kleinerer Ordnung sind als  $\log x$ . Wir wollen beweisen, daß wenn g(x) eine monoton, aber noch so langsam ins Unendliche wachsende Funktion von x ist, sich stets solche  $\alpha$  finden lassen,  $da\beta$ 

$$\overline{\lim_{x=\infty}} \frac{S(x)}{\varphi(x)} \leq 0$$

ist, und ebenso solche, für die

$$\underline{\lim} \frac{S(x)}{\varphi(x)} \ge 0$$

Zu dem Zwecke definieren wir α durch den Kettenbruch:

ist. Zu dem Zwecke definieren wir 
$$\alpha$$
 of  $\alpha = \frac{1}{1} + \frac{1}{a_2} + \frac{1}{1} + \frac{1}{a_4} + \frac{1}{1} + \frac{1}{a_6} + \dots$ 

Hier sind also alle Kettenbruchnenner mit ungeraden Indizes gleich 1. Für die Kettenbruchnenner mit geraden Indizes wählen wir aber solche Zahlen, die sehr rasch anwachsen. Ist nun ein x durch seine Entwickelung nach den zugehörigen qigegeben:

$$x = b q_i + x', x' = b' q_{i_k} + x'', \dots, x^{(k-1)} = b^{(k-1)} q_{i_{k-1}} + x^{(k)}, x^{(k)} = 0, (b = b^{(0)}),$$

so ergibt sich dann für 
$$S(x)$$
 aus der Formel (2)

$$S(x) = \sum_{e=0}^{k-1} \nu_{i_e}, \ \nu_{i_e} = -\frac{b^{(e)}}{2} \left( 1 - \frac{(b^{(e)} q_{i_e} + 2x^{(e+1)} + 1) |\vartheta_{i_e}|}{q_{i_e+1}} \right) \text{sign } \vartheta_{i_e}.$$

Ist  $\vartheta_{i_e} > 0$ , is gerade, so ist  $b^{(e)}$  gleich 1. Da der Ausdruck in der Klammer in  $\nu_{i_n}$  absolut  $\leq 1$  ist, ist dann

$$\nu_{i_e} > -\frac{1}{2}.$$

Ist aber  $\vartheta_{i_e} < 0$ , so ist  $i_e$  ungerade. Solange der Ausdruck in der Klammer >0 ist, ist  $\nu_{i_*}>0$ . Ist aber  $\nu_{i_*}$  negativ, so gilt die Abschätzung

$$\begin{split} \nu_{i_{e}} > \frac{b^{(e)}}{2} \Big( \frac{q_{i_{e}+1} - b^{(e)} q_{i_{e}} - 2 x^{(e+1)} - 1}{q_{i_{e}+1}} \Big) = \\ = \frac{b^{(e)}}{2} \Big( \frac{(a_{i_{e}+1} - b^{(e)}) q_{i_{e}} + q_{i_{e}-1} - 2 x^{(e+1)} - 1)}{a_{i_{e}+1} q_{i_{e}} + q_{i_{e}-1}} \Big) > \frac{b^{(e)}}{2} \Big( \frac{-2 q_{i_{e}}}{a_{i_{e}+1} q_{i_{e}} + q_{i_{e}-1}} \Big) > \\ > \frac{-a_{i_{e}+1} q_{i_{e}}}{a_{i_{e}+1} q_{i_{e}} + q_{i_{e}-1}} > -1. \end{split}$$

Daher folgt für S(x)

$$S(x) > -i$$
.

Nun gilt aber für  $q_i$  die Ungleichung (i > 1)

$$q_i > a_1 a_2 a_3 \ldots a_i = a_2 a_4 a_6 \ldots$$

Aus ihr folgt, daß man die  $a_{2m}$  so rasch anwachsen lassen kann, daß ials Funktion des Näherungsnenners  $q_i$  beliebig langsam anwächst, so daß man für  $q_i \rightarrow \infty$ 

$$\frac{i}{\varphi(q_i)} \to 0$$

hat. Dann folgt aber, da  $x \ge q_i$  ist:

$$\underline{\lim} \frac{S(x)}{\varphi(x)} \ge \underline{\lim} \frac{-i}{\varphi(q_i)} = 0.$$

Und ebenso kann man erreichen, indem man alle  $a_i$  mit geraden Indizes gleich 1 annimmt und  $a_i$  mit ungeraden Indizes sehr stark anwachsen läßt, daß

$$\overline{\lim} \frac{S(x)}{\varphi(x)} \leq 0$$

wird.

Es erhebt sich hier noch die Frage, ob es solche Irrationalitäten  $\alpha$  gibt, für die etwa die positiven oder die negativen Werte von S(x) absolut beschränkt bleiben, oder ob für jede reelle Irrationalität  $\alpha$  S(x) beliebig großer positiver und beliebig großer negativer Werte fähig ist. Die Beantwortung dieser Frage mit meiner Methode scheint etwas komplizierter zu sein, und ich habe diese Frage nicht näher untersucht.

## III.

Mit Hilfe Ihrer Resultate über die Möglichkeit einer in bezug auf die einzelnen Intervalle gleichmäßigen Fehlerabschätzung in den Sätzen über die gleichmäßige Verteilung der Reste  $R(n\alpha)$  mod. Eins läßt sich die WEYLsche Methode<sup>11</sup>) zum Nachweis von

$$\sum_{1}^{x} e^{2\pi i n^{k} a} = o(x)$$

so ausbauen, daß sie im Falle k=2 zu schärferen Resultaten führt, unter spezielleren Annahmen über die Natur der Irrationalität  $\alpha$ . So kann man z. B. auf diesem Wege für Irrationalitäten  $\alpha$  mit beschränkten Kettenbruchnennern

$$\sum_{1}^{x} e^{2\pi i n^{2} a} = O\left(x^{\frac{3}{4}}\right)$$

beweisen. Dies ist zwar nicht das genaue Ergebnis der Herren HARDY und LITTLEWOOD<sup>12</sup>):

$$\sum_{1}^{x} e^{2\pi i n^2 a} = O\left(x^{\frac{1}{2}}\right),$$

welches von ihnen mit Hilfe einer asymptotischen Transformationsformel für die Partialsummen der Thetafunktionen hergeleitet wurde. Es ist indessen wohl von Interesse, auch den im folgenden dargelegten Weg

<sup>&</sup>lt;sup>11</sup>) H. WEYL. Über die Gleichverteilung von Zahlen modulo Eins. Math. Ann., Bd. 77, p. 313-352.

<sup>12)</sup> In den beiden oben zitierten Abhandlungen.

zu gehen, weil diese Methode in vielen anderen Fällen sehr rasch zu Resultaten führt, wo die Methode der Herren HARDY und LITTLEWOOD sich nur sehr umständlich anwenden läßt.

Ich will zunächst zeigen, daß meine Methode sich nicht nur zur Abschätzung von S(x), sondern auch zur direkten Abschätzung der Anzahl der  $R(n\alpha)$  in einem vorgegebenen Intervall verwenden läßt.

Es sei  $\alpha = a_0 + \frac{1}{a_1} + \frac{1}{a_2} + \dots$  die Kettenbruchentwickelung der reellen

Irrationalität a,

$$\frac{p_0}{q_0}, \frac{p_1}{q_1}, \ldots, \frac{p_i}{q_i}, \ldots$$
  $(q_0 = 1, q_1 = a_1, \ldots)$ 

die Folge der Näherungsbrüche von  $\alpha$ . Man entwickle ein ganzes x > 1 nach dem Schema (1)

$$x = bq_i + x', \ x' = b'q_{i_k} + x'', \ldots, \ x^{(k-1)} = b^{(k-1)}q_{i_{k-1}}$$

Nun sei

(I) 
$$0 \dots \varrho$$
,  $\varrho \leq 1$ 

ein festes Intervall, zu dem 0 und e mitgerechnet werden.

Wir nehmen zunächst an, daß  $[q_i\varrho] \ge 1$ ,  $[q_i(1-\varrho)] \ge 1$  ist. Es ist

$$\alpha = \frac{p_i}{q_i} + \frac{\vartheta_i}{q_i q_{i+1}}, \quad R(n \alpha) = R\left(\frac{n p_i}{q_i} + \frac{n \vartheta_i}{q_i q_{i+1}}\right).$$

Für  $0 < n < q_{i+1}$  liegt nun  $R(n\alpha)$  für positive  $\vartheta_i$  sicher dann in I, wenn  $R\left(\frac{n\,p_i}{q_i}\right) < \varrho - \frac{1}{q_i}$  ist und jedenfalls nur dann, wenn  $R\left(\frac{n\,p_i}{q_i}\right) < \varrho$  ist. Für  $0 < n \le b\,q_i$  kommt das erste wenigstens  $b\left([q_i\varrho]-2\right)$  mal und das letzte höchstens  $b\left([q_i\varrho]+1\right)$  mal vor. Für negative  $\vartheta_i$  liegt  $R(n\alpha)$  sicher in I, wenn  $R\left(\frac{n\,p_i}{q_i}\right) \ne 0$  und in I liegt, und jedenfalls nur dann, wenn  $R\left(\frac{n\,p_i}{q_i}\right) < \varrho + \frac{1}{q_i}$ , also wenigstens  $b\left[q_i\varrho\right]$  mal und höchstens  $b\left([q_i\varrho]+2\right)$  mal. Daher liegen für  $0 < n \le b\,q_i$  im ganzen  $b\,q_i\varrho + \Theta$  Reste  $R(n\alpha)$  in I, wo  $|\Theta| \le 3\,b$  ist.

Wir betrachten nun  $R(n'\alpha)$  für  $b q_i < n' \le b q_i + x'$ . Läuft n von 1 bis x', so gilt

$$R\left((bq+n)\alpha\right) = R\left(n\alpha + \frac{bq_ip_i}{q_i} + \frac{bq_i\vartheta_i}{q_iq_{i+1}}\right) = R\left(n\alpha + \frac{bq_i\vartheta_i}{q_iq_{i+1}}\right).$$

Dies liegt nun im allgemeinen zugleich mit  $R(n\alpha)$  in I. Eine Ausnahme könnte nur eintreten, wenn

- 1.  $g_i > 0$  ist, und ein Wert von  $R(n\alpha)$  in I in der Nähe von  $\varrho$  liegt, näher als  $\frac{b g_i}{q_{i+1}}$ , also jedenfalls näher als  $\frac{1}{q_i}$ ,
- 2.  $\vartheta_i > 0$  ist, und ein Wert von  $R(n\alpha)$  in der Nähe von 1 liegt, näher als  $\frac{b \vartheta_i}{a_{i+1}}$ ,
- 3.  $\vartheta_i < 0$  ist, und ein Wert von  $R(n\alpha)$  in der Nähe von 0 liegt, näher als  $\frac{b|\vartheta_i|}{a_{i+1}}$ ,
- 4.  $\vartheta_i < 0$  ist, und ein Wert von  $R(n\alpha)$  außerhalb I in der Nähe von  $\varrho$  liegt, näher als  $\frac{b |\vartheta_i|}{q_{i+1}}$ .

Jede von diesen Möglichkeiten kann aber höchstens zweimal eintreten. Denn liegen zwei Reste  $R(n'\alpha)$  und  $R(n''\alpha)$  für  $n' < n'' \le x' < q_i$  in einem und demselben Intervall von der Länge  $\frac{1}{q_i}$ , so muß der absolut kleinste Rest von  $n''\alpha - n'\alpha = \frac{(n''-n')\,p_i}{q_i} + \frac{(n''-n')\,\vartheta_i}{q_i\,q_{i+1}}$  modulo 1 absolut  $<\frac{1}{q_i}$  sein. Dann muß aber  $(n''-n')\,p_i \equiv \pm 1 \pmod{q_i}$  sein, da  $(n''-n')\,|\vartheta_i| < q_{i+1}$ , und zwar gilt das Pluszeichen, wenn  $\vartheta_i < 0$ , das Minuszeichen, wenn  $\vartheta_i > 0$  ist.

Bezeichnen wir also die Anzahl der Reste  $R(n\alpha)$  für  $0 < n \le x$ , die innerhalb I liegen, durch N(x), so folgt

$$N(x) = b q_i \varrho + \Theta_1 + N(x').$$
  $(|\Theta_1| < 3 b + 2 \le 5 b)$ 

Ist aber  $[q_i \varrho] < 1$ , so können innerhalb I höchstens 2b+2 Reste  $R(n\alpha)$   $(n \le x)$  liegen. Denn liegt für n' und n''(n''>n')  $R(n\alpha)$  in demselben Intervall von der Länge  $<\frac{1}{q_i}$ , so ist der absolut kleinste Rest von

$$n''\alpha-n'\alpha=\frac{(n''-n')p_i}{q_i}+\frac{(n''-n')\vartheta_i}{q_i q_{i+1}}$$

modulo 1 absolut kleiner als  $\frac{1}{q_i}$ . Dann muß aber entweder

$$n''-n' \equiv 0 \operatorname{oder} (n''-n') p_i \equiv -\operatorname{sign} \vartheta_i (\operatorname{mod} q_i)$$

sein, und für  $n'' \le x < (b+1)q_i$  sind diese Kongruenzen höchstens (2b+1)-mal erfüllt, ja durch  $x > bq_i$  sogar höchstens 2mal. Daher gilt in diesem Falle

$$N(x) \le 2b + 2, \quad N(x') \le 2,$$
  
 $N(x) = b q_i \varrho + \Theta_1 + N(x'), \quad |\Theta_1| < 4b.$ 

Ist endlich  $[q_i(1-\varrho)] < 1$ , so liegen fast alle  $R(n\alpha)$   $(n \le x)$  innerhalb I, höchstens bis auf 2b+2, und ebenso liegen alle  $R(n\alpha)$   $(n \le x')$  innerhalb I, höchstens bis auf 2. Daher gilt

$$N(x) = x - \Theta_2, \ |\Theta_3| \le 2b + 2, \ N(x') = x' - \Theta_3, \ |\Theta_3| \le 2,$$

$$N(x) = b q_i + N(x') - \Theta_2 + \Theta_3 = b q_i \varrho + N(x') + b q_i (1 - \varrho) - \Theta_2 + \Theta_3 =$$

$$= N(x) = b q_i \varrho + N(x') + \Theta_1, \ |\Theta_1| \le 5b$$

womit diese Formel in allen Fällen bewiesen ist. Nunmehr folgt

$$N(x) = \sum_{e=0}^{e=k-1} b^{(e)} q_{i_e} \varrho + \Theta_4 \sum_{e=0}^{e=k-1} b^{(e)} = x \varrho + \Theta_4 \sum_{e=0}^{e=k-1} b^{(e)}. \qquad |\Theta_4| \leq 5$$

Wollen wir nun allgemeiner die Anzahl der  $R(n\alpha)$  berechnen, die in einem Intervall  $\varrho_1 \ldots \varrho_2$   $(0 \le \varrho_1 < \varrho_2 \le 1)$  von der Länge  $\varrho$  liegen, so ist sie offenbar gleich der Differenz der Anzahlen N(x), die sich auf die Intervalle  $0 \ldots \varrho_1$ ,  $0 \ldots \varrho_2$  beziehen, mit einem Fehler, der absolut höchstens gleich 2 ist. Bezeichnen wir diese Anzahl wieder durch N(x), so gilt

$$N(x) = x\varrho + \Theta_5 \sum_{e=0}^{e=k-1} b^{(e)}. \qquad |\Theta_5| \leq 12$$

Für die Summe  $\sum b^{(e)}$  haben wir aber bereits unter verschiedenen Annahmen über  $\alpha$  Abschätzungen hergeleitet.

Sind alle  $a_n$  beschränkt,  $\leq A$ , so gilt für die Summe der  $b^{(e)}$ :

$$\sum_{e=0}^{e=k-1} b^{(e)} \le 3 A \log x. \qquad (x > 10)$$

Daher ist dann

$$N(x) = x \varrho + \Theta_6 A \log x. \qquad |\Theta_6| \leq 36$$

Hat aber  $\alpha$  die Eigenschaft, daß für ein positives festes r

$$q_{i+1} = O(q_i^r),$$

so gilt, wie wir gesehen haben, für  $\sum b^{(e)}$ 

$$\sum_{e=0}^{e=k-1} b^{(e)} = O\left(x^{1-\frac{1}{r}}\right).$$

Daher gilt für solche Irrationalitäten  $\alpha$  — zu ihnen gehören nach LIOUVILLE-THUE-SIEGEL alle reellen algebraischen Irrationalitäten —

$$N(x) = x \rho + O\left(x^{1-\frac{1}{r}}\right).$$

Fiir trrationalitaten *a,* die der ersten ST(~RMERschen Bedingung gentigen:

$$q_{i+1} < e^{\lambda q_i}$$
,

erhalten wir ganz analog

$$N(x) = x\varrho + O\left(\frac{x}{\log x}\right)$$

und endlich ftir Irrationalitaten, die der zweiten STORMERschen Bedingung gentigen:

$$q_{i+1} < e^{\lambda q_i^2},$$

erhalten wir

$$N(x) = x \varrho + O\left(\frac{x}{V \log x}\right).$$

Und in allen diesen Absch~tzungen ist 0 gleichm~Big in bezug auf alle Intervalle, so dab man die L~tnge Q des Intervalls auch yon x abhi~ngig machen kann, wovon wir sofort Gebrauch machen werden.

Wir betrachten nun ftir eine reelle Irrationalit~t a die Summe:

$$\sigma_x = \sum_{0}^{x} n \ e^{2\pi i (\alpha n^2 + \beta n)} \qquad (\alpha, \beta \text{ reell})$$

und wenden auf sie die WEYLsche Umformung is) an.

Die Konjugierte yon a~ ist

$$\overline{\sigma}_x = \sum_{0}^{x} n e^{-2\pi i (\alpha n^2 + \beta n)}.$$

Daher ist

$$|\sigma_x|^2 = \sum_{0}^{x} n_n e^{2\pi i (\alpha m^2 + \beta m - \alpha n^2 - \beta n)} = \sum_{\nu} \sum_{n} e^{2\pi i \nu (2\alpha n + \alpha \nu + \beta)}$$

Hier ist m = n + ~ gesetzt, so daB, wenn tiber v und n summiert wird, die Bedingungen 0 ~ n <\_ x, 0 \_\_< n + ~ ~ x Summationsintervalle ftir n und ~ definieren. Hier nimmt also ~ alle ganzen Werte yon --x bis @ x an, und ftir ein festes ~ niInmt n alle Werte zwischen 0 und n--] J,[ oder zwischen ]~l und n, je nachdem ~ \_\_> 0 oder =< 0 ist. Wir erhalten daher ftir [ax['

$$|\sigma_x|^2 \leq \sum_{\nu} |S_{\nu}|, \quad S_{\nu} = \sum_{n} e^{2\pi i \nu 2\alpha n},$$

won in der Summe S~ das durch ~ festgelegte Summationsintervall durchlauft. Wir schittzen nun die Summen 8~ verschieden ab, je nachdem 2 v a modulo 1 zwischen den Grenzen --~... +e liegt oder nicht. Dabei ist e eine beliebige positive Zahl ~ \_~\_t, die wir sp~ter yon x

la) Vgl. WEYL a. a. 0.

abhängig machen werden. Ist  $2 \nu \alpha$  modulo 1 nicht zwischen den Grenzen  $-\epsilon \dots + \epsilon$  enthalten, so summieren wir  $S_{\nu}$  als eine geometrische Reihe und erhalten

$$|S_{\nu}| < \frac{1}{\sin \pi \ \epsilon}.$$

Liegt aber  $2\nu\alpha$  modulo 1 zwischen den Grenzen  $-\epsilon \ldots + \epsilon$ , so ist  $S_{\nu}$  jedenfalls absolut kleiner als x+1. So erhalten wir schließlich, wenn wir durch  $N_{\varepsilon}(x)$  die Anzahl der  $\nu$  bezeichnen, für die  $2\nu\alpha$  modulo 1 zwischen den Grenzen  $-\epsilon \ldots + \epsilon$  liegt,

$$|\sigma_x|^2 \leq \frac{(2x+1-N_{\epsilon}(x))}{\sin \pi \epsilon} + N_{\epsilon}(x)(x+1).$$

Wir setzen nun  $\epsilon = \frac{1}{\sqrt{x}}$ . Dann erhalten wir, wegen

$$\sqrt{x} \sin \frac{\pi}{\sqrt{x}} > \pi, \qquad (x > 4)$$

$$|\sigma_x|^2 \leq x^{\frac{3}{2}} + N_{\varepsilon}(x) x.$$

Es bleibt nur noch  $N_{\varepsilon}(x)$  abzuschätzen. Aus unserem obigen Ergebnis folgt

$$N_{\varepsilon}(x) = 4 \sqrt{x} + O\left(\sum_{0}^{k-1} b^{(e)}\right) + O\left(\sum_{0}^{\overline{k}-1} \overline{b}^{(e)}\right),$$

denn es sind erstens zwei Intervalle von der Länge  $\frac{1}{\sqrt{x}}$  zu berücksichtigen,

zweitens handelt es sich um die Reste von  $\nu 2\alpha$  und von  $\nu (-2\alpha)$  für nicht negative  $\nu$ . Dementsprechend beziehen sich die Zahlen  $\overline{k}, \overline{b}^{(e)}$  auf die Näherungsbrüche von  $-2\alpha$ . Es ist aber sofort einzusehen, daß wenn für die Nenner  $q_i$  der Näherungsbrüche einer reellen Irrationalität  $\alpha$  die Relation gilt

$$q_{i+1} < \varphi(q_i),$$

wo die nicht abnehmende Funktion  $\varphi(y) > 2 y \ (y \ge 1)$  ist, eine ähnliche Relation  $\overline{q}_{i+1} < 2 \varphi(\overline{q}_i)$  auch für die Nenner der Näherungsbrüche  $\frac{-\overline{p}_i}{\overline{q}_i}$  von  $-\alpha$  gilt. Denn wäre  $\overline{q}_{i+1} > 2 \varphi(\overline{q}_i) > 2 \overline{q}_i$ , so würde

$$\left|-\alpha + \frac{\overline{p}_i}{\overline{q}_i}\right| < \frac{1}{\overline{q}_i \overline{q}_{i+1}} < \frac{1}{2 \, \overline{q}_i \varphi \left(\overline{q}_i\right)}, \quad \left|\alpha - \frac{\overline{p}_i}{\overline{q}_i}\right| < \frac{1}{2 \, \overline{q}_i \varphi \left(\overline{q}_i\right)} < \frac{1}{2 \, \overline{q}_i^2}$$

sein, ~ wtirde dann ein Naherungsbrueh 2L yon a sein, dann gilt aber q~ ql

$$\left|\alpha - \frac{p_i}{q_i}\right| > \frac{1}{q_i(\varphi(q_i) + 2q_i)} > \frac{1}{2q_i\varphi(q_i)},$$

und dies widerspricht der obigen Ungleiehung.

Erhalten wir nun ftir ~b (e) und ~b ~e) Abschatzungen *O(Vx),* so

gilt dann **(') (')**  *, ax=Ox u .* 

Diese Abschi~tzung gilt nun stets, wenn a beschritnkte Kettenbruchnenner hat, oder allgemeiner, wenn *q~+~= O(qi~).* Dies findet man insbesondere nach den Si~tzen yon Herrn SIEGEL ffir alle reellen algebraischen Zahlen vom 2. und 3. Grade.

Kann man aber *~b (e)* und ~ie) nicht dureh *O(Vx)* absehi~tzen, so erhalten wir schwi~ehere Abschiitzungen ffir \*x. Ist allgemein q~+~ *O(q?'),* r > 2, so ist, wie wir gesehen haben,

$$\sum_{0}^{k-1} b^{(e)} = O\left(x^{1-\frac{1}{r}}\right), \quad \sum_{0}^{\overline{k}-1} \overline{b^{(e)}} = O\left(x^{1-\frac{1}{r}}\right).$$

Daher ist in diesem Fall

$$|\sigma_x|^2 = O\left(x^{2-\frac{1}{r}}\right), \quad \sigma_x = O\left(x^{1-\frac{1}{2r}}\right). \quad (r > 2)$$

Ist aber *q~+l ~ O(eaqg, it > O,* so erhalten wir

$$|\sigma_x|^2 = O\left(\frac{x^2}{\log x}\right), \quad \sigma_x = O\left(\frac{x}{V \log x}\right).$$

*Ffir qi+ l ~ O(e&'2), it > 0,* erhalten wir schlieNich

$$\sigma_x = O\left(\frac{x}{\sqrt[4]{\log x}}\right).$$

Hamburg, Juli 1921.

**,qathematisches Seminar der Universitit.**