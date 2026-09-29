## **Werk**

**Titel:** Manuscripta Mathematica

**Verlag:** Springer-International

**Jahr:** 1989

**Kollektion:** Mathematica

**Werk Id:** PPN365956996\_0065

**PURL:** http://resolver.sub.uni-goettingen.de/purl?PID=PPN365956996\_0065|LOG\_0016

## **<u>Terms and Conditions</u>**

The Goettingen State and University Library provides access to digitized documents strictly for noncommercial educational, research and private purposes and makes no warranty with regard to their use for other purposes. Some of our collections are protected by copyright. Publication and/or broadcast in any form (including electronic) requires prior written permission from the Goettingen State- and University Library.

Each copy of any part of this document must contain there Terms and Conditions. With the usage of the library's online system to access or download a digitized document you accept the Terms and Conditions.

Reproductions of material on the web site may not be made for or donated to other repositories, nor may be further reproduced without written permission from the Goettingen State- and University Library.

For reproduction requests and permissions, please contact us. If citing materials, please give proper attribution of the source.

## **Contact**

Niedersächsische Staats- und Universitätsbibliothek Göttingen  
Georg-August-Universität Göttingen  
Platz der Göttinger Sieben 1  
37073 Göttingen  
Germany  
Email: gdz@sub.uni-goettingen.de

ZU EINEM SATZ VON SKOLEM ÜBER LINEARE  
UNABHÄNGIGKEIT VON WERTEN GEWISSER  
THETAREIHEN

K. VÄÄNÄNEN$^*$ und R. WALLISSER

We consider arithmetic properties of the solution  
of a functional equation $f(qx) = xf(x) + 1$, where $q \ne 0$  
is a rational number satisfying certain conditions. A  
linear independence measure is obtained for the values  
of $f$ and its derivatives at rational points, both in the  
archimedean and $p$-adic case. The proof uses a refinement  
of the method followed by Skolem in the corresponding  
qualitative considerations.

### 1. Einführung und Ergebnisse

In der Arbeit [6] hat Skolem die von Hermite zum  
Beweis der Transzendenz von $e$ entwickelte Methode in der  
von Perron [5] angegebenen Form angewandt, um das fol-  
gende Ergebnis zu zeigen: Es sei

$$
(1)\quad f(x) = \sum_{n=0}^{\infty} q^{-\binom{n+1}{2}}x^n,
$$

$q > 1$ eine ganze rationale Zahl. Ferner seien $\alpha_1,\ldots,\alpha_l$  
solche von Null verschiedene rationale Zahlen, daß kei-  
ner der Brüche $\alpha_i/\alpha_j$, $i \ne j$, eine Potenz von $q$ ist. Un-  
ter diesen Voraussetzungen sind die Werte $f(0)$ und  
$f^{(s)}(\alpha_j)$, $j = 1,\ldots,l$; $s = 0,1,\ldots$ linear unabhängig  
über $\mathbb{Q}$.

\* Diese Arbeit entstand während der erste Autor Stipen-  
diat der Alexander von Humboldt-Stiftung war.

Hier wird das Ergebnis auf rationale $q$ und auf nichtarchimedische Körper $\mathbb{Q}_p$ erweitert. Mit Hilfe einer Variation der Methode von Skolem wird jedem qualitativen Ergebnis ein quantitatives an die Seite gegeben. Solche Maße für die lineare Unabhängigkeit haben für imaginär-quadratische Zahlkörper im archimedischen Fall zunächst Bundschuh und Shiokawa [2] angegeben. Vor kurzem hat durch Hinzuname von Werten der Ableitungen Katsurada [3] diese Resultate erweitert. Ferner hat Stihl in [7] für diese und ähnliche Funktionen mit Hilfe von Pade Approximationen lineare Unabhängigkeitsmaße gewonnen. Schließlich sei auf die umfangreichen qualitativen Ergebnisse von Bezivin [1] hingewiesen, die dieser mit einer mehr funktionentheoretischen Methode für Funktionen einer Funktionenklasse erhalten hat, die unsere Funktion als Spezialfall enthält. Die hier benutzte Variation des Skolemschen Ansatzes vermeidet komplizierte Determinantenbetrachtungen, führt zu den gleichen Abschätzungen wie in [2] und [3] und läßt darüberhinaus, falls im Zähler von $q$ eine Primzahl aufgeht, eine einheitliche Behandlung des archimedischen und nichtarchimedischen Falles zu. Für einen Stammbruch $q$ wird der nichtarchimedische Fall mit der Methode von Maier [4] in [8] gesondert betrachtet.

Wie üblich bezeichne $|\,|=|\,|_\infty$ den archimedischen Betrag von $\mathbb{R}$ und $|\,|_p$ die nichtarchimedische Bewertung von $\mathbb{Q}_p$ bezüglich der Primzahl $p$, normalisiert durch $|p|_p=1/p$. Dann wird gezeigt

SATZ. Es seien $l,\sigma$ nichtnegative ganze Zahlen, $q=r/s\in\mathbb{Q}$, $(r,s)=1$, $|r|>1$, $s\geq1$, $h=h(q)=\max\{|r|,s\}$. $\alpha_i$, $i=1,\ldots,l$, seien von Null verschiedene rationale Zahlen, $\alpha_i/\alpha_j\ne q^n$ für alle $n\in\mathbb{Z}$ und $i\ne j$. Es sei $p$ prim oder $p=\infty$ und

$$
\tag{2}
\gamma=\delta(p)+(\log |s|_p)/(\log h)<\Gamma=\Gamma(l,\sigma)=
(2l(\sigma+1)+1-\sqrt{1+4l^2(\sigma+1)^2})/(2l(\sigma+1))
$$

mit $\delta(\infty)=0$ und $\delta(p)=1$ für $p$ prim.

$$
(3)\quad L=h_0f(0)+\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}f^{(\tau)}(\alpha_j)
$$

sei eine Linearform in den Werten $f(0)$, $f^{(\tau)}(\alpha_j)$ mit ganzen rationalen Koeffizienten $h_0$, $h_{\tau,j}$, die nicht alle Null sind. Dann gilt: Für jedes $\epsilon>0$ gibt es eine effektiv berechenbare positive Konstante $\Lambda=\Lambda(q,p,\alpha_1,\ldots,\alpha_l,l,\sigma,\epsilon)$, so daß mit

$$
\theta=\theta(l,\sigma,\gamma)=\frac{2l(\sigma+1)-1+\sqrt{1+4l^2(\sigma+1)^2}}{2-\gamma(2l(\sigma+1)+1+\sqrt{1+4l^2(\sigma+1)^2})}
$$

und

$$
H=\max\{|h_0|,\ |h_{\tau,j}|\}
$$

$$
|L|_p>\Lambda H^{-\delta(p)-\theta-\epsilon}
$$

ist.

**BEMERKUNG.** Aus (2) folgt $|q|_p>1$, so daß $f$ (vgl. (1)) in $\mathbb{Q}_p$ konvergiert.

## 2. Die Methode von Hermite in der Form von Perron

Es sei

$$
f(x)=\sum_{n=0}^{\infty}k_nx^n,\quad f(0)\ne0,
$$

und

$$
(4)\quad P(x)=P_0(x)=\sum_{n=0}^{m}\gamma_nk_nx^n
$$

irgendein Polynom. Diesem wird mit Hilfe der Polynome

$$
(5)\quad P_\mu(x)=\sum_{n=\mu}^{m}\gamma_nk_{n-\mu}x^{n-\mu}
$$

ein Polynom $P^*(x)$ zugeordnet durch

$$
(6)\quad P^*(x)=\sum_{\mu=0}^{m}P_\mu(x).
$$

Man erhält im Konvergenzbereich von $f$

$$
(7)\quad \Delta(x)=P^*(x)-P^*(0)f(x)/f(0)=-\sum_{n=0}^{m}\gamma_n\sum_{j=n+1}^{\infty}k_jx^j.
$$

Betrachtet man die Linearform (3), so folgt aus (7)

$$
(8)\quad h_0P^*(0)+\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}P^{*(\tau)}(\alpha_j)= \sum_{\tau=0}^{\sigma}\sum_{j=1}^{l} h_{\tau,j}\Delta^{(\tau)}(\alpha_j) + P^*(0)L/f(0).$$

Um zu einer guten unteren Abschätzung von $L$ zu kommen  
hat man ein Polynom $P(x)$ zu finden, für das die Linear-  
form

$$
(9)\quad h_0P^*(0) + \sum_{\tau=0}^{\sigma}\sum_{j=1}^{l} h_{\tau,j}P^{*(\tau)}(\alpha_j)
$$

eine von Null verschiedene ganze rationale Zahl ist, und  
für das der Ausdruck

$$
\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l} h_{\tau,j}\Delta^{(\tau)}(\alpha_j)
$$

betragsmäßig möglichst klein wird.

Wir spezialisieren uns nun auf die Funktion (1),  
also auf

$$
k_n=q^{-\binom{n+1}{2}},\quad n=0,1,\ldots,
$$

wobei $q$ den Voraussetzungen im Satz genügen soll. Da die  
Funktion (1) die Funktionalgleichung

$$
(10)\quad f(qx)=xf(x)+1
$$

erfüllt, haben wir in diesem Falle für die Polynome $P_\mu$  
die folgende Rekursion,

$$
(11)\quad P_{\mu+1}(x)=(P_\mu(qx)-P_\mu(0))/x,\quad \mu=0,1,\ldots,m-1.
$$

Für das Ausgangspolynom $P(x)=P_0(x)$ wählen wir in Abän-  
derung des Ansatzes von Skolem [6] das bezüglich aller  
$\alpha_j$ unsymmetrische Polynom

$$
(12)\quad P(x)=Kx^{\nu+t+1}\prod_{j=1}^{l}Q_j(x);
$$

dabei sind $\nu,t\in\mathbb{N}$, $K\ne0$ ist eine Konstante, die später  
noch festgelegt wird, und

$$
\begin{aligned}
(13)\quad Q_j(x)={}&(x-\alpha_j)^{\sigma+1}\cdots(x/q^{\nu(j)-1}-\alpha_j)^{\sigma+1}\times\\
&(x/q^{\nu(j)}-\alpha_j)^\sigma(x/q^{\nu(j)+1}-\alpha_j)^{\sigma-1}\cdots\\
&(x/q^{\nu(j)+\sigma-1}-\alpha_j)
\end{aligned}
$$

mit

$$
\nu(j)=\nu+(j-1)(\sigma+1),\quad j=1,\ldots,l.
$$

Für den Grad $m$ des Polynoms $P$ gilt damit

$$
m=(\sigma+1)\sum_{j=1}^{l}\nu(j)+l\binom{\sigma+1}{2}+\nu+t+1.
$$

Dann lassen sich die beiden folgenden Hilfssätze beweisen, aus denen sich das Nichtverschwinden der Linearform (9) ergibt.

### 3. Zwei Hilfssätze über Teilbarkeit

Wir wählen eine Primzahl $\rho$ mit $\rho\mid r$. Für eine ratio-  
nale Zahl $u/v$ setzen wir $\nu_\rho(u/v)=a$, falls $u/v=\rho^a u_1/v_1$, $\rho\nmid u_1$, $\rho\nmid v_1$, gilt. Aufgrund der Funktionalgleichung (10) können wir o.B.d.A. (vgl. Bundschuh und Shiokawa [2]) die $\alpha_j$ so anordnen, daß die Teilbarkeitsordnungen $\nu_\rho(q)=f\geq1$, $\nu_\rho(\alpha_j)=g_j$ in der folgenden Weise ge-  
ordnet sind,

$$
\tag{14}
0\leq g_1\leq g_2\leq\cdots\leq g_l<f.
$$

Für die Konstante $K$ in (12) wählen wir nun den Wert

$$
K=q^{\binom{t+2}{2}-\binom{\nu+t+2}{2}}\rho^{-e(\nu,t)},
$$

$$
e(\nu,t)=(\sigma+1)\nu\sum_{j=1}^{l}g_j+(t+1)g_1.
$$

Für die Ordnungen $\nu_\rho(P^{*(\sigma-i)}(\alpha_j))$ und $\nu_\rho(P^*(0))$ ergeben sich dann die in den folgenden Hilfssätzen angegebenen Relationen.

HILFSATZ 1. Es gibt Konstanten $C_{j,i}$ und eine posi-  
tive Konstante $C$, die alle nicht von $\nu$ und $t$ abhängen, so daß für alle $j=1,\ldots,l$; $i=0,1,\ldots,\sigma$ und für $t\geq C$

$$
\nu_\rho(P^{*(\sigma-i)}(\alpha_j))=((\nu(j)+i-\nu)f+g_j-g_1)t+C_{j,i}
$$

gilt.

Beweis. Für alle $\mu\leq\nu+t+1$ haben wir, wegen (11), (12) und (13),

$$
\tag{15}
P_\mu(x)=q^{\binom{t+2}{2}-\binom{\nu+t+2-\mu}{2}}\rho^{-e(\nu,t)}x^{\nu+t+1-\mu}\prod_{j=1}^{l}Q_{j,\mu}(x)
$$

mit

$$
Q_{j,\mu}(x)=(q^\mu x-\alpha_j)^{\sigma+1}\cdots(q^{\mu-\nu(j)+1}x-\alpha_j)^{\sigma+1}x
$$

$$(q^{\mu-\nu(j)}x-\alpha_j)^\sigma\cdots(q^{\mu-\nu(j)-\sigma+1}x-\alpha_j).$$

Hieraus folgt für alle $j=1,\ldots,l$, $t>l(\sigma+1)$

$$P_\mu^{(\tau)}(\alpha_j)=0,\quad \mu<\nu(j),\quad \tau=0,1,\ldots,\sigma,$$

$$P_{\nu(j)+i}^{(\tau)}(\alpha_j)=0,\quad \tau=0,1,\ldots,\sigma-i-1;\quad i=0,1,\ldots,\sigma-1.$$

Ferner ergibt sich für alle $i=0,1,\ldots,\sigma$

$$
\begin{aligned}
Q_{k,\nu(j)+i}^{\nu(j)+i}(x)
&=(q^{\nu(j)+i}x-\alpha_k)^{\sigma+1}\cdots\\
&\quad(q^{\nu(j)+i-\nu(k)+1}x-\alpha_k)^{\sigma+1}
(q^{\nu(j)+i-\nu(k)}x-\alpha_k)^\sigma\cdots\\
&\quad(q^{\nu(j)+i-\nu(k)-\sigma+1}x-\alpha_k),
\quad k=0,1,\ldots,j-1;
\end{aligned}
$$

$$
\begin{aligned}
Q_{j,\nu(j)+i}^{\nu(j)+i}(x)
&=(q^{\nu(j)+i}x-\alpha_j)^{\sigma+1}\cdots
(q^{i+1}x-\alpha_j)^{\sigma+1}\\
&\quad(q^ix-\alpha_j)^\sigma\cdots(x-\alpha_j)^{\sigma-i}
\cdots(q^{i+1-\sigma}x-\alpha_j);
\end{aligned}
$$

$$
\begin{aligned}
Q_{k,\nu(j)+i}^{\nu(j)+i}(x)
&=(q^{\nu(j)+i}x-\alpha_k)^{\sigma+1}\cdots
(x-\alpha_k)^{\sigma+1}\cdots\\
&\quad(q^{\nu(j)+i-\nu(k)+1}x-\alpha_k)^{\sigma+1}
(q^{\nu(j)+i-\nu(k)}x-\alpha_k)^\sigma\cdots\\
&\quad(q^{\nu(j)+i-\nu(k)-\sigma+1}x-\alpha_k),
\quad k=j+1,\ldots,l.
\end{aligned}
$$

Faßt man die $\rho$-Potenzen in diesen Ausdrücken zusammen, so findet man, wegen $(14)$,

$$
\begin{aligned}
\nu_\rho\bigl(P_{\nu(j)+i}^{(\sigma-i)}(\alpha_j)\bigr)
={}&\left\{\binom{t+2}{2}
-\binom{\nu+t+2-\nu(j)-i}{2}\right\}f-e(\nu,t)\\
&+(\nu+t+1-\nu(j)-i)g_j
+\nu_\rho\left\{(\sigma-i)!\times
\prod_{k=j+1}^{l}(\alpha_j-\alpha_k)^{\sigma+1}\right\}\\
&+\sum_{k=1}^{j-1}\left((\sigma+1)\nu(k)g_k+
\binom{\sigma+1}{2}g_k\right)\\
&+\left(\nu(j)(\sigma+1)+\sigma+\cdots+(\sigma-i+1)\right)g_j\\
&-\sum_{n=1}^{\sigma-i-1}(\sigma-i-n)(nf-g_j)\\
&+\sum_{k=j+1}^{l}\left\{(\nu(j)+i)(\sigma+1)g_k
-\sum_{n=1}^{\nu(k)-1-\nu(j)-i}(\sigma+1)(nf-g_j)\right.\\
&\qquad\left.-\sum_{n=1}^{\sigma}n\left((\nu(k)-\nu(j)-i+\sigma-n)f-g_j\right)\right\}\\
={}&(\nu(j)+i-\nu)ft-e(\nu,t)+(t+1)g_j+
\end{aligned}
$$

$$
\begin{aligned}
&(\sigma+1)\left\{\sum_{k=1}^{j}\nu(k)g_k+
\sum_{k=j+1}^{l}\nu(j)g_k\right\}+C_{j,i}^{*}\\
&= ((\nu(j)+i-\nu)f+g_j-g_1)t+C_{j,i}
\end{aligned}
$$

($C_{j,i}^{*}$ und später $C_{j,i}^{**}$, $C_{j,i}^{***}$ sind Konstanten, die nicht von $\nu$ und $t$ abhängen). Man erkennt ebenfalls aus diesen Polynomen, daß jeder Koeffizient von $P_{\nu(j)+i}$ den Faktor $\rho$ mindestens in der Potenz

$$
\nu_\rho(P_{\nu(j)+i}^{(\sigma-i)}(\alpha_j))-tg_j+C_{j,i}^{**}
$$

enthält. Daher kommt in jedem Koeffizienten von $P_{\nu(j)+i+k}$, $k\geq1$, $\rho$ mindestens in der folgenden Potenz vor,

$$
\begin{aligned}
&\nu_\rho(P_{\nu(j)+i}^{(\sigma-i)}(\alpha_j))-tg_j+C_{j,i}^{**}
+(\nu+t+1-\nu(j)-i)f\\
&=\nu_\rho(P_{\nu(j)+i}^{(\sigma-i)}(\alpha_j))+(f-g_j)t+C_{j,i}^{***}.
\end{aligned}
$$

Ist nun $t\geq\max\{|C_{j,i}^{***}|\}+1$, so folgt aus diesen Betrachtungen

$$
\begin{aligned}
&\nu_\rho(P^{*(\sigma-i)}(\alpha_j))
=\nu_\rho(P_{\nu(j)+i}^{(\sigma-i)}(\alpha_j))=\\
&((\nu(j)+i-\nu)f+g_j-g_1)t+C_{j,i}.
\end{aligned}
$$

Damit ist Hilfsatz 1 bewiesen.

<u>HILFSATZ 2. Es gibt eine Konstante $C_{0,0}$, die nicht
von $\nu$ und $t$ abhängt, so daß für alle $t>l(\sigma+1)$</u>

$$
\nu_\rho(P^*(0))=\binom{t+2}{2}f-tg_1+C_{0,0}
$$

<u>ist.</u>

<u>Beweis.</u> Aus (15) ergibt sich sofort $P_\mu(0)=0,\ \mu=$
$0,1,\ldots,\nu+t$. Ferner haben wir

$$
\begin{aligned}
P_{\nu+t+1}(x)
&=q^{\binom{t+2}{2}}\rho^{-e(\nu,t)}
\prod_{j=1}^{l}Q_{j,\nu+t+1}(x)\\
&=\sum_{n=0}^{m-(\nu+t+1)}c_nx^n,
\end{aligned}
$$

wobei, für alle $t>l(\sigma+1)$, $n=1,2,\ldots$,

$$
\begin{aligned}
&\nu_\rho(c_n)>\nu_\rho(c_0)
=\binom{t+2}{2}f-e(\nu,t)
+\sum_{j=1}^{l}\left\{(\sigma+1)\nu(j)g_j\right.\\
&\left.\qquad+\binom{\sigma+1}{2}g_j\right\}
=\binom{t+2}{2}f-tg_1+C_{0,0}
\end{aligned}
$$

gilt. Hieraus läßt sich sofort auf Hilfssatz 2 schließen.

4. Abschätzungen für gewisse Werte von $P^*(x)$ und $\Delta(x)$

Im Folgenden bedeuten $c_1$, $c_2$, $\ldots$ positive Konstanten, die nicht von $\nu$ und $t$ abhängen.

HILFSATZ 3. Es gibt natürliche Zahlen $c_1$, $c_2$ so daß mit

$$
\Omega=s^{f(\nu,t)}|r_\rho|^{c_1}b^{2l(\sigma+1)\nu+t+c_2},
$$

$$
f(\nu,t)=l(\sigma+1)\binom{\nu+1}{2}+\binom{m-\nu+1}{2},\quad b=\text{k.g.V.}\{b_j\},
$$

alle Zahlen

$$
\Omega P^*(0),\quad \Omega P^{*(\tau)}(\alpha_j),\quad j=1,\ldots,l;\quad \tau=0,1,\ldots,\sigma,
$$

ganzrational sind und den Ungleichung

$$
\max\{|\Omega P^*(0)|,\ |\Omega P^{*(\tau)}(\alpha_j)|\}\leq c_3^{\nu+t}h^{f(\nu,t)}
$$

genügen.

Beweis. $P_\nu(x)$ ist ein Polynom vom Grad $m-\nu$.

$$
l(\sigma+1)\binom{\nu+1}{2}
$$

ist der Exponent der größten Potenz von $q$, die in den Koeffizienten von $P_\nu(x)$ auftritt, der Exponent der kleinsten ist $\geq-c_4$. Aus (11) ergibt sich dann, daß die größten und kleinsten Potenzen von $q$, die in den Koeffizienten der Polynome $P_\mu(x)$, $\mu=\nu,\ldots,m$, auftreten, einen Exponenten haben, der höchstens gleich $f(\nu,t)$ ist und mindestens $-c_4$ beträgt. Ferner genügen die Potenzprodukte

$$
\alpha_1^{i_1}\alpha_2^{i_2}\cdots\alpha_l^{i_l},
$$

die in den Koeffizienten dieser $P_\mu(x)$ vorkommen, der Ungleichung $i_1+i_2+\cdots+i_l\leq l(\sigma+1)\nu+c_5$. Darum sind alle Zahlen der Form

$$
\Omega P^*(0),\quad \Omega P^{*(\tau)}(\alpha_j),\quad j=1,\ldots,l;\quad \tau=0,1,\ldots,\sigma,
$$

ganz rational, falls man

$$
\Omega=s^{f(\nu,t)}|r_\rho|^{c_1}b^{2l(\sigma+1)\nu+t+c_2}
$$

setzt. Dabei sind $c_1=\max\{c_4,|C_{1,0}|\}$ und $c_2=m-\nu-

$$l(\sigma + 1)\nu - t + c_5.$$

Leicht leitet man auch die Abschätzungen ab,

$$
\max\{|\Omega P^*(0)|,\ |\Omega P^{*(\tau)}(\alpha_j)|\}
\leq
\begin{cases}
\Omega c_6^{\nu+t}|q|^{f(\nu,t)}, & |q|>1,\\
\Omega c_7^{\nu+t}, & |q|<1.
\end{cases}
$$

Damit ist Hilfsatz 3 bewiesen.

HILFSATZ 4. Es sei $p$ eine Primzahl oder $\infty$. Ist $|q|_p>1$, dann gilt

$$
|P^*(0)|_p\leq c_8^{\nu+t}|q|_p^{g(\nu,t)},
$$

wobei

$$
g(\nu,t)=\binom{t+2}{2}+l(\sigma+1)\left(\binom{\nu+t+1}{2}-\binom{t+2}{2}\right)+\binom{m-\nu-t}{2}
$$

ist.

Beweis. Wir haben

$$
P_{\nu+t+1}(x)=q^{\binom{t+2}{2}}\rho^{-e(\nu,t)}\prod_{j=1}^{l}Q_{j,\nu+t+1}(x).
$$

Daher ist die höchste Potenz von $q$, die in den Koeffizienten von $P_\mu(x)$, $\mu=\nu+t+1,\ldots,m$, vorkommt, höchstens von der Ordnung

$$
\begin{aligned}
&\binom{t+2}{2}+\sum_{j=1}^{l}\left\{(\sigma+1)\left(\binom{\nu+t+1}{2}-\binom{\nu+t+2-\nu(j)}{2}\right)\right.\\
&\qquad\left.+\sigma(\nu+t+1-\nu(j))+\cdots+(\nu+t+2-\nu(j)-\sigma)\right\}+\binom{m-\nu-t}{2}\\
&\leq g(\nu,t)+c_9t.
\end{aligned}
$$

Wegen $|q|_p>1$ ergibt diese Abschätzung unmittelbar Hilfsatz 4.

Zum Beweis unseres Satzes benötigen wir noch eine obere Schranke für $|\Delta^{(\tau)}(\alpha_j)|_p$, $j=1,\ldots,l$; $\tau=0,1,\ldots,\sigma$. Diese wird im folgenden Hilfsatz hergeleitet.

HILFSATZ 5. $p$ sei prim oder $\infty$. Ist $|q|_p>1$, so gilt für alle $j=1,\ldots,l$; $\tau=0,1,\ldots,\sigma$ und für alle $\nu\geq c_{10}$

$$
|\Delta^{(\tau)}(\alpha_j)|_p\leq c_{11}^{\nu+t}|q|_p^{\binom{t+2}{2}-\binom{\nu+t+2}{2}}.
$$

\underline{Beweis.} Nach (7) haben wir für $|q|_p > 1$

$$
\Delta(x)=-\sum_{n=0}^{m}\gamma_n\sum_{j=n+1}^{\infty}k_jx^j.
$$

Hier ist $\gamma_n=0$ für $n=0,1,\ldots,\nu+t$. Daher wird

$$
\begin{aligned}
\Delta^{(\tau)}(x)
&=-\sum_{n=\nu+t+1}^{m}\gamma_n\sum_{j=n+1}^{\infty}j(j-1)\cdots(j-\tau+1)k_jx^{j-\tau}\\
&=-\sum_{n=\nu+t+1}^{m}\gamma_nk_nx^{n-\tau}
\sum_{j=n+1}^{\infty}j(j-1)\cdots(j-\tau+1)k_jx^{j-n}/k_n,
\end{aligned}
$$

$\tau=0,1,\ldots,\sigma$.

Ferner ergibt sich

$$
k_j/k_n=k_{j-n}/q^{n(j-n)}.
$$

Im archimedischen Fall finden wir mit

$$
h(j,\tau)=j(j-1)\cdots(j-\tau+1)/|q|^{n(j-n)}
$$

für alle $\tau=0,1,\ldots,\sigma$; $j=n+1,\ldots$; $\nu\geq c_{12}$

$$
\log h(j,\tau)\leq\tau\log j-n(j-n)\log|q|\leq c_{13}n.
$$

Damit folgt die Abschätzung

$$
\left|\sum_{j=n+1}^{\infty}j(j-1)\cdots(j-\tau+1)k_jx^{j-n}/k_n\right|
\leq e^{c_{13}n}\sum_{j=0}^{\infty}|k_jx^j|
$$

für alle $n=\nu+t+1,\ldots,m$; $\nu\geq c_{12}$. Nach der Definition von $P$ in (4), (12) und (13) ergibt sich

$$
\sum_{n=\nu+t+1}^{m}|\gamma_nk_nx^n|
\leq |q|^{\binom{t+2}{2}-\binom{\nu+t+2}{2}}\rho^{-e(\nu,t)}|x|^{\nu+t+1}
\prod_{j=1}^{l}(|x|+|\alpha_j|)^{\nu(j)(\sigma+1)+\binom{\sigma+1}{2}},
$$

und so erhalten wir

$$
(16)\quad |\Delta^{(\tau)}(\alpha_j)|_\infty
\leq c_{14}^{\nu+t}|q|_\infty^{\binom{t+2}{2}-\binom{\nu+t+2}{2}},
\quad j=1,\ldots,l;
$$

$$
\tau=0,1,\ldots,\sigma,
$$

für alle $\nu\geq c_{12}$.

Ist $p$ prim, $|q|_p>1$, so wird

$$
|\gamma_nk_n|_p\leq\left(\max_j\{1,|\alpha_j|_p\}\right)^{l(\sigma+1)\nu+c_{15}}|q|_p^{\binom{t+2}{2}-\binom{\nu+t+2}{2}}
$$

$$
\leq c_{16}^{\nu+t}|q|_p^{\binom{t+2}{2}-\binom{\nu+t+2}{2}},
\quad n=0,1,\ldots,m.
$$

Ferner gilt

$$
\begin{aligned}
\left|j(j-1)\cdots(j-\tau+1)k_jx^{j-n}/k_n\right|_p
&\leq \left|q^{\binom{n+1}{2}-\binom{j+1}{2}}x^{j-n}\right|_p\\
&=(|q|_p^{-(j+n+1)/2}|x|_p)^{j-n},\quad \tau=0,1,\ldots,\sigma;\\
j&=n+1,\ldots;\quad n=\nu+t+1,\ldots,m,
\end{aligned}
$$

und damit folgt sofort, daß für alle $\nu\geq c_{17}$

$$
\tag{17}
\begin{aligned}
\left|\Delta^{(\tau)}(\alpha_j)\right|_p
&\leq c_{18}^{\nu+t}|q|_p^{\binom{t+2}{2}-\binom{\nu+t+2}{2}},
\quad j=1,\ldots,l;\\
\tau&=0,1,\ldots,\sigma,
\end{aligned}
$$

gilt. Mit (16) und (17) ist Hilfsatz 5 gezeigt.

### 5. Beweis des Satzes

Es sei $p$ eine Primzahl oder $\infty$ und $|q|_p>1$. Bezeich-
nen wir

$$
Y=\Omega\left(h_0P^*(0)+\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}P^{*(\tau)}(\alpha_j)\right).
$$

Aus (8) leitet man in $\mathbb{Q}_p$ ab,

$$
\tag{18}
Y=\Omega\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}\Delta^{(\tau)}(\alpha_j)+\Omega P^*(0)L.
$$

Nach Hilfsatz 3 ist $Y$ eine ganze rationale Zahl. Wir zei-
gen, daß man $t$ so wählen kann, daß $Y\ne0$ ist. Dafür set-
zen wir

$$
\nu_p(h_0)=D_{0,0},\quad \nu_p(h_{\tau,j})=D_{j,\tau},\quad j=1,\ldots,l;
$$

$$
\tau=0,1,\ldots,\sigma
$$

($\infty$ ist zugelassen). Nach Hilfsatz 1 und Hilfsatz 2 gilt
dann

$$
\nu_p(h_0P^*(0))=\binom{t+2}{2}f-tg_1+C_{0,0}+D_{0,0}=s_{0,0},
$$

$$
\begin{aligned}
\nu_p\left(h_{\tau,j}P^{*(\tau)}(\alpha_j)\right)
&=\left((\nu(j)+\sigma-\tau-\nu)f+g_j-g_1\right)t\\
&\quad+C_{j,\sigma-\tau}+D_{j,\tau}=s_{j,\tau},\quad j=1,\ldots,l;
\end{aligned}
$$

$$
\tau=0,1,\ldots,\sigma.
$$

Ist $(j,\tau)\ne(j^*,\tau^*)$, $j,j^*\geq1$, dann wird

$$
\begin{aligned}
&(\nu(j^*)+\sigma-\tau^*-\nu)f+g_{j^*}-g_1-(\nu(j)+\sigma-\tau-\\
&\nu)f-g_j+g_1=(\nu(j^*)-\nu(j)+\tau-\tau^*)f+g_{j^*}-g_j\\
&\ne0,
\end{aligned}
$$

wegen $|\tau-\tau^*|\leq\sigma$, $|g_{j^*}-g_j|<f$. Sind daher $s_{j,\tau}$ und $s_{j^*,\tau^*}$ endlich, so gibt es höchstens eine natürliche Zahl $t$, für welche $s_{j,\tau}=s_{j^*,\tau^*}$ gilt. Ist $s_{0,0}$ endlich, so existieren für jedes endliche $s_{j,\tau}$, $j\geq1$, höchstens zwei Werte $t\in\mathbb{N}$ mit der Eigenschaft $s_{0,0}=s_{j,\tau}$. Daher gibt es eine endliche Menge $S$, die Anzahl ihrer Elemente sei $N$, von natürlichen Zahlen, so daß $Y$ für alle $t$, die nicht in $S$ liegen, nicht verschwindet. Für ein solches ganz rationales und von Null verschiedenes $Y$ gilt die Produktformel ($P$ enthält die Primzahlen und $\infty$)

$$
\tag{19}
1=|Y|_p\prod_{P\ne p}|Y|_P.
$$

Wir koppeln nun $\nu$ und $t$ so, daß wir, mit einer positiven Zahl $\beta$, $t=[\beta\nu]$ setzen ($[x]=$ größte ganze Zahl $\leq x$) und wählen $\beta$ und $\nu$ später so, daß $t\notin S$ gilt.

Für $p=\infty$ folgt aus (18) und (19),

$$
\tag{20}
1\leq |Y|=|\Omega|\left|\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}\Delta^{(\tau)}(\alpha_j)+P^*(0)L\right|.
$$

Aus den Hilfssätzen 3 und 5 ergibt sich

$$
\begin{aligned}
\left|\Omega\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}\Delta^{(\tau)}(\alpha_j)\right|
&\leq Hc_{19}^{\nu+t}s^{f(\nu,t)}\times\\
|q|^{\binom{t+2}{2}-\binom{\nu+t+2}{2}}
&\leq Hc_{20}^{\nu}\left(s/|r|^{\Gamma(\beta)}\right)^{\Gamma_1(\beta)\nu^2/2}=\\
&Hc_{20}^{\nu}\left(h^{\delta(\infty)-\Gamma(\beta)}|s|_\infty\right)^{\Gamma_1(\beta)\nu^2/2}
\end{aligned}
$$

mit

$$
\Gamma_1(\beta)=l^2(\sigma+1)^2+l(\sigma+1)+1+2(l(\sigma+1)+1)\beta+\beta^2,
$$

$$
\Gamma(\beta)=(1+2\beta)/\Gamma_1(\beta).
$$

Ist $p$ prim, dann wird

$$
\begin{aligned}
\tag{21}
1\leq |Y||Y|_p
&\leq |Y|\max\left\{\left|\Omega\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}\Delta^{(\tau)}(\alpha_j)\right|_p,\\
&\qquad\left|\Omega P^*(0)L\right|_p\right\}.
\end{aligned}
$$

Aus Hilfsatz 3 schließen wir auf

$$
\tag{22}
|Y|\leq Hc_{21}^{\nu+t}h^{f(\nu,t)}.
$$

Schließlich folgt aus Hilfsatz 5

$$
\begin{aligned}
|Y|\left|\Omega\sum_{\tau=0}^{\sigma}\sum_{j=1}^{l}h_{\tau,j}\Delta^{(\tau)}(\alpha_j)\right|_p
&\leq Hc_{22}^{\nu+t}(h|s|_p)^{f(\nu,t)}\times\\
|q|_p^{\binom{t+2}{2}-\binom{\nu+t+2}{2}}
&\leq Hc_{23}^{\nu}(h^{1-\Gamma(\beta)}|s|_p)^{\Gamma_1(\beta)\nu^2/2}=\\
& Hc_{23}^{\nu}(h^{\delta(p)-\Gamma(\beta)}|s|_p)^{\Gamma_1(\beta)\nu^2/2}.
\end{aligned}
$$

Für $\beta>0$ wird $\Gamma(\beta)$ maximal an der Stelle $\beta=\beta^*=(-1+\sqrt{1+4l^2(\sigma+1)^2})/2$. Wir wählen daher $\beta=\beta^*$ und setzen

$$
\Gamma_1=\Gamma_1(\beta^*),\quad \Gamma=\Gamma(\beta^*)=
\frac{2l(\sigma+1)+1-\sqrt{1+4l^2(\sigma+1)^2}}{2l(\sigma+1)}.
$$

Ferner sei

$$
R_p=(h^{\delta(p)-\Gamma}|s|_p)^{\Gamma_1/2}.
$$

Auf Grund der Voraussetzung (2) gilt $R_p<1$. Daher kann man $\nu$ so wählen, daß mit $c_{24}=\max\{c_{20},c_{23}\}$

$$
\tag{23} Hc_{24}^{\nu}R_p^{\nu^2}<1/2
$$

gilt. Um dies zu erreichen, setzen wir

$$
\tag{24} \nu=[((1+\epsilon)(\log H)/\log R_p^{-1})^{1/2}]+k,
$$

und wählen die natürliche Zahl $k\in\{1,3,\ldots,2N+1\}$ so, daß $t\notin S$ gilt. Man rechnet leicht nach, daß aus (24) die Ungleichung (23) folgt, falls $H\geq c_{25}$ ist. $c_{25}$ wird hier gleich so groß gewählt, daß wir $t>\max\{C,l(\sigma+1)\}$ und $\nu\geq c_{10}$ haben.

Die Ungleichungen (20), (21), (22) und (23) ergeben dann

$$
1\leq 2|Y|^{\delta(p)}|\Omega P^*(0)L|_p\leq
2(Hc_{26}^{\nu+t}h^{f(\nu,t)})^{\delta(p)}|\Omega P^*(0)|_p|L|_p.
$$

Zusammen mit Hilfssatz 3, Hilfssatz 4 und (24) erhält man nun

$$
\begin{aligned}
1&\leq |L|_pH^{\delta(p)}c_{27}^{\nu}(h^{\delta(p)}|s|_p)^{f(\nu,t)}|q|_p^{g(\nu,t)}\\
&\leq |L|_pH^{\delta(p)}c_{28}^{\nu}(h^{\delta(p)}|r|_p)^{\Gamma_1(1-\Gamma)\nu^2/2}=
\end{aligned}
$$

$$
\begin{aligned}
&= |L|_p H^{\delta(p)}c_{28}^{\nu}h^{\Gamma_1(1-\Gamma)\nu^2/2}\\
&\leq |L|_p H^{\delta(p)}c_{29}^{\sqrt{\log H}}
H^{(1+\epsilon)\Gamma_1(1-\Gamma)(\log h)/(-2\log R_p)}\\
&= |L|_p H^{\delta(p)}c_{29}^{\sqrt{\log H}}\times
H^{(1+\epsilon)(1-\Gamma)(\log h)/((\Gamma-\delta(p))\log h-\log|s|_p)}\\
&= |L|_p H^{\delta(p)}c_{29}^{\sqrt{\log H}}
H^{(1+\epsilon)(1-\Gamma)/(\Gamma-\gamma)}\\
&\leq |L|_p H^{\delta(p)+(1+2\epsilon)(1-\Gamma)/(\Gamma-\gamma)}
\end{aligned}
$$

für alle $H \geq c_{30}$. Dabei ist $(1-\Gamma)/(\Gamma-\gamma)=\theta$, und der  
Satz ist bewiesen.

<u>Literatur</u>

1. BEZIVIN, J.-P.: Indépendance linéaire des valeurs des  
solutions transcendantes de certaines équations fonc-  
tionelles. Manuscr. Math. <u>61</u>, 103-129 (1988)

2. BUNDSCHUH, P., SHIOKAWA, I.: A measure for the linear  
independence of certain numbers. Result. Math. <u>7</u>,  
130-144 (1984)

3. KATSURADA, M.: Linear independence measures for cer-  
tain numbers. Result. Math. <u>14</u>, 318-329 (1988)

4. MAIER, W.: Potenzreihen irrationalen Grenzwertes.  
J. Reine Angew. Math. <u>156</u>, 93-148 (1927)

5. PERRON, O.: Irrationalzahlen; 2. Aufl. New York:  
Chelsea Publishing Company 1951

6. SKOLEM, Th.: Some theorems on irrationality and line-  
ar independence. Den 11te Skandinaviske Matematiker-  
kongress Trondheim 1949, 77-98 (1949)

7. STIHL, Th.: Arithmetische Eigenschaften spezieller  
Heinescher Reihen. Math. Ann. <u>268</u>, 21-41 (1984)

8. VÄÄNÄNEN, K., WALLISSER, R.: A linear independence  
measure for certain p-adic numbers. Eingereicht

| K. Väänänen | R. Wallisser |
|---|---|
| Department of Mathematics | Mathematisches Institut der |
| University of Oulu | Albert-Ludwigs-Universität |
| 90570 Oulu 57, Finland | 7800 Freiburg i. Br., B.R.D. |

(Eingegangen am 24.April 1989)
