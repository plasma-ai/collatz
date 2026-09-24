# Are the Collatz and abc conjectures related?

#### Olivier Rozier

#### Abstract

The Collatz and abc conjectures, both well known and thoroughly studied, appear to be largely unrelated at first sight. We show that assuming the abc conjecture true is helpful to improve the lower bound of integers initiating a particular type of Collatz sequences, namely finite sequences of a given length where all terms but one are odd with the usual "shortcut" form. To obtain sharper bounds in this context, we are led to consider a small subset of the abc-hits. Then, it turns out that Collatz iterations as well as Wieferich primes may be used to find large triples in this subset.

### 1 Introduction

The Collatz conjecture deals with positive integer sequences arising when repeatedly applying the function

$$T(n) = \begin{cases} \frac{3n+1}{2}, & \text{if n is odd,} \\ \frac{n}{2}, & \text{otherwise.} \end{cases}$$
 (1)

Originally, Lothar Collatz introduced those sequences with the transformation  $n \mapsto 3n+1$  for odd n, without dividing by 2 in the same step [9]. We say that T has a shortcut, since the number of steps is smaller for the same final result. It is expected that whatever the first term of the sequence, it always ends up reaching the trivial cycle (1,2). The latter assumption, called Collatz conjecture, is very popular under various names like the 3x+1 or Syracuse problem, even outside the mathematical community.

On the other hand, the *abc* conjecture of J. Oesterlé and D. Masser is considered as particularly important for its numerous implications in number theory [13, 21]. It poses a limitation on the presence of high powers of primes in Diophantine equations over three terms. There are various ways, more or less equivalent, to formulate this conjecture, which can be stated as follows:

**Conjecture 1.1.** (abc conjecture) For every  $\varepsilon > 0$ , there exist only finitely many triples (a, b, c) of coprime positive integers satisfying a + b = c and such that

$$c > \operatorname{rad}(abc)^{1+\varepsilon}$$
 (2)

where rad(abc) denotes the radical of abc, that is the product of its distinct prime factors.

The purpose of the present article is to highlight a possible relationship between the abc and Collatz conjectures. Apparently, no direct relationship is mentioned in the literature, despite a previous attempt[1](#page-1-0) by M. Kaneda briefly related at the end of [\[8\]](#page-15-0). Let us recall that the abc conjecture originates in the theory of elliptic curves, an active field of research in number theory far from the Collatz conjecture [\[13\]](#page-16-1).

Both conjectures are nevertheless connected to linear forms in logarithms and, thus, to Baker theorem [\[2\]](#page-15-1). This number theoretic result is central when studying the existence of non-trivial Collatz cycles [\[18,](#page-16-3) [19\]](#page-16-4) and has a clear relationship with numerous Diophantine equations linked to the abc conjecture, e.g., Fermat last theorem [\[7,](#page-15-2) [13,](#page-16-1) [21\]](#page-16-2). Let us also point out that the set of Wieferich primes (namely, primes p such that 2p−1−1 is a multiple of p 2 ) is another example of a topic that is somehow connected to both conjectures. On the one hand, the existence of infinitely many non-Wieferich primes, a question which is still open despite numerical evidence, is implied by the abc conjecture [\[17\]](#page-16-5). On the other hand, the set of Wieferich numbers, a natural extension of the aforementioned set of primes, is at the heart of a partial solution to several variants of the Collatz conjecture [\[6\]](#page-15-3). Specifically, the existence of sequences not leading to 1 is established in the so-called "qx+1" variants for q a Wieferich number, whereas the existence of sequences that diverge to infinity remains elusive for every odd q > 3.

We start our study with a lower bound hypothesis (LBH) regarding the first term of Collatz sequences of finite length having a given number of odd and even terms. If proved true, such a statement is strong enough to settle the Collatz conjecture (Lemma 3.1 in [\[16\]](#page-16-6)). Therefore, any progress regarding its validity might be of interest.

<span id="page-1-2"></span>Hypothesis 1.2. (Lower Bound Hypothesis - LBH) There is a real constant C ≥ 0 such that for all positive integers j and n not both equal to 1, we have

<span id="page-1-1"></span>
$$n \ge j^{-C} 2^{\left(1 - H\left(\frac{q}{j}\right)\right)j} \tag{3}$$

where q is the number of odd integers in the vector n, T(n), . . . , Tj−<sup>1</sup> (n) of the first j iterates starting from n, and H is the binary entropy function H(x) = −x log<sup>2</sup> (x) − (1 − x) log<sup>2</sup> (1 − x) for 0 < x < 1, with H(0) = H(1) = 0.

In other words, it is stated that integers n whose parity vector

$$(n \mod 2, \dots, T^{j-1}(n) \mod 2)$$

has low binary entropy are unlikely to be found below a certain lower bound. This conjecture is known to hold true when 2q ≤ j and when q = j.

<span id="page-1-0"></span><sup>1</sup> In fact, Kaneda tried to apply the n-conjecture, which is a generalization of abc with n terms, first introduced in [\[3\]](#page-15-4).

Like the abc conjecture, LBH is derived from heuristic considerations and supported by empirical data. In fact, both are linked to a particular representation of positive integers, their prime factorization for abc and their parity sequence for LBH [\[15\]](#page-16-7). Those representations may be viewed as a kind of information whose entropy is measurable and can be translated into probabilistic terms, then enabling accurate predictions.

First, we show in Section [2](#page-2-0) that the abc conjecture implies a lower bound reasonably close to [\(3\)](#page-1-1) in the particular case of sequences where all terms but one are odd (q = j −1). Then, in Section [3,](#page-6-0) we take a closer look at the abc conjecture and study the set H<sup>µ</sup> of triples (a, b, c) of coprime positive integers such that a + b = c and log c > µ(abc) where

$$\mu(p_1^{n_1} \dots p_k^{n_k}) = \log(p_1 \dots p_k) + \log(n_1 \dots n_k)$$

for distinct primes p1, . . . , p<sup>k</sup> and positive integers n1, . . . , nk. It turns out that H<sup>µ</sup> is a very sparse subset of the abc-hits. In Section [4,](#page-9-0) we prove that the lower bound [\(3\)](#page-1-1) holds with C = 1 for the same Collatz sequences as in §[2,](#page-2-0) unless maybe if we encounter an element of Hµ. Finally, in Section [5,](#page-12-0) we show that the question of whether H<sup>µ</sup> is infinite has a close connection with the number of Wieferich primes.

# <span id="page-2-0"></span>2 A particular type of Collatz sequences

For any integer j ≥ 2, let us consider Collatz sequences of length j for which all terms but one are odd. Let N (j) denote the set of positive integers n lower than 2<sup>j</sup> initiating such sequences, i.e., for which there is exactly one even term among n, T(n), . . . , T j−1 (n). The set N (j) contains exactly j elements. This is a simple consequence of the one-toone correspondence, discovered by C. J. Everett [\[5\]](#page-15-5) and by R. Terras [\[20\]](#page-16-8), between the congruence classes modulo 2<sup>j</sup> and the set of parity vectors of length j. E.g., one has

$$\mathcal{N}(10) = \{159, 239, 447, 511, 639, 681, 767, 795, 871, 1022\}.$$

We have shown in Lemma 6.1 of [\[16\]](#page-16-6) that

<span id="page-2-2"></span>
$$n \ge 2^{j/(1+\rho)} - 2$$
 for any  $n \in \mathcal{N}(j)$  (4)

with ρ = log<sup>2</sup> 3 = 1.585 . . .. Unfortunately, this result is far from the desired lower bound given by LBH in the particular case q = j − 1, which asserts that

<span id="page-2-1"></span>
$$n \ge j^{-C} 2^{\left(1 - H\left(1 - \frac{1}{j}\right)\right)j}$$
 for any  $n \in \mathcal{N}(j)$  (5)

where the right-hand side grows asymptotically as j <sup>−</sup>(C+1) 2 <sup>j</sup> up to a multiplicative constant.

Although LBH remains unsettled for this particular case, it can be helpful to specify which lower bound we should expect to hold. Yet, it is unclear which value of C should be considered. Figure 1 shows that, for each  $2 \le j \le 3 \cdot 10^4$ , the inequality (5) is satisfied with C=1 whereas it is increasingly falsified when C decreases below 0.9, suggesting that it is sharp with  $C\approx 1$ .

<span id="page-3-0"></span>Figure 1: Log plot of the number of misses of Hypothesis 1.2 (LBH) with respect to the constant C arbitrarily fixed between 0 and 1, in the particular case of Collatz sequences of length j having exactly one even term (q = j - 1) for j up to 1000, 3000, 10000 and 30000.

If we assume the abc conjecture true, we obtain a lower bound which is much better than (4) and comes close to (5).

<span id="page-3-2"></span>**Theorem 2.1.** Assume that the abc conjecture is true. Then, for every  $\varepsilon > 0$ , there exists a constant  $K(\varepsilon) > 0$  such that

<span id="page-3-3"></span>
$$n \ge K(\varepsilon) \ 2^{(1-\varepsilon)j} \quad \text{for all } j \ge 2 \text{ and } n \in \mathcal{N}(j).$$
 (6)

Let us recall that the elements of  $\mathcal{N}(j)$  are easy to compute by using, for each  $0 \le k \le j-1$ , the congruence

<span id="page-3-1"></span>
$$n \equiv -1 - \left(\frac{2}{3}\right)^k \pmod{2^j} \tag{7}$$

given in [15, p4], where n is the element of  $\mathcal{N}(j)$  such that  $T^k(n)$  is even. Indeed, we have the congruences implied by (7)

• 
$$T^i(n) \equiv -1 - \left(\frac{2}{3}\right)^{k-i} \pmod{2^{j-i}}$$
 for any  $0 \le i \le k$ ,

• T i (n) ≡ −1 (mod 2j−<sup>i</sup> ) as long as k < i < j,

so that all iterates T i (n), i < j, are odd except when i = k.

It is not difficult to see that Theorem [2.1](#page-3-2) follows directly from the next lemma.

<span id="page-4-0"></span>Lemma 2.2. Assume that the abc conjecture is true. Then, for every ε > 0 and every integer j sufficiently large (i.e., for any j ≥ j<sup>ε</sup> with j<sup>ε</sup> depending only on ε), we have the lower bound

$$n \ge \frac{1}{6} 2^{(1-\rho \varepsilon)j} - 1$$
 for any  $n \in \mathcal{N}(j)$  (8)

with ρ = log<sup>2</sup> 3.

Proof. Let j ≥ 2 and let n ∈ N (j) for which T k (n) is even with 0 ≤ k ≤ j −1. Multiplying [\(7\)](#page-3-1) by 3<sup>k</sup> , we obtain

$$2^k + 3^k(n+1) = 2^j B$$

with B a positive integer. It turns out than n + 1 is divisible by 2<sup>k</sup> . Thus, we can write n + 1 = 2kA, which leads us to the equation

$$1 + 3^k A = 2^{j-k} B$$

with 3kA and 2j−kB relatively prime. Then, we apply the abc conjecture, assumed to be true, to the above triple for an arbitrary ε > 0. This gives the lower bound

$$2^{j-k}B \le \operatorname{rad}\left(2^{j-k} \, 3^k \, AB\right)^{1+\varepsilon},$$

except maybe for finitely many cases that can be ruled out if we assume j sufficiently large, that is j ≥ j<sup>ε</sup> for a suitable jε. Since rad 2 <sup>j</sup>−<sup>k</sup> 3 <sup>k</sup> AB ≤ rad(6AB) ≤ 6AB, we get

$$2^{j-k} \le (6A)^{1+\varepsilon} B^{\varepsilon}$$

or, by taking the logarithm in base 2,

$$j - k \le (1 + \varepsilon) \log_2(6A) + \varepsilon \log_2 B$$
,

so that

$$\log_2 6(n+1) = k + \log_2(6A) \ge k + \frac{j - k - \varepsilon \log_2 B}{1 + \varepsilon}.$$

Note that n ≤ 2 <sup>j</sup> − 2, as 2<sup>j</sup> and 2<sup>j</sup> − 1 are not in N (j). Hence,

$$B = \frac{3^k}{2^j}(n+1) + 2^{k-j} \le \frac{3^k}{2^j} (2^j - 1) + 2^{k-j}$$
$$= 3^k - \frac{3^k - 2^k}{2^j}$$
$$\le 3^k.$$

Putting together all inequalities yields

$$\begin{split} \log_2 6(n+1) & \geq k + \frac{j-k-\varepsilon \rho k}{1+\varepsilon} \\ & = \frac{j-\varepsilon (\rho-1)k}{1+\varepsilon} \\ & > \left(\frac{1-\varepsilon (\rho-1)}{1+\varepsilon}\right) j \\ & > (1-\varepsilon \rho)j. \end{split}$$

Proof of Theorem [2.1.](#page-3-2) Let us fix ε > 0. We can further assume that ε < 1, otherwise [\(6\)](#page-3-3) is trivially satisfied for K(ε) = 1. In Lemma [2.2,](#page-4-0) one may substitute <sup>ε</sup> ρ for ε and we obtain that, for some j<sup>0</sup> depending on ε,

$$n \ge \frac{1}{6} 2^{(1-\varepsilon)j} - 1$$
 for any  $j \ge j_0$  and  $n \in \mathcal{N}(j)$ .

Now, we choose an integer j<sup>1</sup> ≥ 3 such that

$$2^{-(1-\varepsilon)j_1} \le \frac{1}{6} - K_1$$
 for some  $0 < K_1 < \frac{1}{6}$ .

If we set j<sup>2</sup> = max(j0, j1), then we have

$$n \ge K_1 \ 2^{(1-\varepsilon)j}$$
 for any  $j \ge j_2$  and  $n \in \mathcal{N}(j)$ .

Next, choose a constant K<sup>2</sup> > 0 such that

$$n \ge K_2 \ 2^{(1-\varepsilon)j}$$
 for any  $1 < j < j_2$  and  $n \in \mathcal{N}(j)$ .

This is always possible due to the finiteness of N (j). A suboptimal choice might be K<sup>2</sup> = 2 −(1−ε)j<sup>2</sup> , which is sufficient for the intended purpose although it could be substantially improved by using [\(4\)](#page-2-2). Finally, we obtain the lower bound [\(6\)](#page-3-3) for the suitable constant K(ε) = min(K1, K2).

One may object that the lower bound [\(6\)](#page-3-3) derived from the abc conjecture is still weaker than the lower bound [\(5\)](#page-2-1) derived from LBH. To help resolve this discrepancy, we propose in the next section to dive deeper into the abc conjecture and refine the notion of abc-hit.

# <span id="page-6-0"></span>3 A rare type of abc-hits

There exist infinitely many triples (a, b, c) of coprime positive integers such that a + b = c and c > rad(abc), which are called abc-hits or abc triples. To quantify how much rad(abc) differs from c, one generally refers to the notion of quality defined by

$$q(a, b, c) = \frac{\log c}{\log \operatorname{rad}(abc)},$$

which is a real number greater than 1 for any abc-hit, hereafter noted q. The abc conjecture asserts that, for every ε > 0, there exist only finitely many abc-hits with q > 1 + ε. For instance, the abc-hits of quality q > 1.4, assumed to be finite in number, are often called "good" abc triples. Their list is maintained on [\[1\]](#page-15-6) and contains 241 good abc triples so far. Several algorithms have been proposed to search for triples of high quality, e.g., by using the continuous fraction expansion of algebraic numbers [\[3,](#page-15-4) [12\]](#page-16-9).

Somehow, the quality q is not a metric well-suited to treat equations of the form

$$1 + 3^k A = 2^l B,$$

which are at the heart of the proof of Theorem [2.1.](#page-3-2) Indeed, the quality takes into account the size of the radicals, but the size of the exponents is poorly constrained.

We suggest replacing the radical by a different function where the size of the exponents also comes into play. Thus, let us introduce the function µ : Z≥<sup>1</sup> → R≥<sup>0</sup> uniquely defined by two properties:

- (i) µ(p n ) = log p + log n, for prime p and positive integer n;
- (ii) µ(mn) = µ(m) + µ(n), for coprime positive integers m, n.

It follows from (ii) that µ(1) = 0. An equivalent definition of µ is

$$\mu(n) = \log \operatorname{rad}(n) + \log \prod_{p|n} \nu_p(n) \tag{9}$$

where the product runs over all prime divisors of n and where ν<sup>p</sup> stands for the p-adic valuation.

The function µ is a crude measure of the number of digits (i.e., the amount of information) that are necessary to write the prime factorization of a positive integer, independently of the base of a given numeral system. One may apply a multiplicative constant to adjust this measure to a particular base. Recall that the amount of information of the leading digit should be weighted non-uniformly, according to Benford's law. To this respect, the measure µ is consistent with Benford's law. Furthermore, it satisfies the inequalities

<span id="page-6-1"></span>
$$\log \operatorname{rad}(n) \le \mu(n) \le \log n,\tag{10}$$

and

<span id="page-7-0"></span>
$$\max(\mu(m), \mu(n)) \le \mu(mn) \le \mu(m) + \mu(n) \tag{11}$$

for all positive integers m, n. The properties (10) and (11) result from the well-known inequalities  $a + b \le ab \le a^b$  for  $a, b \ge 2$ . If n is square-free, a double equality holds in (10). One may interpret these properties in terms of the data compression that occurs occasionally when performing the prime factorization of integers. This compression is lossless and reversible, whereas taking the radical is not.

By analogy with the *abc*-hits, we define the set

$$\mathcal{H}_{\mu} = \{(a, b, c) \in \mathbb{Z}^3_{>1} : a + b = c, \gcd(a, b) = 1 \text{ and } \log c > \mu(abc)\}$$

and call  $\mu$ -hits the elements of  $\mathcal{H}_{\mu}$ . As a result of the first inequality in (10), the set  $\mathcal{H}_{\mu}$  is trivially a subset of the *abc*-hits. It is also not empty as it contains the triple  $(1, 239^2, 2 \cdot 13^4)$ , which is the only  $\mu$ -hit below one million.

To estimate the size of  $\mathcal{H}_{\mu}$ , we analysed the exhaustive list of all the *abc*-hits below  $10^{18}$  from the project ABC@home [1]. Among these  $14\,482\,065$  triples, we found only  $464~\mu$ -hits<sup>2</sup>, of which 56 are also good *abc* triples. Additionally, we found 175  $\mu$ -hits among about 9 million *abc*-hits with c between  $10^{18}$  and  $2^{63} \approx 9.22 \cdot 10^{18}$  also identified by ABC@home.

In view of Figure 2, it appears that  $\mathcal{H}_{\mu}$  contains an increasingly small proportion of the abc-hits as their size increases, and only a fraction of the good abc triples. Empirically, the number of  $\mu$ -hits below x tends to follow a power law of the form  $(x/x_0)^{\alpha}$  with  $\alpha \approx \frac{2}{11}$  and  $x_0 \approx 10^3$ , unlike the good abc triples whose number is expected to be upper bounded according to the abc conjecture.

| a       | b                      | c                | digits | q      | g     |
|---------|------------------------|------------------|--------|--------|-------|
| 1       | $239^{2}$              | $2 \cdot 13^4$   | 5      | 1.2540 | 0.139 |
| 2       | $3^{10}\cdot 109$      | $23^{5}$         | 7      | 1.6299 | 2.147 |
| 11      | $7^3 \cdot 167^2$      | $2 \cdot 3^{14}$ | 7      | 1.4283 | 0.389 |
| 1       | $3\cdot 5^5\cdot 47^2$ | $2^{18}\cdot 79$ | 8      | 1.4497 | 0.032 |
| $2^{2}$ | $3^{15} \cdot 5$       | $17^4 \cdot 859$ | 8      | 1.3925 | 0.311 |

<span id="page-7-2"></span>Table 1: List of the five smallest  $\mu$ -hits (a,b,c), number of digits of c, quality q and gain g.

Table 1 gives the list of the five smallest  $\mu$ -hits, where the second one is the *abc*-hit with the highest known quality discovered by E. Reyssat [1, 3]. Much like the quality for

<span id="page-7-1"></span>The list of μ-hits below 10<sup>18</sup> is available at https://www.ipgp.fr/~rozier/abc/mu\_hits\_1018.txt.

<span id="page-8-0"></span>Figure 2: Log-log plot of the number N of µ-hits (blue), abc-hits (red) and good abc triples (green) below x. The dashed line corresponds to the power law N = (x/x0) <sup>α</sup> with α = 2/11 and x<sup>0</sup> = 1 000.

abc-hits, it may be relevant to define a specific metric for µ-hits. We propose to use

$$g(a, b, c) = \log c - \mu(abc)$$

which measures the gain of, say, "digital information" when expressing the prime factorization of abc relatively to the standard writing of c. It is interesting to observe that about 75% of the µ-hits below 10<sup>18</sup> have a gain g < 1. The largest gain in this range is

$$g(19 \cdot 1307, 7 \cdot 29^2 \cdot 31^8, 2^8 \cdot 3^{22} \cdot 5^4) \approx 4.55$$

from a triple originally discovered by J. Browkin and J. Brzezi´nski [\[3\]](#page-15-4), ranked third by quality in [\[1\]](#page-15-6). Moreover, when considering the list of 241 good abc triples from [\[1\]](#page-15-6), we find only 128 positive gains of which the largest is

$$g(2^2 \cdot 11, 3^2 \cdot 13^{10} \cdot 17 \cdot 151 \cdot 4423, 5^9 \cdot 139^6) \approx 6.87$$

from a triple ranked 15 by quality and discovered by A. Nitaj [\[12\]](#page-16-9).

First, one may ask if there exists a formula or an algorithm that gives infinitely many µ-hits, as is the case for abc-hits. Indeed, we know formulas like

<span id="page-8-1"></span>
$$(1, n^{2^k} - 1, n^{2^k})$$
 where  $n < 2^{k+1}$  is odd, (12)

given in [\[10\]](#page-16-10) with n = 3 and for which every triple is a abc-hit. According to our computations, those formulas rarely generate µ-hits. In other words, the gain of the resulting triples is most often negative, but not by far in the case of [\(12\)](#page-8-1) because n 2 k −1 is divisible by 2k+2. In fact, there seems to be no µ-hit of this form for n < 239. However, when setting n = 239, we obtain a sequence of thirteen µ-hits for k = 2, . . . , 14 due to the divisibility of n 2 k − 1 by 2k+4 and by n <sup>2</sup> + 1 = 2 · 13<sup>4</sup> which turns out to be the smallest µ-hit, as shown in Table [1.](#page-7-2) The gain g is hard to compute with certainty for k ≥ 7, but is fairly easy to estimate, assuming that no power of a large prime appears when factorizing the second term of the triple. Hence, for k ≥ 2, we predict that the gain is close to the lower bound

$$\log\left(\frac{2\cdot13^3}{239}\right) - \log(k+4)$$

which is steadily decreasing and becomes negative for k ≥ 15. It yields that there exist very large µ-hits with as much as 38 968 digits when setting k = 14.

Next, we investigated this issue with other methods (e.g., the transfer method [\[11\]](#page-16-11)) known to generate infinite sequences of abc-hits. But we found very little µ-hits by using these methods.

As a result of the above observations, one must keep in mind that µ-hits are far more difficult to generate than abc-hits.

# <span id="page-9-0"></span>4 From Collatz sequences to µ-hits

In this section, we show how the notion of µ-hit arises in the context of Collatz sequences. According to the following result, indeed, a lower bound stronger and more accurate than that of Theorem [2.1](#page-3-2) should hold true unless maybe if a µ-hit of a given form is encountered.

<span id="page-9-1"></span>Theorem 4.1. Let T denote the Collatz function and let j ≥ 2 be an integer. If n is a positive integer such that the sequence n, T(n), . . ., T j−1 (n) contains exactly one even term T k (n) with k < j, at least one of the following holds true:

1. We have the lower bound

<span id="page-9-2"></span>
$$n > \frac{2^{j+1}}{3j^2} - 1. (13)$$

2. There is a µ-hit of the form (1, b, b + 1) with b = T k (n) + 1.

Proof. We may assume that n is an element of N (j) as defined in §[2,](#page-2-0) otherwise we have n ≥ 2 <sup>j</sup> and statement 1 is satisfied. Let k be the smallest integer for which T k (n) is even.

The case k = 0 gives n = 2<sup>j</sup> − 2 by using [\(7\)](#page-3-1) and, again, statement 1 is satisfied. Hereafter, we assume that 1 ≤ k ≤ j − 1.

We follow the proof of Lemma [2.2](#page-4-0) which leads to an equation of the form

$$1 + 3^k A = 2^{j-k} B$$

with n = 2kA − 1 and A, B positive integers. The first k iterates are T i (n) = 3i2 <sup>k</sup>−iA − 1 for i ≤ k, so that

$$T^k(n) = 3^k A - 1.$$

Setting b = T k (n) + 1, we ask whether the triple (1, b, b + 1) is in Hµ. If it is in Hµ, we are led to statement 2. Otherwise, we have the inequality

$$\log(b+1) \le \mu (b(b+1)) = \mu(b) + \mu(b+1) = \mu \left(3^{k}A\right) + \mu \left(2^{j-k}B\right) \le \mu \left(3^{k}\right) + \mu \left(2^{j-k}\right) + \mu(A) + \mu(B),$$
 by using (11),   
 = \log 3 + \log k + \log 2 + \log (j - k) + \mu(A) + \mu(B)   
 \leq \log 6 + \log (k(j - k)) + \log A + \log B, by using (10).

It yields that

$$\log A \ge \log(b+1) - \log B - \log(k(j-k)) - \log 6$$

$$= \log(2^{j-k}B) - \log B - \log(k(j-k)) - \log 6$$

$$= (j-k)\log 2 - \log(k(j-k)) - \log 6,$$

so that

$$n = 2^k A - 1 \ge \frac{2^j}{6k(j-k)} - 1.$$

To conclude that statement 1 holds true, observe that k(j − k) ≤ j 2 2 .

Let us point out that Theorem [4.1](#page-9-1) is of interest for two reasons. On the one hand, the effective bound [\(13\)](#page-9-2) in statement 1 fully agrees with the expected bound [\(5\)](#page-2-1) derived from Hypothesis [1.2](#page-1-2) (LBH) when setting C = 1. One may further verify that [\(13\)](#page-9-2) is slightly stronger than [\(5\)](#page-2-1) for C = 1. On the other hand, Theorem [4.1](#page-9-1) also provides a method based on the Collatz function for finding large µ-hits.

In Theorem [4.1,](#page-9-1) statement 2 seems unlikely to occur, except maybe on rare occasions in view of the low density expectations regarding Hµ, so that statement 1 should hold true in most cases. This prediction is straightforward to verify for Collatz sequences of various lengths j by computing the j elements of N (j). In practice, we conducted a

| j      | k      | digits | pow(A)                        | pow(B)                      | q     | g     | C      |
|--------|--------|--------|-------------------------------|-----------------------------|-------|-------|--------|
| 19     | 16     | 9      | -                             | 533                         | 1.474 | 1.313 | −1.285 |
| 85     | 56     | 32     | -                             | -                           | 1.115 | 0.097 | 0.865  |
| 108    | 85     | 47     | -                             | 74<br>313<br>·              | 1.137 | 2.861 | −0.783 |
| 160    | 26     | 53     | 78                            | -                           | 1.110 | 1.825 | −1.151 |
| 294    | 127    | 111    | 372                           | 6<br>7                      | 1.052 | 0.176 | −0.987 |
| 626    | 382    | 251    | -                             | 172                         | 1.023 | 0.588 | 0.659  |
| 783    | 677    | 354    | -                             | 133<br>434<br>·             | 1.022 | 3.566 | −0.758 |
| 861    | 15     | 259    | 72                            | 2<br>112<br>5<br>·          | 1.022 | 1.098 | 0.105  |
| 874    | 45     | 271    | 79                            | -                           | 1.024 | 1.987 | −1.009 |
| 1 056  | 921    | 479    | -                             | 473<br>1092<br>·            | 1.013 | 0.858 | −0.600 |
| 1 094  | 2      | 329    | 72<br>132<br>1 0932<br>·<br>· | (B<br>= 1)                  | 1.016 | 2.145 | −0.829 |
| 1 357  | 1 174  | 614    | 75                            | 4<br>5                      | 1.011 | 0.194 | −0.494 |
| 1 367  | 296    | 463    | 72<br>674<br>·                | -                           | 1.015 | 0.697 | −0.768 |
| 1 475  | 231    | 485    | -                             | 113<br>133<br>973<br>·<br>· | 1.016 | 1.469 | −1.130 |
| 2 035  | 606    | 719    | -                             | 54<br>116<br>·              | 1.010 | 0.015 | −0.890 |
| 2 186  | 2      | 658    | 72<br>132<br>1 0932<br>·<br>· | (B<br>= 1)                  | 1.008 | 1.452 | −0.844 |
| 3 279  | 3      | 987    | 72<br>132<br>1 0932<br>·<br>· | (B<br>= 1)                  | 1.006 | 1.739 | −0.716 |
| 3 514  | 4      | 1 057  | 3 5112                        | (B<br>= 1)                  | 1.004 | 0.524 | −0.584 |
| 4 370  | 2      | 1 315  | 72<br>132<br>1 0932<br>·<br>· | (B<br>= 1)                  | 1.004 | 0.758 | −0.857 |
| 4 393  | 436    | 1 396  | -                             | 134<br>232<br>·             | 1.005 | 0.519 | −0.175 |
| 5 461  | 488    | 1 723  | 52                            | -                           | 1.004 | 1.024 | 0.813  |
| 6 962  | 396    | 2 159  | -                             | -                           | 1.003 | 0.063 | 0.766  |
| 13 056 | 11 808 | 6 002  | -                             | 172                         | 1.001 | 1.284 | 0.735  |
| 27 466 | 13 732 | 10 678 | -                             | 172                         | 1.001 | 1.874 | 0.916  |
| 28 107 | 27 795 | 13 351 | 74                            | 3<br>5                      | 1.001 | 0.721 | 0.066  |

<span id="page-11-0"></span>Table 2: For µ-hits of the form 1, 3 <sup>k</sup>A, 2 <sup>j</sup>−kB related to Collatz, length j of the corresponding sequence and index k of its unique even term, number of digits of 2j−kB, prime powers in the factorization of A and B, quality q and gain g of the triple, value of C for which the equality holds in LBH on j iterations.

systematic search for all j ≤ 5 000. Due to the large size of the numbers considered, we used trial division to obtain a partial factorization with a size limit of 10<sup>6</sup> on prime factors. Therefore, we possibly missed µ-hits involving powers of large primes, although the probability is low. For all 5 000 < j ≤ 30 000, we restricted the search to sequences for which equality holds in LBH with C ≥ 0 (see Figure [1\)](#page-3-0). Such a restriction should not affect the verification of statement 1, but we probably missed many µ-hits for which equality holds in LBH with C < 0.

According to the computation results, inequality [\(13\)](#page-9-2) is always satisfied in this range. Unexpectedly, we found a number of cases where statements 1 and 2 hold together. These cases are linked to a number of µ-hits detailed in Table [2.](#page-11-0) Remarkably, the smallest triple referenced in this table is 1, 3 16 · 7, 2 3 · 11 · 23 · 53<sup>3</sup> , which is one of the abc-hit with the highest known quality (rank 22 by quality to date) discovered by A. Nitaj [\[1,](#page-15-6) [3,](#page-15-4) [12\]](#page-16-9). Moreover, bound [\(13\)](#page-9-2) is very sharp (by less than 1%) for the second µ-hit in Table [2.](#page-11-0)

One may distinguish two kinds of µ-hits in Table [2,](#page-11-0) those for which [\(13\)](#page-9-2) is rather sharp (that is, when the value C in the last column of Table [2](#page-11-0) is close to 1), and those more numerous for which high powers of primes occur in the factorization of A and B.

Here, we should emphasize that there exist µ-hits related to a Collatz sequence of length j starting above 2<sup>j</sup> , so that they are not listed in Table [2.](#page-11-0) E.g., the sequence starting from n = 13 806 249 with length j = 19 is linked to the fourth µ-hit in Table [1](#page-7-2) discovered by G. Frey [\[1,](#page-15-6) [3\]](#page-15-4).

It is amazing to observe that five µ-hits (for which B = 1) referenced in Table [2](#page-11-0) are closely related to the known Wieferich primes, 1 093 and 3 511. They belong to a large family of µ-hits of the form (1, b, b + 1) with

$$b = 2^{m(p-1)} - 1$$
,  $m \ge 1$  and  $p$  a Wieferich prime.

The associated Collatz sequences, of length j = m(p − 1) + k with k the 3-adic valuation of b, start from the integer n = (2<sup>j</sup> − 3 <sup>k</sup> − 2 k )/3 k , which is generally well above the bound [\(13\)](#page-9-2), then leading to T k (n) = 2j−<sup>k</sup> − 2 and to T j (n) = 3j−k−<sup>1</sup> − 1. In the next section, we briefly analyse the family of µ-hits linked to Wieferich primes.

# <span id="page-12-0"></span>5 Further insights from Wieferich primes

According to the computations of the previous section, all µ-hits of the form (1, 2 <sup>n</sup> − 1, 2 n ) seem to occur when n is divisible by p − 1 for some Wieferich prime p. Conversely, if p is a Wieferich prime, one may wonder how many µ-hits there are of the form (1, bm, b<sup>m</sup> + 1) with b<sup>m</sup> = 2m(p−1) −1 and m a positive integer. Assuming that (1, b1, b<sup>1</sup> + 1) is a µ-hit and taking into account the divisibility of b<sup>m</sup> by b<sup>1</sup> is not sufficient to ensure that the triple (1, bm, b<sup>m</sup> + 1) is also a µ-hit for any m. Therefore, it is so far unclear if we can generate infinitely many µ-hits of this form as m increases. By setting successively p = 1 093 and  $p = 3\,511$ , we find that the respective proportions of such  $\mu$ -hits with  $m \le 1\,000$  are at least 24% and 27%, by checking only the powers of small primes. Note that these proportions tend to decrease when considering larger values of m. The next lemma shows that  $\mu$ -hits are far more likely to occur when combining several Wieferich primes.

<span id="page-13-0"></span>**Lemma 5.1.** Let  $k \geq 1$  and let  $p_1, \ldots, p_k$  be distinct Wieferich primes. If we put  $L = \text{lcm}(p_1 - 1, \ldots, p_k - 1)$ , then we have

$$g\left(1, 2^L - 1, 2^L\right) > \log\left(\frac{p_1 \cdots p_k}{2^{k+1}L}\right).$$

*Proof.* Assuming that  $p_1, \ldots, p_k$  are k distinct Wieferich primes, then, for any  $1 \le i \le k$ ,  $2^L - 1$  is divisible by  $2^{p_i - 1} - 1$  and, consequently, by  $p_i^2$ . We infer that

$$\mu\left(2^{L} - 1\right) \leq \mu\left(p_{1}^{2} \cdots p_{k}^{2}\right) + \mu\left(\frac{2^{L} - 1}{p_{1}^{2} \cdots p_{k}^{2}}\right), \text{ by using (11)},$$

$$< \mu\left(p_{1}^{2} \cdots p_{k}^{2}\right) + \log\left(\frac{2^{L}}{p_{1}^{2} \cdots p_{k}^{2}}\right), \text{ by using (10)},$$

$$= (k + L)\log 2 - \log\left(p_{1} \cdots p_{k}\right),$$

so that

$$g\left(1, 2^{L} - 1, 2^{L}\right) > \log\left(p_{1} \cdots p_{k}\right) - k\log 2 - \mu\left(2^{L}\right)$$
$$= \log\left(\frac{p_{1} \cdots p_{k}}{2^{k+1}L}\right).$$

As a consequence of Lemma 5.1, the gain of a triple of the form  $(1, 2^{p-1} - 1, 2^{p-1})$  with p a Wieferich prime is bounded from below by  $-\log 4$ , which is not enough to conclude that such a triple is a  $\mu$ -hit. However, if we apply this lemma to the known Wieferich primes  $p_1 = 1\,093$ ,  $p_2 = 3\,511$ , and put  $L = \text{lcm}(p_1 - 1, p_2 - 1) = 49\,140$ , we obtain the lower bound

$$g(1, 2^L - 1, 2^L) > \log\left(\frac{p_1 p_2}{8L}\right) = 2.278\dots$$

without taking into account the divisibility of  $2^L - 1$  by the prime powers  $3^4$ ,  $5^2$ ,  $7^2$ , and  $13^2$ . By doing so, we get the much higher bound

$$g(1, 2^L - 1, 2^L) \ge 8.228...$$

which is likely to be the actual gain of this triple whose second element has 14 793 digits. From this particular example, it is possible to generate thousands of large  $\mu$ -hits of the form  $(1, 2^{mL} - 1, 2^{mL})$  by choosing adequate values of m. E.g., when setting  $m = q^k$  with

q an odd prime such that q − 1 divides L (that is, q ∈ {3, 5, 7, 11, 13, 19, 29, . . . , 24 571}), we expect the gain of the resulting triples to decrease very slowly as k increases, due to the fact that 2<sup>q</sup> <sup>k</sup><sup>L</sup> − 1 is divisible by 3<sup>4</sup> · 5 2 · 7 2 · 13<sup>2</sup> · 1 093<sup>2</sup> · 3 511<sup>2</sup> · q k , where q k can be replaced by q <sup>k</sup>+1 whenever 2<sup>L</sup> − 1 is not divisible by q 2 . The proof by induction on k is straightforward.

Regarding the question of whether there exist infinitely many µ-hits, we present a heuristic argument directly related to the Wieferich primes. The main point is that this set of primes is expected to be infinite although only two are known, according to simple statistical considerations [\[4\]](#page-15-7). Indeed, one expects the number of primes p below x having presumably a given property with probability 1/p to grow like log log x, when applying the prime number theorem. Such a reasoning, whose prediction can hardly be neglected, was named the "log log Philosophy" by Jean-Pierre Serre (see [\[14,](#page-16-12) p413]).

Theorem 5.2. If the set of Wieferich primes is infinite, then so is the set H<sup>µ</sup> of µ-hits.

Proof. First, we set p<sup>1</sup> = 1 093, p<sup>2</sup> = 3 511, and L<sup>2</sup> = lcm (p<sup>1</sup> − 1, p<sup>2</sup> − 1) = 49 140. If we assume the set of Wieferich primes to be infinite, then there exist distinct Wieferich primes p3, . . . , p<sup>k</sup> not equal to p1, p<sup>2</sup> for any k ≥ 3. Setting L<sup>k</sup> = lcm (p<sup>1</sup> − 1, . . . , p<sup>k</sup> − 1), we have

$$L_k = \text{lcm}(L_2, p_3 - 1, \dots, p_k - 1)$$
  
 $\leq 2^{2-k} L_2(p_3 - 1)(p_k - 1), \text{ since all terms are even,}$   
 $< 2^{2-k} L_2 p_3 \cdots p_k.$ 

Applying Lemma [5.1,](#page-13-0) we get

$$g(1, 2^{L_k} - 1, 2^{L_k}) > \log\left(\frac{p_1 \cdots p_k}{2^{k+1}L_k}\right)$$
  
>  $\log\left(\frac{p_1 p_2}{8L_2}\right) = 2.278\dots$ 

Thus, we obtain an infinite sequence of µ-hits of the form 1, 2 <sup>L</sup><sup>k</sup> − 1, 2 L<sup>k</sup> for k = 2, 3, . . .. However, the exponents L<sup>k</sup> are not necessarily distinct and it can happen that Lk+1 = L<sup>k</sup> for some k. To show that we obtain infinitely many distinct triples, it suffices to observe that L<sup>k</sup> ≥ p<sup>k</sup> − 1, so that the sequence of powers 2L<sup>k</sup> is unbounded.

Conjecture 5.3. There are infinitely many µ-hits.

Finally, we formulate the above conjecture that reflects the preceding arguments and findings. Although our results need not assume its validity, it is important in view of Theorem [4.1.](#page-9-1)

# 6 Conclusion

Somehow, the results presented so far show that the Collatz and abc conjectures are more connected than previously thought and suggest that they may well be of comparable hardness. Nevertheless, the validity of the abc conjecture is very unlikely to imply that of the Collatz conjecture. Indeed, the general formulas linked to T iterations involve an unbounded number of terms which are mostly sums of powers of 2 and 3. Therefore, a generalization of the abc conjecture might be required to treat expressions with much more terms than just a, b, c. Various statements have been proposed (see [\[3,](#page-15-4) [11\]](#page-16-11)), but they are not well suited in this context. Further studies are necessary to strengthen the link between these not-so-distant conjectures and investigate how far the notion of µ-hit can contribute.

# Acknowledgements

The author is grateful to Nik Lygeros for helpful comments.

# References

- <span id="page-15-6"></span>[1] ABC@home, data available at <https://www.math.leidenuniv.nl/~desmit/abc/>.
- <span id="page-15-1"></span>[2] A. Baker, Transcendental Number Theory, Cambridge University Press, 1975.
- <span id="page-15-4"></span>[3] J. Browkin, J. Brzezi´nski, Some remarks on the abc-conjecture, Math. Comp. 62 (1994), 931–939.
- <span id="page-15-7"></span>[4] R. Crandall, K. Dilcher, C. Pomerance, A search for Wieferich and Wilson primes, Math. Comp. 66 (1997), 433–449.
- <span id="page-15-5"></span>[5] C. J. Everett, Iteration of the number theoretic function f(2n) = n, f(2n+1) = 3n+2, Adv. Math. 25 (1977), 42–45.
- <span id="page-15-3"></span>[6] Z. Franco, C. Pomerance, On a conjecture of Crandall concerning the qx+ 1 problem, Math. Comp. 64 (1995), 1333–1336.
- <span id="page-15-2"></span>[7] A. Granville, T. Tucker, It's as easy as abc, Notices Amer. Math. Soc. 49 (2002), 1224–1231.
- <span id="page-15-0"></span>[8] M. Kaneda, Two remarks on the Collatz cycle conjecture, Fibonacci Quart. 53 (2015), 168–174.

- <span id="page-16-0"></span>[9] J. C. Lagarias (editor), The Ultimate Challenge: The 3x+1 Problem, Amer. Math. Soc., 2010.
- <span id="page-16-10"></span>[10] S. Lang, Old and new conjectured Diophantine inequalities, Bull. Amer. Math. Soc. 23 (1990), 37–75.
- <span id="page-16-11"></span>[11] G. Martin, W. Miao, abc triples, Funct. Approx. Comment. Math. 55 (2016), 145–176.
- <span id="page-16-9"></span>[12] A. Nitaj, Algorithms for finding good examples for the abc and Szpiro conjectures, Experiment. Math. 2 (1993), 223–230.
- <span id="page-16-1"></span>[13] J. Oesterl´e, Nouvelles approches du "th´eor`eme" de Fermat, Ast´erisque 161-162, S´em. Bourbaki (1988), 165–186.
- <span id="page-16-12"></span>[14] P. Ribenboim, The New Book of Prime Number Records, Springer-Verlag New York, 1996.
- <span id="page-16-7"></span>[15] O. Rozier, Parity sequences of the 3x + 1 map on the 2-adic integers and Euclidean embedding, INTEGERS 19 A8 (2019), 1–25.
- <span id="page-16-6"></span>[16] O. Rozier, The 3x+ 1 problem: a lower bound hypothesis, Funct. Approx. Comment. Math. 56 (2017), 7–23.
- <span id="page-16-5"></span>[17] J. H. Silverman, Wieferich's criterion and the abc-conjecture, J. Number Theory 30 (1988), 226–237.
- <span id="page-16-3"></span>[18] J. Simons, B. de Weger, Theoretical and computational bounds for m-cycles of the 3n + 1 problem, Acta Arith. 117 (2005), 51–70.
- <span id="page-16-4"></span>[19] R. P. Steiner, A theorem on the Syracuse problem, Proc. 7th Manitoba Conf. Num. Math. (1977), 553–559.
- <span id="page-16-8"></span>[20] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976), 241–252.
- <span id="page-16-2"></span>[21] M. Waldschmidt, Open Diophantine problems, Mosc. Math. J. 4 (2004), 245–305.

Institut de Physique du Globe de Paris, Universite Paris Cit ´ e, France ´ E-mail: rozier@ipgp.fr