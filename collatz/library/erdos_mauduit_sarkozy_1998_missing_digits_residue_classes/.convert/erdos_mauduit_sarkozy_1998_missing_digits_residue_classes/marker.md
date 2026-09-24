# On Arithmetic Properties of Integers with Missing Digits I: Distribution in Residue Classes

## Paul Erdos\*

Mathematical Institute of the Hungarian Academy of Science, H-1053 Budapest, Rea ltanoda u. 1315, Hungary

## Christian Mauduit

Institut de Mathe matiques de Luminy, CNRS-UPR9016, 163 av. de Luminy, case 907, F-13288 Marseille Cedex 9, France

## and

## Andra s Sa rko zy\*

Department of Algebra and Number Theory, Eo tvo s Lora nd University, H-1088 Budapest, Muzeum krt. 68, Hungary

Communicated by Alan C. Woods

Received July 18, 1996

Consider all the integers not exceeding x with the property that in the system number to base g all their digits belong to a given set D/[0, 1, ..., g, &1]. The distribution of these integers in residue classes to ``not very large'' moduli is studied. 1998 Academic Press

## SECTION 1

Throughout this paper we use the following notations: We denote by R, Z, and N the sets of the real numbers, integers and positive integers. We write l1(N)=log N, l2(N)=log log N, l3(N)=log log log N. If F(N)=O(G(N)), then we write F(N)<<G(N); if the implied constant depends on certain parameters :, ;, ... (but on no other parameters), then we write F(N)= O:, ;, ...(G(N)) and F(N)<<:, ;, ... G(N). We denote by |(n) the number of

<sup>\*</sup> Research partially supported by Hungarian National Foundation for Scientific Research, Grant 1901 and CEE fund CIPA-CT92-4022. This paper was written when the first and the third authors were visiting the Laboratoire de Mathe matiques Discre tes (UPR 9016 CNRS), Marseille.

distinct prime factors of n and by 0(n) the number of prime factors of n counted with multiplicity. The greatest prime factor of the integers n will be denoted by P(n) and .(n) is Euler's function. If : is a real number, we write e(:)=e<sup>2</sup>i?: and &:&=d(:, Z) the distance of : to the closest integer.

Let g # N be fixed with

$$g \geqslant 2. \tag{1.1}$$

If n # N, then representing n in the number system to base g:

$$n = \sum_{j=0}^{\mu} a_j g^j, \qquad 0 \le a_j \le g - 1,$$

we write

$$S(n) = \sum_{j=0}^{\mu} a_j.$$

For N # N, m # N, r # Z we write

$$\mathscr{U}_{(m,r)}(N) = \{n: n \leqslant N, S(n) \equiv r \pmod{m}\}.$$

The arithmetic structure of the sets U<sup>m</sup>, <sup>r</sup>(N) has been studied by Gelfond [GEL]. His main result which extends an earlier result of Fine [FIN] is the following:

RU1. If m # N is fixed with

$$(m, g-1) = 1, (1.2)$$

then for all r # Z and all ``small'' q # N. the set U(m, <sup>r</sup>)(N) is well-distributed in the residue classes modulo q.

As an application of the result above, Gelfond estimated the number of ``z-free'' elements of U(m, <sup>r</sup>) (N):

(RU 2) If g # N, m # N, z # N are fixed with (1.1), (1.2) and z>1, and r # Z, then for N+ Gelfond [GEL] gave an asymptotics for the member of elements of U(m, <sup>r</sup>) (N) which are not divisible by the z th power of a prime.

In [MS1] we studied further arithmetic properties of the elements of the sets U(m, <sup>r</sup>)(N). But one might think that these results are not very much surprising since the sets U(m, <sup>r</sup>)(N) are of ``positive density'' and would like to study ``thinner'' sets characterized by digit properties and to see whether still the same conclusion holds.

Indeed, in [MS2] we introduced the sets Vk(N) defined in the following way: if g # N, g2, N # N, k # N, 0k(g&1)(log Nlog g+1), then let

$$\mathscr{V}_k = \mathscr{V}_k(N) = \{ n : n \leqslant N, \, S(n) = k \}$$

(where again, S(n) denotes the sum of the digits in the number system to base g). We showed that for every k we have

$$|\mathscr{V}_k(N)| \ll_g N(\log N)^{-1/2}$$

so that, in fact, the sets V<sup>k</sup> are much thinner than the sets U(m, <sup>r</sup>) . In [MS2] we proved analogs of the resuts (RU 1) and (RU 2) with the sets V<sup>k</sup> in place of the sets U(m, <sup>r</sup>):

RV1. If g # N, g2, k # N, 0<k<(g&1)(log Nlog g+1),

$$\min\left(k, (g-1)\frac{\log N}{\log k} - k\right) \to +\infty,$$

m # N and m is ``small,'' then V<sup>k</sup> is well-distributed in the residue classes modulo m.

As an application of this result, (RV 2) a V-analog of (RU 2) is given in [MS2].

Several other arithmetic properties of the sets U(m, <sup>r</sup>) and V<sup>k</sup> are given in [MS1], [MS2].

## SECTION 2

In this paper, our goal is to study even thinner sets characterized by digit properties. Indeed, while |U(m, <sup>r</sup>)(N)|>>N and

$$\max_{k} |\mathscr{V}_{k}(N)| \geqslant N(\log N)^{-1/2},$$

here our goal is to study sets with cardinality <N1&<sup>=</sup> . The most natural way to construct such a set via digit properties is to consider integers with missing digits. In other words, let

$$g \in \mathbb{N}$$
,  $g \geqslant 3$ ,  $t \in \mathbb{N}$ ,  $2 \leqslant t \leqslant g - 1$ , (2.1)

$$\mathscr{D} \subset \{0, 1, ..., g-1\}, \qquad 0 \in \mathscr{D}, \qquad |\mathscr{D}| = t,$$
 (2.2)

and let WD(N) denote the set of the integers n such that 0nN and representing n in the number system to base g:

$$n = \sum_{j=0}^{\nu} a_j g^j, \qquad 0 \leqslant a_j \leqslant g - 1,$$
 (2.3)

where now

$$g^{\nu} \leqslant N < g^{\nu+1},\tag{2.4}$$

we have

$$a_j \in \mathscr{D}$$
 for  $j = 0, 1, ..., \nu$ .

(Note that the assumption 0 # D is not necessary, but it makes the discussion slightly simpler, besides the general case can be reduced to this one.) Sets of the type WD(N) have been studied in [COQ1], [COQ2], [COQ3], [FK], [MAU]. Here our goal is to prove analogs of the results (RU 1), (RU 2), (RV 1), (RV 2) for the sets W<sup>D</sup> . The study of the analogs of the other arithmetic properties studied in [MS1], [MS2] with the sets W<sup>D</sup> in place of the sets U(m, <sup>r</sup>) or V<sup>k</sup> will appear in a further paper.

First we will prove the W-analog of the results (RU 1), (RV 1):

Theorem 1. If g and t satisfy (2.1), then there exist positive constants c1=c1(g, t), c2=c2(g, t), c3=c3(g, t) such that if also (2.2) holds, and writing D=[d<sup>1</sup> , d<sup>2</sup> , ..., dt] where d1=0, we have

$$(d_2, ..., d_t) = 1,$$
 (2.5)

moreover, N # N, m # N, m2, ((g&1) g, m)=1,

$$m < \exp(c_1(\log N)^{1/2})$$
 (2.6)

and h # Z, then

$$\left| \left\{ n: n \in \mathscr{W}_{\mathscr{D}}(N), n \equiv h(\text{mod } m) \right\} \right| - \frac{1}{m} \left| \mathscr{W}_{\mathscr{D}}(N) \right|$$

$$< c_2 \frac{1}{m} \left| \mathscr{W}_{\mathscr{D}}(N) \right| \exp\left( -c_3 \frac{\log N}{\log m} \right).$$
(2.7)

(Note that the condition (2.5) is necessary since (d<sup>2</sup> , ..., dt) divides every element of WD(N).)

By Theorem 1, the set WD(N) is well-distributed in the modulo m residue classes if m<exp(c(g, t)(log N) 12 ). It follows that for such an m, WD(N) meets every residue class modulo m. One may ask the question that how large can m be with this property? We will prove the following theorem in this direction:

Theorem 2. If g, t satisfy (2.1), then there is an effectively computable number N0=N0( g, t) such that if D/[0, 1, ..., g&1], |D|=t, N>N<sup>0</sup> , then there is a prime p with the following properties: writing

$$k = \left[2\frac{\log g}{\log t}\right] + 1,$$

we have

$$p > N^{(\log t)/2(k \log g)},$$

and WD(N) meets every residue class modulo p.

From the opposite direction, one might like to show that there exist relatively small moduli m (small in terms of |WD(N)|) such that WD(N) does not meet residue class modulo m. If m>|WD(N)| then this is clearly so. We will improve on this trivial bound considerably:

Theorem 3. Let =>0. Then there is a number g0= g0(=) such that if g # N, g>g<sup>0</sup> and D=[0, 1], then for infinitely many N # N there is an m # N such that gcd(m, g)=1,

$$m < |\mathscr{W}_{\mathscr{D}}(N)|^{\varepsilon} \tag{2.8}$$

and WD(N) does not meet every residue class modulo m.

(Indeed, it will turn out that WD(N) meets only ``few'' residue classes modulo m.)

One can apply Theorem 1 to prove the W-analog of (RU 2), (RV 2):

Theorem4. If g, t, D are defined as in Theorem 1, and z # N,

$$z > \frac{\log g}{\log t},\tag{2.9}$$

then there are effectively computable constants N<sup>0</sup> , c<sup>4</sup> (both depending on g, t and z only) such that if N>N<sup>0</sup> , then the number Tz(N) of those integers n with n # WD(N) which are not divisible by the zth power of a prime p with ((g&1)g, p)=1 is

$$T_{z}(N) = \left(\xi(z) \prod_{p \mid (g-1)g} \left(1 - \frac{1}{p^{z}}\right)\right)^{-1} |\mathcal{W}_{\mathscr{D}}(N)|$$

$$\times \left(1 + O_{g, t, z} \left(\exp\left(-c_{4}(\log N)^{1/2} \left(\frac{\log t}{\log g} - \frac{1}{z}\right)\right)\right)\right) \quad (2.10)$$

Note that we have no asymptotics for Tz(N) if (2.9) does not hold. Thus, e.g., we have not been able to settle the following problem:

Problem 1. Is it true that if g # N, g6 then there are infinitely many square-free integers such that every digit of them in the number system to base g is 0 or 1?

Note that for g=3, 4 and 5 this has been proved by Filaseta and Konyagin in [FK], and the g=3 special case also follows from Theorem 4 above.

By Theorem 4, if log tlog g is ``large'' then there are many integers free of z th powers in WD(N). One might like to prove the opposite statement, i.e., that there are integers with large zth power part in WD(N). Indeed, if g, t, D are defined as in Theorem 1, z # N and z2, then by Theorem 1, for large n WD(N) contains integers with zth power part greater than exp(c(log N) 12 ). We will show that if t is close enough to g and z is small enough in terms of t and g then WD(N) contains integers with zth power parts as large as N<sup>c</sup> (with c=c(g, t, z)):

Theorem5. If g, t, D satisfy (2.1) and (2.2), and z # N,

$$z < \left(2\left(1 - \frac{\log t}{\log g}\right)\right)^{-1},\tag{2.11}$$

then there are effectively computable constants N0=N0(g; t; z) and c5=c5(g; t; z) such that if N>N<sup>0</sup> then there is a positive integer n and a prime p with

$$n \in \mathscr{W}_{\mathscr{D}}(N), \qquad p > c_5 \left(\frac{N^{(\log t)/(2\log g)}}{\log N}\right)^{1/(2z-1)}$$

and

$$p^z \mid n$$
.

Thus, e.g., if log tlog g><sup>3</sup> <sup>4</sup> then there are integers with large prime square part in WD(N). On the other hand, we have not been able to settle the following question:

Problem 2. Is it true that if g # N, g3 then there is a constant c=c(g) with the following property: there are infinitely many integers n such that every digit of them in the number system to base g is 0 or 1, and there is a prime with  $p > n^c$ ,  $p^2 | n$ ?

#### SECTION 3

Three Lemmas. To prove Theorem 1 we shall need three lemmas.

LEMMA 1. If g, t and  $\mathscr{D}$  are defined as in Theorem 1 and  $\alpha \in \mathbb{R}$ , then there is an integer j such that  $2 \le j \le t$  and

$$||d_j \alpha|| \geqslant \frac{1}{2(g-1)^2} ||\alpha||.$$
 (3.1)

*Proof of Lemma* 1. We have to distinguish two cases.

Case 1. Assume that

$$\|\alpha\| \leqslant \frac{1}{2(g-1)},$$

i.e.,  $\alpha$  can be written in the form

$$\alpha = k + \theta_1$$

with  $k \in \mathbb{Z}$  and

$$|\theta_1| = ||\alpha|| \le \frac{1}{2(g-1)}.$$
 (3.2)

Then we have

$$d_2 \alpha = d_2 k + d_2 \theta_1 = d_2 k + \theta_2 \tag{3.3}$$

where, in view of (3.2),

$$|\theta_2| = |d_2\theta_1| = d_2 |\theta_1| \le (g-1) \frac{1}{2(g-1)} = \frac{1}{2}.$$
 (3.4)

It follows from (3.3) and (3.4) that

$$||d_2\alpha|| = |\theta_2| = |d_2\theta_1|$$

so that

$$\|d_2\alpha\|=d_2\;|\theta_1|\geqslant |\theta_1|=\|\alpha\|$$

which implies (3.1) with 2 in place of j.

Case 2. Assume now that

$$\|\alpha\| > \frac{1}{2(g-1)}. (3.5)$$

If

$$\|d_2\alpha\| \geqslant \frac{1}{2(g-1)^2},$$

then (3.1) holds with j=2; thus we may assume that

$$||d_2\alpha|| < \frac{1}{2(g-1)},$$

i.e., d<sup>2</sup> : can be written in the form

$$d_2 \alpha = l + \theta_3 \tag{3.6}$$

with l # Z and

$$|\theta_3| < \frac{1}{2(g-1)^2}. (3.7)$$

Dividing (3.6) by d<sup>2</sup> we obtain

$$\alpha = \frac{l}{d_2} + \frac{\theta_3}{d_2}.\tag{3.8}$$

If d<sup>2</sup> | l then this implies

$$\|\alpha\| \leqslant \frac{|\theta_3|}{d_2} \leqslant |\theta_3| < \frac{1}{2(g-1)^2}$$

which contradicts (3.5). It follows that d<sup>2</sup> |3l so that writing ld<sup>2</sup> in the form

$$\frac{l}{d_2} = \frac{u}{v}, \qquad u \in \mathbb{Z}, \quad v \in \mathbb{N}, \quad (u, v) = 1, \tag{3.9}$$

here we have

$$v > 1 \tag{3.10}$$

and

$$v \leqslant d_2 \leqslant g - 1. \tag{3.11}$$

Then by (2.5) and (3.10) there is a j such that  $j \in \{2, 3, ..., t\}$  and  $v \nmid d_j$  whence, by (3.8), (3.9), (3.10) and (3.11),

$$\begin{aligned} \|d_j \alpha\| &= \left\| d_j \left( \frac{u}{v} + \frac{\theta_3}{d_2} \right) \right\| \ge \left\| \frac{d_j u}{v} \right\| - \frac{d_j}{d_2} \left| \theta_3 \right| \\ &\geqslant \frac{1}{v} - (g - 1) \frac{1}{2(g - 1)^2} \ge \frac{1}{g - 1} - \frac{1}{2(g - 1)} \\ &= \frac{1}{2(g - 1)} \end{aligned}$$

so that (3.1) holds and this completes the proof of Lemma 1. Write

$$u(\alpha) = u_{\mathscr{D}}(\alpha) = \sum_{k=1}^{t} e(d_k \alpha)$$

and

$$\mathscr{U}(\alpha) = \mathscr{U}_{\mathscr{D}}(\alpha) = \frac{u_{\mathscr{D}}(\alpha)}{t}.$$

LEMMA 2. If  $g, t, \mathcal{D}, \alpha$  are defined as in Lemma 1 then we have

$$|\mathcal{U}(\alpha)| \leq 1 - \frac{1}{(g-1)^5} \|\alpha\|^2.$$

*Proof of Lemma* 2. By Lemma 1 there is a j satisfying  $2 \le j \le t$  and (3.1). Then we have

$$\begin{aligned} |\mathcal{U}(\alpha)| &= \frac{1}{t} \left| \sum_{k=1}^{t} e(d_k \alpha) \right| \leqslant \frac{1}{t} \left( |e(d_1 \alpha) + e(d_1 \alpha)| + \left| \sum_{\substack{2 \leqslant k \leqslant t \\ k \neq j}} e(d_k \alpha) \right| \right) \\ &\leqslant \frac{1}{t} \left( |1 + e(d_j \alpha)| + (t - 2) \right) \end{aligned} \tag{3.12}$$

For all  $\beta \in \mathbb{R}$  we have

$$|1 + e(\beta)|^2 = 2 + 2\cos 2\pi\beta = 4(1 - \sin^2 \pi\beta)$$
  
$$\leq 4(1 - (2 \|\beta\|)^2) = 4(1 - 4 \|\beta\|^2)$$

whence

$$|1 + e(\beta)| \le 2(1 - 4 \|\beta\|^2)^{1/2} \le 2(1 - 2 \|\beta\|^2).$$

Thus it follows from (3.1) and (3.12) that

$$\begin{split} |\mathcal{U}(\alpha)| \leqslant & \frac{1}{t} \left( 2(1-2 \ \|d_j\alpha\|^2) + (t-2) \right) = 1 - \frac{4}{t} \ \|d_j\alpha\|^2 \\ \leqslant & 1 - \frac{4}{g-1} \left( \frac{1}{2(g-1)^2} \ \|\alpha\| \right)^2 = 1 - \frac{1}{(g-1)^5} \ \|\alpha\|^2 \end{split}$$

which completes the proof of Lemma 2.

Lemma 3. If  $g, m, j, \rho \in \mathbb{N}, g \ge 2, ((g-1)g, m) = 1, m \ge 2, 1 \le j \le m-1,$ 

$$\rho \geqslant 2 \frac{\log m}{\log g} + 8 \tag{3.13}$$

and  $\beta \in \mathbb{R}$ , then

$$\sum_{u=0}^{\rho-1} \left\| \beta + g^u \frac{j}{m} \right\|^2 \ge \frac{(g-1)^2}{128g^4} \frac{\rho}{\log m}.$$

Proof of Lemma 3. This is Lemma 2 in [MS2].

#### SECTION 4

Proof of Theorem 1. Consider the generating function

$$G(\alpha) = \sum_{n \in \mathscr{W}_{\alpha}(N)} e(n\alpha)$$

so that

$$G(0) = |\mathcal{W}_{\varnothing}(N)| \tag{4.1}$$

and for all  $h \in \mathbb{Z}$ ,  $m \in \mathbb{N}$  we have

$$|\{n: n \in \mathscr{W}_{\mathscr{D}}(N), n \equiv h \pmod{m}\}| = \frac{1}{m} \sum_{j=0}^{m-1} e\left(-\frac{hj}{m}\right) G\left(\frac{j}{m}\right). \tag{4.2}$$

It follows from (4.1) and (4.2) that

$$\left| \left\{ n: n \in \mathscr{W}_{\mathscr{D}}(N), n \equiv h(\text{mod } m) \right\} \right| - \frac{1}{m} \left| \mathscr{W}_{\mathscr{D}}(N) \right|$$

$$= \left| \left| \left\{ n: n \in \mathscr{W}_{\mathscr{D}}(N), n \equiv h(\text{mod } m) \right\} \right| - \frac{1}{m} G(0) \right|$$

$$\leq \frac{1}{m} \sum_{i=1}^{m-1} \left| G\left(\frac{j}{m}\right) \right|$$
(4.3)

so that it remains to estimate |G(i/m)| for

$$j \in \{1, 2, ..., m-1\}.$$
 (4.4)

As in  $\lceil MS2 \rceil$ , write N in the form

$$N = \sum_{j=1}^{s} b_{j} g^{v_{j}},$$

$$v_{1} > v_{2} > \dots > v_{s}, \qquad b_{j} \in \{1, 2, \dots, g-1\} \qquad \text{for } j = 1, 2, \dots, s$$

so that

$$g^{\nu_1} \leq N < g^{\nu_1+1}$$

whence

$$v_1 = \left\lceil \frac{\log N}{\log g} \right\rceil.$$

Moreover, for l = 1, 2, ..., s, let  $\mathcal{A}_l$  denote the set of the integers n that can be represented in the form

$$n = \sum_{i=1}^{l-1} b_i g^{\nu_i} + x g^{\nu_l} + \sum_{u=0}^{\nu_l-1} y_u g^u$$

where

$$x \in \mathcal{D} \cap \{0, 1, ..., b_l - 1\}, \quad y_u \in \mathcal{D} \quad \text{for } u = 0, 1, ..., v_l - 1,$$

and let

$$\mathcal{A}_{s+1} = \begin{cases} \{N\} & \text{if} \quad N \in \mathcal{W}_{\mathcal{D}}(N) \\ \emptyset & \text{if} \quad N \notin \mathcal{W}_{\mathcal{D}}(N). \end{cases}$$

Then clearly we have

$$\mathscr{W}_{\mathscr{D}}(N) = \bigcup_{i=1}^{s+1} \mathscr{A}_{l}$$

and

$$\mathcal{A}_1 \cap \mathcal{A}_l = \emptyset$$
 for  $1 \le j < l \le s + 1$ 

so that for all  $\alpha \in \mathbb{R}$ ,

$$G_{l}(\alpha) = \sum_{n \in \mathscr{W}_{\mathcal{Q}}(N)} e(n\alpha) = \sum_{l=1}^{s+1} \sum_{n \in \mathscr{A}_{l}} e(n\alpha) = \sum_{l=1}^{s+1} G_{l}(\alpha). \tag{4.5}$$

Here for  $1 \le l \le s$  we have

$$\begin{split} G_{l}(\alpha) &= \sum_{x} \sum_{y_{0}} \cdots \sum_{y_{v_{l}-1}} e((b_{1}g^{v_{1}} + \cdots + b_{l-1}g^{v_{l-1}} + xg^{v}_{l} + y_{0}g^{0} \\ &+ \cdots + y_{v_{l}-1}g^{v_{l}+1})\alpha) \\ &= e(b_{1}g^{v_{1}} + \cdots + b_{l-1}g^{v_{l-1}} \left( \sum_{x \in \mathscr{D} \cap \{0, 1, \dots, b_{l-1}\}} e(xg^{v_{l}}) \right) \\ &\times \prod_{u=0}^{v_{l}-1} \left( \sum_{y_{u} \in \mathscr{D}} e(y_{u}g^{u}\alpha) \right) \\ &= e(b_{1}g^{v_{1}} + \cdots + b_{l-1}g^{v_{l-1}}) \left( \sum_{x \in \mathscr{D} \cap \{0, 1, \dots, b_{l-1}\}} e(xg^{v_{l}}) \right) \prod_{u=0}^{v_{l}-1} u_{\mathscr{D}}(g^{u}\alpha) \end{split}$$

whence

$$|G_l(\alpha)| \leq |\mathcal{D}| \prod_{u=0}^{\nu_l - 1} |u_{\mathcal{D}}(g^u \alpha)| \leq g t^{\nu_l} \prod_{u=0}^{\nu_l - 1} |\mathcal{U}_{\mathcal{D}}(g^u \alpha)|. \tag{4.6}$$

Thus by  $t \ge 2$  we have

$$\sum_{l: \ v_{l} \leqslant 1/2 \log N/\log g} |G_{l}(\alpha)| \leqslant \sum_{l: \ v_{l} \leqslant 1/2 \log N/\log g} g t^{v_{l}} \prod_{u=0}^{v_{l}-1} 1 < g \sum_{j=0}^{+\infty} t^{(\log N)/(2 \log g) - j}$$

$$\leqslant 2g t^{(\log N)/(2 \log g) - j} < 2g (t^{v_{1}+1})^{1/2} < 2g^{2} (t^{v_{1}})^{1/2}$$

$$\leqslant 2g^{2} |\mathscr{W}_{\mathscr{D}}(N)|^{1/2} \qquad (\text{for } \alpha \in \mathbb{R})$$

$$(4.7)$$

since clearly

$$|\mathcal{W}_{\mathcal{Q}}(N)| \geqslant t^{\nu_1}.\tag{4.8}$$

If  $v_l > \frac{1}{2} \log N / \log g$ , then by (2.6),

$$v_l > \frac{1}{2} \frac{\log N}{\log g} > 2 \frac{\log m}{\log g} + 8$$

so that (3.13) holds with  $v_l$  in place of  $\rho$ . Thus using Lemma 2 and 3, by (4.6) and  $1-x \le e^{-x}$  (for  $x \ge 0$ ) for  $l \le s$ ,  $v_l > \frac{1}{2} \log N / \log g$ ,  $1 \le j \le m-1$  we have

$$\left| G_{l} \left( \frac{j}{m} \right) \right| \leq g t^{\nu_{l}} \prod_{u=0}^{\nu_{l}-1} \left( 1 - \frac{1}{(g-1)^{5}} \left\| g^{u} \frac{j}{m} \right\|^{2} \right) \\
\leq g t^{\nu_{l}} \exp \left( -\frac{1}{(g-1)^{5}} \sum_{u=0}^{\nu_{l}-1} \left\| g^{u} \frac{j}{m} \right\|^{2} \right) \\
\leq g t^{\nu_{l}} \exp \left( -\frac{1}{128g^{4}(g-1)^{3}} \frac{\nu_{l}}{\log m} \right) \\
\leq g t^{\nu_{l}} \exp \left( -\frac{1}{256g^{4}(g-1)^{3}} \frac{\log N}{\log m} \right)$$

whence, by (2.1), (2.6) and (4.8),

$$\sum_{\substack{l \leq s \\ \nu_l > 1/2 \log N / \log g}} \left| G_l \left( \frac{j}{m} \right) \right| \leq g \exp \left( -\frac{\log N}{c_{10} \log m} \right) \sum_{j=0}^{+\infty} t^{\nu_1 - j}$$

$$\leq t^{\nu_1} \exp \left( -\frac{\log N}{c_{11} \log m} \right)$$

$$\leq |\mathscr{W}_{\mathscr{D}}(N)| \exp \left( -\frac{\log N}{c_{11} \log m} \right)$$
for  $j \in \{1, 2, ..., m-1\}$  (4.9)

(where  $c_{10}$ ,  $c_{11}$  depend on g and t). Finally, clearly we have

$$|G_{s+1}(\alpha)| = \left| \sum_{n \in \mathscr{A}_{s+1}} e(n\alpha) \right| \leq \sum_{n \in \mathscr{A}_{s+1}} 1 = |\mathscr{A}_{s+1}| \leq 1 \qquad \text{(for } \alpha \in \mathbb{R}\text{)}. \tag{4.10}$$

It follows from (4.5, (4.7), (4.9)) and (4.10) that for j satisfying (4.4) we have

$$\left| G\left(\frac{j}{m}\right) \right| \leqslant 2g^2 \left| \mathcal{W}_{\mathscr{D}}(N) \right|^{1/2} + \left| \mathcal{W}_{\mathscr{D}}(N) \right| \exp\left(-\frac{\log N}{c_{11} \log m}\right) + 1$$

$$= \frac{1}{m} \left| \mathcal{W}_{\mathscr{D}}(N) \right| (2mg^2) \left| \mathcal{W}_{\mathscr{D}}(N) \right|^{-1/2}$$

$$+ m \exp\left(-\frac{\log N}{c_{11} \log_m}\right) + m \left| \mathcal{W}_{\mathscr{D}}(N) \right|^{-1} ) \tag{4.11}$$

By t2 and (4.8), there are positive constants c12=c12(g) and c13=c13(g) such that

$$|\mathcal{W}_{\mathscr{D}}(N)| \geqslant t^{\nu_1} \geqslant 2^{\lceil (\log N)/\log g) \rceil} > c_{12} N^{c_{13}}. \tag{4.12}$$

If c<sup>1</sup> in (2.6) is chosen small enough, then (2.7) follows from (2.6), (4.3), (4.11) and (4.12), and this completes the proof of Theorem 1.

## SECTION 5

Proof of Theorem 2. The proof will be based on the CauchyDavenport lemma and Gallagher's ``larger sieve:''

Lemma 4 ([DAV1], [DAV2]). Let p be a prime number and let A and B sets of distinct modulo p residue classes: A and B # Z<sup>p</sup> . Then

$$|\mathcal{A} + \mathcal{B}| \geqslant \min(|\mathcal{A}| + |\mathcal{B}| - 1, p)$$

(where A+B=[a+b: a # A, b # B]).

If A/Z, m # N then let &(A, m) denote the number of residue classes modulo mthat contain at least one element of A.

Lemma 5 ([GAL]). Let M # R, N # N and let A be a set of integers in the interval [M+1, M+N]. Then for any finite set of primes S we have

$$|\mathcal{A}| \leq \frac{\sum_{p \in S} \log p - \log N}{\sum_{p \in S} (\log p / \nu(\mathcal{A}, p)) - \log p}$$

provided that the denominator is positive.

Write

$$\delta = \frac{\log t}{2\log g} - \frac{1}{k}$$

so that

$$\delta > 0 \tag{5.1}$$

by the definition of k, and set

$$x = \left[\frac{\log N}{k \log g}\right]$$

so that

$$g^x \le N^{1/k} < g^{x+1}. \tag{5.2}$$

Finally, write

$$y = N^{(\log t)/(2k\log g)}.$$
(5.3)

We start out the indirect assumption that there is no p with  $y such that <math>\mathcal{W}_{\mathcal{D}}(N)$  meets every residue class modulo p:

$$v(\mathcal{W}_{\mathcal{D}}(N), p) < p$$
 for all  $y . (5.4)$ 

For j = 1, 2, ..., k, write

$$\mathcal{A}_{i} = \{ (g^{x})^{j-1} n: n \in \mathcal{W}_{\mathcal{D}}(g^{x}-1) \}$$

so that, in view of (5.2),

$$\sum_{j=1}^{k} \mathcal{A}_{j} \subset \mathcal{W}_{\mathcal{D}}(N), \tag{5.5}$$

and clearly,

$$v(\mathcal{A}_j, p) = v(\mathcal{W}_{\mathscr{D}}(g^x - 1), p)$$
(5.6)

for  $j \in \{1, 2, ..., k\}$  and all p > g.

By the Cauchy–Davenport lemma (Lemma 4) it follows from (5.4), (5.5) and (5.6) that

$$\begin{aligned} p &> v(\mathcal{W}_{\mathcal{D}}(N), p) \geqslant v\left(\sum_{j=1}^{k} \mathcal{A}_{j}, p\right) \geqslant \sum_{j=1}^{k} v(\mathcal{A}_{j}, p) - (k-1) \\ &= kv(\mathcal{W}_{\mathcal{D}}(g^{x}-1), p) - (k-1) \end{aligned}$$

whence

$$v(\mathcal{W}_{\mathcal{D}}(g^x - 1), p) < \frac{p}{k} + 1$$
 (for all  $y ).$ 

Thus by using Gallagher's "larger sieve" (Lemma 5) with -1,  $g^x$ ,  $\mathcal{W}_{\mathscr{D}}(g^x-1)$  and  $\{p: pprime, y in place of <math>M, N, \mathscr{A}$  and S, respectively, by the prime number theorem and since

$$\sum_{p \le u} \frac{\log p}{p} = \log u + O(1),$$

in view of (5.2) and (5.3) we obtain for  $N \to +\infty$  that

$$\begin{split} |\mathcal{W}_{\mathscr{D}}(g^{x}-1)| \leqslant & \frac{\sum_{y$$

where, by (5.1), indeed the denominator is positive for large N. By (5.2), it follows that

$$|\mathcal{W}_{\mathcal{D}}(g^x - 1)| = O_{g, t}\left(\frac{(g^x)^{(\log t)/(\log g)}}{\log N}\right) = O_{g, t}\left(\frac{t^x}{\log N}\right) \tag{5.7}$$

On the other hand, clearly we have

$$|\mathcal{W}_{\varnothing}(g^x - 1)| = t^x$$

which contradicts (5.7), and this contradiction completes the proof of the theorem.

#### SECTION 6

*Proof of Theorem* 3. Let g be a (fixed) positive integer large enough in terms of  $\varepsilon$  and let  $k \in \mathbb{N}$ . Write  $N = g^{(g-2)k} - 1$  and  $m = g^k - 1$  so that

$$|\mathcal{W}_{\mathcal{O}}(N)| = 2^{(g-2)k}$$

(with  $\mathcal{D} = \{0, 1\}$ ) whence, for  $k \to +\infty$ ,

$$m = g^k - 1 = (1 + o(1))|\mathcal{W}_{\mathcal{D}}(N)|^{(\log g)/((g-1)(\log 2))}.$$

If  $g > g_0(\varepsilon)$  then, indeed,

$$\frac{\log g}{(g-2)(\log 2)} < \varepsilon$$

so that (2.8) holds for every large k.

To show that  $\mathcal{W}_{\mathcal{D}}(N)$  does not meet every residue class modulo m, observe that every  $n \in \mathcal{W}_{\mathcal{D}}(N)$  is of the form

$$n = \sum_{i=0}^{(g-2)k-1} \varepsilon_i g^i$$

where  $\varepsilon_i = 0$  or 1 for all i. It follows that

$$n = \sum_{l=0}^{g-3} \sum_{j=0}^{k-1} \varepsilon_{lk+j} (g^k)^l g^j \equiv \sum_{j=0}^{k-1} \left( \sum_{l=0}^{g-3} \varepsilon_{lk+j} \right) g^j \pmod{m}.$$

Here the coefficient of  $g^j$  satisfies

$$\sum_{l=0}^{g-3} \varepsilon_{lk+j} \in \{0, 1, ..., g-2\}$$

so that it may assume g-1 incongruent values modulo m. Thus this last sum may assume at most

$$(g-1)^k = (1+o(1)) m^{(\log(g-1))/\log g}$$

incongruent values, so that at most so many residue classes modulo m may meet  $\mathcal{W}_{\mathcal{D}}(N)$  which completes the proof of the theorem.

#### SECTION 7

*Proof of Theorem* 4. First we will prove

Lemma 6. If g, t satisfy (2.1) and  $\mathcal{D} \in \{0, 1, ..., g-1\}$ ,  $|\mathcal{D}| = t$ , then for  $n \in \mathbb{N}$ ,  $m \in \mathbb{N}$ ,

$$m \leqslant N,\tag{7.1}$$

h # Z we have

$$|\{n: n \in \mathcal{W}_{\mathscr{D}}(N), n \equiv h \pmod{m}\}| < 2g |\mathcal{W}_{\mathscr{D}}(N)| m^{-(\log t)/(\log g)}.$$

Proof of Lemma 6. For m # N, define r by r # N

$$g^r \leqslant m < g^{r+1}, \tag{7.2}$$

and for all n # N, define x=x(n) and y=y(n) by n=xg<sup>r</sup> +y, x, y # Z, 0y<g<sup>r</sup> . If x<sup>0</sup> # Z is such that there is at least one n with n # WD(N), xn=x<sup>0</sup> , then clearly

$$\left|\left\{n:n\in\mathcal{W}_{\mathcal{D}}(N),\,x(n)=x_0\right\}\right|\left\{\begin{array}{ll} =|\mathcal{W}_{\mathcal{D}}(g^r-1)|=t^r & \text{ for } x_0<\left\lceil N/g^r\right\rceil\\ \leqslant |\mathcal{W}_{\mathcal{D}}(g^r-1)|=t^r & \text{ for } x_0=\left\lceil N/g^r\right\rceil. \end{array}\right.$$

It follows that

$$|\{x_0: \text{ there is } n \text{ with } n \in \mathcal{W}_{\mathscr{D}}(N), x(n) = x_0\}|t^r \leq |\mathcal{W}_{\mathscr{D}}(N)| + t^r$$

whence, by (7.1) and (7.2),

$$\begin{split} & \left| \left\{ x_0 \text{: there is } n \text{ with } n \in \mathscr{W}_{\mathscr{D}}(N), \, x(n) = x_0 \right\} \right| \\ & \leq \left| \mathscr{W}_{\mathscr{D}}(N) \right| t^{-r} + 1 = \left| \mathscr{W}_{\mathscr{D}}(N) \right| \left( g^r \right)^{-(\log t)/(\log g)} + 1 \\ & < \left| \mathscr{W}_{\mathscr{D}}(N) \right| \left( m/g \right)^{-(\log t)/(\log g)} + 1 < g \left| \mathscr{W}_{\mathscr{D}}(N) \right| \, m^{-(\log t)/(\log g)} + 1 \end{split}$$

By (7.1) and (7.2),

$$m^{-(\log t)/(\log g)} < t^{r+1} \le g |\mathcal{W}_{\mathscr{D}}(m)| \le g |\mathcal{W}_{\mathscr{D}}(N)|$$

so that

$$|\{x_0: \text{ there is } n \text{ with } n \in \mathscr{W}_{\mathscr{D}}(N), x(n) = x_0\}| < 2g |\mathscr{W}_{\mathscr{D}}(N)| m^{-(\log t)/(\log g)}.$$

$$(7.3)$$

By (7.2), for all x<sup>0</sup> # Z clearly we have

$$|\{n: n \in \mathcal{W}_{\mathscr{D}}(N), x(n) = x_0, n \equiv h(\text{mod } m)\}| \leq 1.$$

$$(7.4)$$

It follows from (7.3) and (7.4) that

$$\begin{aligned} & | \left\{ n : n \in \mathcal{W}_{\mathscr{D}}(N), \, n \equiv h(\bmod m) \right\} | \\ & = \sum_{x_0} | \left\{ n : n \in \mathcal{W}_{\mathscr{D}}(N), \, x(n) = x_0, \, n \equiv h(\bmod m) \right\} | \\ & \leq \sum_{x_0} 1 < 2g \, | \mathcal{W}_{\mathscr{D}}(N) | \, m^{-(\log t)/(\log g)} \end{aligned}$$

(where in <sup>x</sup><sup>0</sup> , x<sup>0</sup> runs over the integers such that there is n with n # WD(N), x(n)=x0), which completes the proof of Lemma 6.

In order to prove (2.10), observe that clearly we have

$$T_{z}(N) = \sum_{n \in \mathscr{W}_{\mathscr{D}}(N)} \sum_{\substack{d^{z} \mid n \\ (d, (g-1)g) = 1}} \mu(d) = \sum_{\substack{(d, (g-1)g) = 1}} \mu(d) \mid \{n: n \in \mathscr{W}_{\mathscr{D}}(N), d^{z} \mid n\} \mid$$

$$= \sum_{1} + \sum_{2} + \sum_{3}$$

$$(7.5)$$

with

$$\begin{split} \sum_{1} &= \sum_{\substack{d < \exp(c_{1}(\log N)^{1/2}/z) \\ (d, (g-1)g) = 1}} \mu(d) \frac{\mathscr{W}_{\mathscr{D}}(N)|}{d^{z}}, \\ \sum_{2} &= \sum_{\substack{d < \exp(c_{1}(\log N)^{1/2}/z) \\ (d, (g-1)g) = 1}} \mu(d) \left( \left| \left\{ n : n \in \mathscr{W}_{\mathscr{D}}(N), d^{z} \right| n \right\} \right| - \frac{\left| \mathscr{W}_{\mathscr{D}}(N) \right|}{d^{z}} \right) \end{split}$$

and

$$\sum_{3} = \sum_{\substack{d \ge \exp(c_1(\log N)^{1/2}/z) \\ (d, (g-1)g)=1}} \mu(d) |\{n: n \in \mathcal{W}_{\mathcal{D}}(N), d^z | n\}|.$$

Clearly we have

$$\begin{split} \sum_{1} &= |\mathscr{W}_{\mathscr{D}}(N)| \left( \sum_{(d, (g-1)g)=1} \frac{\mu(d)}{d^{z}} + O\left( \sum_{d \geq \exp(c_{1}(\log N)^{1/2}/z)} \frac{1}{d^{z}} \right) \right) \\ &= \left( \left( \zeta(z) \prod_{p \mid (g-1)g} \left( 1 - \frac{1}{p^{z}} \right) \right)^{-1} \right. \\ &+ O_{z} \left( \exp\left( -c_{1} \left( 1 - \frac{1}{z} \right) (\log N)^{1/2} \right) \right) \right) |\mathscr{W}_{\mathscr{D}}(N)| \end{split}$$
(7.6)

Moreover, it follows from Theorem 1 that

$$\begin{split} \sum_{2} &= O\left( |\mathscr{W}_{\mathscr{D}}(N)| \sum_{d < \exp(c_{1}(\log N)^{1/2}/z)} d^{-z} \exp(-c_{14}(\log N)^{1/2}) \right) \\ &= O_{z}(|\mathscr{W}_{\mathscr{D}}(N)| \exp(-c_{15}(\log N)^{1/2})). \end{split}$$
 (7.7)

Finally, in view of (2.9), by Lemma 6 we have

$$\sum_{3} \leq \sum_{\exp(c_{1}(\log N)^{1/2}/z) \leq d} 2g |\mathcal{W}_{\mathscr{D}}(N)| d^{-z(\log t)/(\log g)}$$

$$= O_{g, t, z} \left( |\mathcal{W}_{\mathscr{D}}(N)| \exp\left(c_{1}(\log N)^{1/2} \left(\frac{1}{z} - \frac{\log t}{\log g}\right)\right)\right), \tag{7.8}$$

(2.10) follows from (7.5), (7.6), (7.7) and (7.8), and this completes the proof of Theorem 4.

#### **SECTION 8**

*Proof of Theorem* 5. The proof will be based on the following prime power moduli version of the large sieve (see, e.g., [SAR]):

LEMMA 7. If  $K \in \mathbb{Z}$ ,  $M \in \mathbb{N}$ ,  $\mathscr{A} \subset \{K+1, K+2, ..., K+M\}$ ,  $z \in \mathbb{N}$  and  $v \in \mathbb{R}$ , then, writing

$$Z = |\mathcal{A}|$$
 and  $Z(q, h) = |\{a: a \in \mathcal{A}, a \equiv h \pmod{q}\}|$ ,

we have

$$\sum_{p \le v} p^z \sum_{h=0}^{p^z - 1} \left( Z(p^z, h) - \frac{Z}{p^z} \right)^2 \le (v^{2z} + M) Z.$$

Indeed, this is a straightforward consequence of the analytic form of the large sieve.

We will prove Theorem 3 by contradiction. Write

$$y = c_{16}(N^{(\log t)/(2\log g)}/\log N)^{1/(2z-1)},$$

and assume that

$$y ,  $n \in \mathcal{W}_{\mathscr{D}}(N)$  imply  $p^z \nmid n$ ; (8.1)$$

it suffices to show that if  $c_{16}$  is small enough in terms of g, t and z, then this assumption leads to a contradiction.

Define the integer k by

$$g^{2k} \leqslant N < g^{2k+2} \tag{8.2}$$

so that  $k = [\log N/2 \log g]$ . Then clearly  $u, v \in \mathcal{W}_{\mathscr{D}}(g^k - 1)$  implies that  $u + g^k v \in \mathcal{W}_{\mathscr{D}}(N)$ . Assume that p is a prime greater than g, and  $\mathcal{W}_{\mathscr{D}}(g^k - 1)$  meets more than  $p^z/2$  residue classes modulo  $p^z$ . Then by p > g, the set

 $\{-g^k v: v \in \mathcal{W}_{\mathscr{D}}(g^k-1)\}$  meets the same number of residue classes module  $p^z$ . Thus by the pigeon hole principle, there are  $u, v \in \mathcal{W}_{\mathscr{D}}(g^k-1)$  with

$$u \equiv -g^k v \qquad (\bmod \, p^z)$$

so that  $p^z | (u + g^k v) \in \mathcal{W}_{\mathscr{D}}(N)$ . Thus by our indirect assumption (8.1),

$$|\{h: 0 \le h < p^z, \text{ there is } n \in \mathcal{W}_{\mathscr{D}}(g^k - 1) \text{ with }$$

$$n \equiv h(\text{mod } p^z)\} \mid \leq \frac{p^z}{2} \quad \text{for all} \quad y (8.3)$$

(note that p > y implies p > g).

Now we apply Lemma 7 with -1,  $g^k$ ,  $\mathscr{W}_{\mathscr{D}}(g^k-1)$  and 2y in place of K, M,  $\mathscr{A}$  and v, respectively. By (8.2) we obtain

$$\sum_{p \leqslant 2y} p^z \sum_{h=0}^{p^z - 1} \left( Z(p^z, h) - \frac{Z}{p^z} \right)^2 \leqslant ((2y)^{2z} + g^k) Z \leqslant ((2y)^{2z} + N^{1/2}) Z. \tag{8.4}$$

On the other hand, by (8.3) and the prime number theorem for large N we have

$$\sum_{p \leq 2y} p^{z} \sum_{h=0}^{p^{z}-1} \left( Z(p^{z}, h) - \frac{Z}{p^{z}} \right)^{2}$$

$$\leq \sum_{y 
$$= Z^{2} \sum_{y 
$$\geq Z^{2} \sum_{y \frac{1}{3} Z^{2} \sum_{y 
$$= \frac{1}{3} Z^{2} (1 + o(1)) \frac{y}{\log y} > \frac{1}{4} Z^{2} \frac{y}{\log y}.$$
(8.5)$$$$$$

It follows from (8 4) and (8.5) that

$$Z < 4 \frac{\log y}{y} ((2y)^{2z} + N^{1/2}) < 4 \frac{\log N}{y} ((2y)^{2z} + N^{1/2}).$$
 (8.6)

On the other hand, by (8.2) clearly we have

$$Z = |\mathcal{W}_{\mathcal{D}}(g^k - 1)| = t^k = (g^{2k})^{(\log t)/(2\log g)} > g^{-2}N^{(\log t)/(2\log g)}.$$
(8.7)

It follows from (8.6) and (8.7) that

$$N^{(\log t)/(2\log g)} < 4g^2 \frac{\log N}{y} ((y)^{2z} + N^{1/2}).$$

However, in view of (2.11), an easy computation shows that if c<sup>16</sup> in the definition of y is small enough then this inequality cannot hold, and this completes the proof of the theorem.

## REFERENCES

- [COQ1] J. Coquet, On the uniform distribution modulo one of some subsequences of polynomial sequences, J. Number Theory 10 (1978), 291296.
- [COQ2] J. Coquet, On the uniform distribution modulo one of some subsequences of polynomial sequences II, J. Number Theory 12 (1980), 244250.
- [COQ3] J. Coquet, Graphes connexes, repre sentation des entiers et e quire partition, J. Number Theory 16 (1983), 363375.
- [DAV1] H. Davenport, On the addition of residue classes, J. London Math. Soc. 10 (1935), 3032.
- [DAV2] H. Davenport, A historical note, J. London Math. Soc. 22 (1947), 100101.
- [FIN] M. N. J. Fine, The distribution of the sum of digits (mod p), Bull. Amer. Math. Soc. 71 (1965), 26512652.
- [FK] M. Filaseta and S. Konyagin, Squarefree values of polynomials whose coefficients are 0 and 1, Acta Arith. 74 (1996), 191205.
- [GAL] P. X. Gallagher, A larger sieve, Acta Arith. 18 (1971), 7781.
- [GEL] A. O. Gelfond, Sur les nombres qui ont des proprie te s additives et multiplicatives donne es, Acta Arithmetica 13 (1968), 259265.
- [MAU] C. Mauduit, Automates finis et ensembles normaux, Ann. Inst. Fourier 36 (1986), 125.
- [MS1] C. Mauduit and A. Sa rko zy, On the arithmetic structure of sets characterized by sum of digits properties, J. Number Theory 61 (1996), 2538.
- [MS2] C. Mauduit and A. Sa rko zy, On the arithmetic structure of the integers whose sum of digits is fixed, Acta Arithmetica 81 (1997), 145173.
- [SAR] A. Sa rko zy, A note on the arithmetic form of the large sieve, Studia Sci. Math. Hung. 27 (1992), 8395.