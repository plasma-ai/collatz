# An Update on the 3x+1 Problem

## Marc Chamberland

Department of Mathematics and Computer Science Grinnell College, Grinnell, IA, 50112, U.S.A.

E-mail: chamberl@math.grinnell.edu

## Contents

| 1 |                                    | Introduction                                      | 2  |
|---|------------------------------------|---------------------------------------------------|----|
| 2 |                                    | Numerical Investigations and Stopping Time        | 3  |
|   | 2.1                                | Stopping Time<br>                                 | 4  |
|   | 2.2                                | Total Stopping Time                               | 7  |
|   | 2.3                                | The Collatz Graph and Predecessor Sets            | 9  |
| 3 |                                    | Representations of Iterates of a 3x + 1 Map       | 12 |
| 4 |                                    | Reduction to Residue Classes and Other Sets       | 13 |
| 5 | Cycles                             |                                                   | 15 |
| 6 | Extending T to Larger Spaces       |                                                   | 17 |
|   | 6.1                                | The Integers Z<br>                                | 17 |
|   | 6.2                                | Rational Numbers with Odd Denominators<br>        | 18 |
|   | 6.3                                | The Ring of 2-adic Integers Z2<br>                | 18 |
|   | 6.4                                | The Gaussian Integers and Z2[i]<br>               | 20 |
|   | 6.5                                | The Real Line lR                                  | 20 |
|   | 6.6                                | The Complex Plane Cl<br>                          | 23 |
| 7 | Generalizations of 3x + 1 Dynamics |                                                   | 23 |
| 8 | Miscellaneous                      |                                                   | 25 |
|   |                                    | AMS subject classification : 11B83.               |    |
|   |                                    | Key Words.<br>3x + 1 problem, Collatz conjecture. |    |
|   |                                    |                                                   |    |

Running title: 3x + 1 survey.

## 1 Introduction

The 3x+1 Problem is perhaps today's most enigmatic unsolved mathematical problem: it can be explained to child who has learned how to divide by 2 and multiply by 3, yet there are relatively few strong results toward solving it. Paul Erd¨os was correct when he stated, "Mathematics is not ready for such problems."

The problem is also referred to as the 3n + 1 problem and is associated with the names of Collatz, Hasse, Kakutani, Ulam, Syracuse, and Thwaites. It may be stated in a variety of ways. Defining the Collatz function as

$$C(x) = \begin{cases} 3x + 1 & x \equiv 1 \pmod{2} \\ \frac{x}{2} & x \equiv 0 \pmod{2}, \end{cases}$$

the conjecture states that for each m ∈ Z <sup>+</sup>, there is <sup>a</sup> <sup>k</sup> <sup>∈</sup> <sup>Z</sup> <sup>+</sup> such that C (k) (m) = 1, that is, any positive integer will eventually iterate to 1. Note that an odd number m iterates to 3m + 1 which then iterates to (3m + 1)/2. One may therefore "compress" the dynamics by considering the map

$$T(x) = \begin{cases} \frac{3x+1}{2} & x \equiv 1 \pmod{2} \\ \frac{x}{2} & x \equiv 0 \pmod{2}. \end{cases}$$

The map T is usually favored in the literature.

To a much lesser extent some authors work with the most dynamically streamlined 3x + 1 function, F : Z + odd <sup>→</sup> <sup>Z</sup> + odd, defined by

$$F(x) = \frac{3x+1}{2^{m(3x+1)}}$$

where m(x) equals the number of factors of 2 contained in 3x+1. While working with F allows one to work only on the odd positive integers, the variability of m seems to prohibit any substantial analysis.

This survey reflects the author's view of how work on this problem can be structured. I owe a huge debt to Jeff Lagarias and Gun¨ ther Wirsching for the important work they have done in bringing this problem forward. The paper of Lagarias[45](1985) thoroughly catalogued earlier results, made copious connections, and developed many new lines of attack; it has justly become the classical reference for this problem. Wirsching's book [87](1998) begins with a strong survey, followed by several chapters of his own noteworthy analysis. Lagarias has also maintained an annotated bibliography [48](1998) of work on this problem, another valuable resource. This current survey would have been much more difficult to write in the absence of these significant contributions.

This survey is not meant to be exhaustive, but rather is complementary to the work of Lagarias and Wirsching. Where I believed there was significant new work in a given area, I included earlier contributions for the sake of completeness. Some areas which have not seen recent development, such as the interesting work connected to functional equations, cellular automata, and the origin of the problem, have not been mentioned; the reader may consult Wirsching's book [87](1998).

## 2 Numerical Investigations and Stopping Time

The structure of the positive integers forces any orbit of T to iterate to one of the following:

- 1. the trivial cycle {1, 2}
- 2. a non-trivial cycle
- 3. infinity (the orbit is divergent)

The 3x + 1 Problem claims that option 1 occurs in all cases. Oliveira e Silva[61, 62](1999,2000) proved that this holds for all numbers n < 100 × 2 <sup>50</sup> <sup>≈</sup> <sup>1</sup>.<sup>12</sup> <sup>×</sup> <sup>10</sup><sup>17</sup> . This was accomplished with two 133MHz and two 266MHz DEC Alpha computers and using 14.4 CPU years. This computation ended in April 2000. Roosendaal[65](2003) claims to have improved this to n = 195 × 2 <sup>50</sup> <sup>≈</sup> <sup>2</sup>.<sup>19</sup> <sup>×</sup> <sup>10</sup><sup>17</sup> . His calculations continue, with the aid of many others in this distributed-computer project.

The record for proving the non-existence of non-trivial cycles is that any such cycle must have length no less than 272,500,658. This was derived with the help of numerical results like those in the last paragraph coupled with the theory of continued fractions – see a section 5 for more on cycles.

There is a natural algorithm for checking that all numbers up to some N iterate to one. First, check that every positive integer up to N − 1 iterates to one, then consider the iterates of N. Once the iterates go below N, you are done. For this reason, one considers the so-called stopping time of n, that is, the number of steps needed to iterate below n :

$$\sigma(n) = \inf\{k : T^{(k)}(n) < n\}.$$

Related to this is the total stopping time, the number of steps needed to iterate to 1:

$$\sigma_{\infty}(n) = \inf\{k : T^{(k)}(n) = 1\}.$$

One considers the height of n, namely, the highest point to which n iterates:

$$h(n) = \sup\{T^{(k)}(n) : k \in \mathbf{Z}^+\}.$$

Note that if n is in a divergent trajectory, then σ∞(n) = h(n) = ∞. These functions may be surprisingly large even for small values of n. For example,

$$\sigma(27) = 59, \quad \sigma_{\infty}(27) = 111, \quad h(27) = 9232.$$

The orbit of 27 is depicted in Figure 1.

Roosendaal[65](2003) has computed various "records" for these functions<sup>1</sup> . Various results about consecutive numbers with the same height are catalogued by Wirsching[87, pp.21–22](1998).

### 2.1 Stopping Time

The natural algorithm mentioned earlier can be rephrased: the 3x + 1 problem is true if and only if every positive integer has a finite stopping time. Terras[77,

<sup>1</sup>Roosdendaal has different names for these functions, and he applies them to the map C(x).

Figure 1: Orbit starting at 27.

78](1976,1979) has proven that the set of positive integers with finite stopping time has density one. Specifically, he showed that the limit

$$F(k) := \lim_{m \to \infty} \frac{1}{m} |\{n \le m : \sigma(n) \le k\}|$$

exists for each  $k \in \mathbf{Z}^+$  and  $\lim_{k\to\infty} F(k) = 1$ . A shorter proof was provided by Everett[31](1977). Lagarias[45](1985) proved a result regarding the speed of convergence:

$$F(k) \ge 1 - 2^{-\eta k}$$

for all  $k \in \mathbb{Z}^+$ , where  $\eta = 1 - H(\theta)$ ,  $H(x) = -x \log(x) - (1-x) \log(1-x)$  and  $\theta = (\log_2 3)^{-1}$ . He uses this to constrain any possible divergent orbits:

$$|\{n \in \mathbb{Z}^+ : n \le x, \sigma(n) = \infty\}| \le c_1 x^{1-\eta}$$

for some positive constant  $c_1$ . This implies that any divergent trajectory cannot diverge too slowly. Along these lines, Garcia and Tal[33](1999) have recently proven that the density of any divergent orbit is zero. This result holds for more general sets and more general maps.

Along different lines, Venturini[81](1989) showed that for every  $\rho > 0$ , the set  $\{n \in \mathbf{Z}^+ : T^{(k)}(n) < \rho n \text{ for some k}\}$  has density one. Allouche[1](1979) showed that  $\{n \in \mathbf{Z}^+ : T^{(k)}(n) < n^c \text{ for some k}\}$  has density one for  $c > 3/2 - \log_2 3 \approx 0.869$ . This was improved by Korec[39](1994) who obtained the same result with  $c > \log_4 3 \approx 0.7924$ .

Not surprisingly, results of a probabilistic nature abound concerning these 3x + 1 functions. An assumption often made is that after many iterations, the next iterate has an equal chance of being either even or odd. Wagon[84](1985) argues that the average stopping time for odd n (with the function C(x)) approaches a constant, specifically, the number

$$\sum_{i=1}^{\infty} [1 + 2i + i \log_2 3] \frac{c_i}{2^{[i \log_2 3]}} \approx 9.477955$$

where  $c_i$  is the number of sequences containing 3/2 and 1/2 with exactly i 3/2's such that the product of the whole sequence is less than 1, but the product

of any initial sequence is greater than 1. Note that this formula bypasses the pesky "+1", perhaps justified asymptotically. This seems to be borne out in Wagon's numerical testing of stopping times for odd numbers up to n = 10<sup>9</sup> , which matches well with the approximation given above.

### 2.2 Total Stopping Time

Results regarding the total stopping time are also plenteous. Applegate and Lagarias[9](2002) make use of two new auxiliary functions: the stopping time ratio

$$\gamma(n) := \frac{\sigma_{\infty}(n)}{\log n},$$

and the ones-ratio ρ(n) for convergent sequences, defined as the ratio of the number of odd terms in the first σ∞(n) iterates divided by σ∞(n). It is easy to see that γ(n) ≥ 1/ log 2 for all n, with equality only when n = 2 k . Stronger inequalities are

$$\gamma(n) \ge \frac{1}{\log 2 - \rho(n) \log 3}$$

for any convergent trajectory, while if ρ(n) ≤ 0.61, then for any positive ,

$$\gamma(n) \le \frac{1}{\log 2 - \rho(n) \log 3} + \epsilon$$

for all sufficiently large n. If one assumes that the ones-ratio equals 1/2 (which is equivalent to the equal probability of encountering an even or an odd after many iterates), we have that the average value of γ(n) is 2/ log(4/3) ≈ 6.95212, as has been observed by Shanks[69](1965), Crandall[26](1978), Lagarias[45](1985), Rawsthorne[64](1985), Lagarias and Weiss[47](1992), and Borovkov and Pfeifer[15](2000). Experimental evidence supports this observation. Compare this with the upper bounds suggested by the stochastic models of Lagarias and Weiss[47](1992):

$$\limsup_{n \to \infty} \gamma(n) \approx 41.677647.$$

Applegate and Lagarias[9](2002) note from records of Roosendaal[65](2003) what is apparently the largest known value of γ:

$$n = 7,219,136,416,377,236,271,195$$

produces σ∞(n) = 1848 and γ(n) ≈ 36.7169. Applegate and Lagarias seek a lower bound for γ which holds infinitely often. Using the well-known fact that T (k) (2<sup>k</sup> <sup>−</sup> 1) <sup>=</sup> <sup>3</sup> <sup>k</sup> <sup>−</sup> <sup>1</sup> (see, for example, Kuttler[44](1994)), they note that

$$\gamma(2^k - 1) \ge \frac{\log 2 + \log 3}{(\log 2)^2} \approx 3.729.$$

They go on to show that there are infinitely many converging n whose ones-ratio is at least 14/29, hence giving the lower bound

$$\gamma(n) \ge \frac{29}{29 \log 2 - 14 \log 3} \approx 6.14316$$

for infinitely many n. Though the proof involves an extensive computational search on the Collatz tree to depth 60, the authors note with surprise that the probabilistic average of γ(n) – approximately 6.95212 – was not attained.

Roosendaal[65](2003) defines a function which he calls the residue of a number x ∈ Z <sup>+</sup>, denoted Res(x). Suppose x is a convergent C-trajectory with E even terms and O odd terms before reaching one. Then the residue is defined as

$$\operatorname{Res}(x) := \frac{2^E}{x3^O}.$$

Roosendall notes that Res(993) = 1.253142 . . ., and that this is the highest residue attained for all x < 2 32 . He conjectures that this holds for all x ∈ Z +.

Zarnowski[89](2001) recasts the 3x + 1 problem as one with Markov chains. Let g be the slightly altered function

$$g(x) = \begin{cases} \frac{3x+1}{2} & x \equiv 1 \pmod{2}, \ x > 1 \\ \frac{x}{2} & x \equiv 0 \pmod{2} \\ 1 & x = 1, \end{cases}$$

e<sup>n</sup> the column vector whose n th entry is one and all other entries zero, and the transition matrix P be defined by

$$P_{ij} = \begin{cases} 1 & \text{if } g(i) = j, \\ 0 & \text{otherwise.} \end{cases}$$

This gives a correspondence between g (k) (n) and e T <sup>n</sup> P k , and the 3x+1 Problem is true if

$$\lim_{k\to\infty}P^k=[\mathbf{1}\ \mathbf{0}\ \mathbf{0}\ \cdots],$$

Figure 2: The Collatz graph.

where **1** and **0** represent constant column vectors. Zarnowski goes on to show that the structure of a certain generalized inverse X of I - P encodes the total stopping times of  $\mathbb{Z}^+$ .

For pictorial representations of stopping times for an extension of T, see Dumont and Reiter[29].

#### 2.3 The Collatz Graph and Predecessor Sets

The topic of stopping times is intricately linked with the Collatz tree or Collatz graph, the directed graph whose vertices are predecessors of one via the map T. It is depicted in Figure 2.3.

The structure of the Collatz graph has attracted some attention. Andaloro[4](2002) studied results about the connectedness of subsets of the Collatz graph. Urvoy[79](2000)

proved that the Collatz graph is non-regular, in the sense that it does not have a decidable monadic second order theory; this is related to the work of Conway mentioned in Section 4.

Instead of analyzing how fast iterates approach one, one may consider the set of numbers which approach a given number a, that is, the predecessor set of a:

$$P_T(a) := \{ b \in \mathbf{Z}^+ : T^{(k)}(b) = a \text{ for some } k \in \mathbf{Z}^+ \}$$

Since such sets are obviously infinitely large, one may measure those terms in the predecessor set not exceeding a given bound x, that is,

$$Z_a(x) := |\{n \in P_T(a) : n \le x\}|.$$

The size of Za(x) was first studied by Crandall[26](1979), who proved the existence of some c > 0 such that

$$Z_1(x) > x^c$$
, x sufficiently large.

Wirsching[87, p.4](1998) notes that this result extends to Za(x) for all a 6≡ 0 mod 3. Using the tree-search method of Crandall, Sander[67](1990) gave a specific lower bound, c = 0.25, and Applegate and Lagarias[6](1995) extended this to c = 0.643. Using functional difference inequalities, Krasikov[41](1989) introduced a different approach and obtained c = 3/7 ≈ 0.42857. Wirsching[85](1993) used the same approach to obtain c = 0.48. Applegate and Lagarias[7](1995) superseded these results with Z1(x) > x 0.81 , for sufficiently large x, by enhancing Krasikov's approach with nonlinear programming. Recently, Krasikov and Lagarias[42](2002) streamlined this approach to obtain

$$Z_1(x) > x^{0.84}$$
, x sufficiently large.

Wirsching[87](1998) has pushed these types of results in a different direction. On a seemingly different course, for j, k ∈ Z <sup>+</sup> let Rj,k denote the set of all sums of the form

$$2^{\alpha_0} + 2^{\alpha_1}3 + 2^{\alpha_2}3^2 + \dots + 2^{\alpha_j}3^j$$

where  $j + k \ge \alpha_0 > \cdots > \alpha_j \ge 0$ . The size of  $R_{j,k}$  satisfies

$$|R_{j,k}| = \left(\begin{array}{c} j+k+1\\ j+1 \end{array}\right).$$

To maximize the size, one has  $|R_{j-1,j}| = {2j \choose j}$ . Wirsching posed the following "covering conjecture": there is a constant K > 0 such that for every  $j, l \in \mathbb{Z}^+$  we have the implication

 $|R_{j-1,j}| \ge K \cdot 2 \cdot 3^{l-1} \Longrightarrow R_{j-1,j}$  covers the prime residue classes to modulus  $3^l$ .

This conjecture implies a stronger version of the earlier inequalities:

$$\liminf_{x \to \infty} \left( \inf_{a \not\equiv 0 \mod 3} \frac{Z_a(ax)}{x^{\delta}} \right) > 0 \quad \text{for any } \delta \in (0,1).$$

Wirsching argues that, intuitively, the sums of mixed powers can be seen as accumulated non-linearities occurring when iterating the map T.

A large part of Wirsching's book [87](1998) concerns a finer study of the predecessor sets using the functions

$$e_l(k, a) = |\{b \in \mathbf{Z}^+ : T^{(k+l)}(b) = a, k \text{ even iterates}, l \text{ odd iterates}\}|.$$

Defining the  $n^{th}$  estimating series as

$$s_n(a) := \sum_{l=1}^{\infty} e_l \left( n + \lfloor l \log_2(3/2) \rfloor, a \right),$$

Wirsching proves the implication

$$\liminf_{n\to\infty}\frac{s_n(a)}{\beta^n}>0\Longrightarrow Z_a(x)\geq C\left(\frac{x}{a}\right)^{\log_2\beta} \text{ for some constant } C>0 \text{ and large } x.$$

Since  $e_l(k, a)$  depends on a only through its residue class to modulo  $3^l$ , Wirsching considers the functions  $e_l(k, \cdot)$  whose domain is  $\mathbb{Z}_3$ , the group of 3-adic integers. Since  $e_l(k, a) = 0$  whenever  $l \geq 1$  and 3|a, the set  $\{e_l(k, \cdot) : l \geq 1, k \geq 0\}$  is a family of functions on the compact topological group  $\mathbb{Z}_3^*$  of invertible 3-adic integers. This application of 3-adic integers to the 3x + 1 Problem was first seen in Wirsching[86](1994), and similar analysis was also done by Applegate

and Lagarias[8](1995). The functions  $e_l(k,\cdot)$  are integrable with respect to  $\mathbb{Z}_3^*$ 's unique normalized Haar measure, yielding the 3-adic average

$$\bar{e}_l(k) := \int_{\mathbf{Z}_3^*} e_l(k, a) da = \frac{1}{2 \cdot 3^{l-1}} \begin{pmatrix} k+l \\ l \end{pmatrix}.$$

Several results follow with this approach, including

$$\liminf_{n \to \infty} \frac{1}{2^n} \int_{\mathbf{Z}_3^*} s_n(a) da > 0,$$

implying that every predecessor set  $P_T(a)$  with  $a \not\equiv 0 \mod 3$  has positive density.

## 3 Representations of Iterates of a 3x + 1 Map

The oft-cited result in this area is due to Böhm and Sontacchi[14](1978): the 3x + 1 problem is equivalent to showing that each  $n \in \mathbb{Z}^+$  may be written as

$$n = \frac{1}{3^m} \left( 2^{v_m} - \sum_{k=0}^{m-1} 3^{m-k-1} 2^{v_k} \right)$$

where  $m \in \mathbb{Z}^+$  and  $0 \le v_0 < v_1 < \cdots v_m$  are integers. Similar results were obtained by Amigó[2, Prop.4.2](2001).

Sinai[70](2003) studies the function F on the set  $\sqcap$  defined as

$$\Box = \{1\} \cup \Box^+ \cup \Box^-, \quad \Box^{\pm 1} = 6\mathbf{Z}^+ \pm 1.$$

Let  $k_1, k_2, \ldots, k_m \in \mathbf{Z}^+$  and  $\epsilon = \pm 1$ . Then the set of  $x \in \sqcap^{\epsilon}$  to which one can apply  $F^{(k_1)}F^{(k_2)}\cdots F^{(k_m)}$  is an arithmetic progression

$$\sigma^{(k_1, k_2, \dots, k_m, \epsilon)} = \{6 \cdot (2^{k_1 + k_2 + \dots + k_m} + q_m) + \epsilon\}$$

for some  $q_m$  such that  $1 \le q_m \le 2^{k_1 + k_2 + \dots + k_m}$ . Moreover,

$$F^{(k_1)}F^{(k_2)}\cdots F^{(k_m)}(\sigma^{(k_1,k_2,\dots,k_m,\epsilon)}) = \{6\cdot(3^mp+r)+\delta\}$$

for some r and  $\delta$  satisfying  $1 \le r \le 3^m$ ,  $\delta = \pm 1$ . Results in this spirit may be found in Andrei *et al.*[5](2000) and Kuttler[44](1994). Sinai uses this result

to obtain some distributional information regarding trajectories of F. Let 1 ≤ m ≤ M, x<sup>0</sup> ∈ u and

$$\omega\left(\frac{m}{M}\right) = \frac{\log(F^{(m)}(x_0)) - \log(x_0) + m(2\log 2 - \log 3)}{\sqrt{M}}.$$

If 0 ≤ t ≤ 1, then ω(t) behaves like a Wiener trajectory.

Related to these results is the connection made in Blecksmith et al.[13](1998) between the 3x+1 problem and 3-smooth representations of numbers. A number n ∈ Z <sup>+</sup> has <sup>a</sup> 3-smooth representation if and only if there exist integers {ai} and {bi} such that

$$n = \sum_{i=1}^{k} 2^{a_i} 3^{b_i}, \quad a_1 > a_2 > \dots > a_k \ge 0, \quad 0 \le b_1 < b_2 < \dots < b_k.$$

Note the similarity with the terms considered by Wirsching in the last section. These numbers were studied at least as early as Ramanujan. A 3-smooth representation of n is special of level k if

$$n = 3^k + 3^{k-1}2^{a_1} + \dots + 3 \cdot 2^{a_{k-1}} + 2^{a_k}$$

in which every power of 3 appears up to 3 k . For a fixed k, each n has at most one such representation – see Lagarias[46](1990), who credits the proof to Don Coppersmith. Blecksmith et al. then offer the reader to prove that m ∈ Z + iterates to 1 under C if and only if there are integers e and f such that the positive integer n = 2 <sup>e</sup> <sup>−</sup> <sup>3</sup> <sup>f</sup>m has a special 3-smooth representation of level k = f − 1. The choice of e and f is not unique, if it exists.

# 4 Reduction to Residue Classes and Other Sets

Once one is convinced that the 3x + 1 problem is true, a natural approach is to find subsets S ⊂ Z <sup>+</sup> such that proving the conjecture on S implies it is true on Z <sup>+</sup>. It is obvious this holds if <sup>S</sup> <sup>=</sup> {<sup>x</sup> : <sup>x</sup> <sup>≡</sup> <sup>3</sup> mod <sup>4</sup>} since numbers in the other residue classes decrease after one or two iterations. Puddu[63](1986) and Cadogan[19](1984) showed that this works if S = {x : x ≡ 1 mod 4}. The work of B¨ohm and Sontacchi[14](1978) implies that m odd T-iterates of x

Figure 3: Dynamics of Integers (a) mod 3 and (b) mod 4.

equals (3/2)m(<sup>x</sup> <sup>+</sup> 1) <sup>−</sup> 1, hence odds must eventually become even. Coupling this with the dynamics of integers in Z<sup>4</sup> (see Figure 3b) implies both S = {x : x ≡ 1 mod 4} and S = {x : x ≡ 2 mod 4} are sufficient. Similarly, Figure 3a indicates S = {x : x ≡ 1 mod 3} or S = {x : x ≡ 2 mod 3} suffice. Andaloro[3](2000) has improved these to S = {x : x ≡ 1 mod 16}. All of these sets have an easily computed positive density, the lowest being Andaloro's set S at 1/16. Korec and Znam[40](1987) significantly improve this by showing the sufficiency of the set S = {x : x ≡ a mod p <sup>n</sup>} where <sup>p</sup> is an odd prime, <sup>a</sup> is <sup>a</sup> primitive root mod p 2 , p 6|a, and n ∈ Z <sup>+</sup>. This set has density p <sup>−</sup><sup>n</sup> which can be made arbitrarily small. In a similar vein, Yang[88](1998) proved the sufficiency of the set

$$\left\{ n : n \equiv 3 + \frac{10}{3} (4^k - 1) \bmod 2^{2k+2} \right\}$$

for any fixed k ∈ Z <sup>+</sup>. Korec and Znam also claim to have a sufficient set with density zero, but details were not provided. To this end, a recent result of Monks[57](2002) is noteworthy. The last section showed how difficult it is to find a usable closed form expression for T (k) (x). If the "+1" was omitted from the iterations, this would yield T (k) (x) = 3 <sup>m</sup>x/2 k , where m is the number of odd terms in the first k iterations of x. Monks[57](2002) has proven that there are infinitely many "linear versions" of the 3x + 1 problem. An example given is the map

$$R(n) = \begin{cases} \frac{1}{11}n & if \ 11|n \\ \frac{136}{15}n & if \ 15|n \ and \ NOTA \\ \frac{5}{17}n & if \ 17|n \ and \ NOTA \\ \frac{4}{5}n & if \ 5|n \ and \ NOTA \\ \frac{26}{21}n & if \ 21|n \ and \ NOTA \\ \frac{7}{13}n & if \ 13|n \ and \ NOTA \\ \frac{1}{7}n & if \ 7|n \ and \ NOTA \\ \frac{33}{4}n & if \ 4|n \ and \ NOTA \\ \frac{5}{2}n & if \ 2|n \ and \ NOTA \\ 7n & otherwise \end{cases}$$

where NOTA means "none of the above" conditions hold. Monks shows the 3x+1 problem is true if and only if for every positive integer n the R-orbit of 2 n contains 2. The proof uses Conway's Fractran language[25](1987) which Conway used [24](1972) to prove the existence of a similar map whose long-term behavior on the integers was algorithmically undecidable. Connecting this material back to sufficient sets, one notes that the density of the set {2 <sup>n</sup> : <sup>n</sup> <sup>∈</sup> <sup>Z</sup> <sup>+</sup>} is zero (albeit, one has a much more complicated map).

## 5 Cycles

Studying the structure of any possible cycles of T has received much attention.

Letting Ω be a cycle of T, and Ωodd, Ωeven denote the odd and even terms in Ω, one may rearrange the equation

$$\sum_{x\in\Omega}x=\sum_{x\in\Omega}T(x)$$

to obtain

$$\sum_{x \in \Omega_{even}} x = \sum_{x \in \Omega_{odd}} x + |\Omega_{odd}|.$$

This was noted by Chamberland[21](1999) and Monks[57](2002).

Using modular arithmetic, Figure 3 indicates the dynamics of integers under T both in Z<sup>3</sup> and Z4. Since no cycles may have all of its elements of the form 0 mod 3, 0 mod 4, or 3 mod 4, the figures imply that no integer cycles (except {0}) have elements of the form form 0 mod 3. Also, the number of terms in a cycle congruent to 1 mod 4 equals the number congruent to 2 mod 4. This analysis was presented by Chamberland[21](1999).

An early cycles result concerns a special class of T-cycles called circuits. A circuit is a cycle which may be written as k odd elements followed by l even elements. Davison[27](1976) showed that there is a one-to-one correspondence between circuits and solutions (k, l, h) in positive integers such that

$$(2^{k+l} - 3^k)h = 2^l - 1. (1)$$

It was later shown using continued fractions and transcendental number theory (see Steiner[71](1977), Rozier[66](1990)) that equation (1) has only the solution (1, 1, 1). This implies that {1, 2} is the only circuit.

For general cycles of T, B¨ohm and Sontacchi[14](1978) showed that x ∈ Z + is in an n-cycle of T if and only if there are integers 0 ≤ v<sup>0</sup> ≤ v<sup>1</sup> ≤ · · · ≤ v<sup>m</sup> = n such that

$$x = \frac{1}{2^n - 3^m} \sum_{k=0}^{m-1} 3^{m-k} 2^{v_k}$$

A similar result is derived by B. Seifert[68](1988).

Eliahou[30](1993) has given some strong results concerning any non-trivial cycle Ω of T. Letting Ω<sup>0</sup> denote the odd terms in Ω, he showed

$$\log_2\left(3 + \frac{1}{M}\right) \le \frac{|\Omega|}{|\Omega_o|} \le \log_2\left(3 + \frac{1}{m}\right) \tag{2}$$

where m and M are the smallest and largest terms in Ω. Note that for "large" cycles this implies

$$\frac{|\Omega|}{|\Omega_0|} \approx \log_2 3.$$

Eliahou uses this in conjunction with the Diophantine approximation of log<sup>2</sup> 3 and the numerical bound m > 2 <sup>40</sup> to show that

$$|\Omega| = 301994a + 17087915b + 85137581c$$

where a, b, c are nonnegative integers, b ≥ 1 and ac = 0. Similar results were found by Chisala[22](1994) and Halbeisen and Hungerbuhler[35 ¨ ](1997). This approach was pushed the farthest by Tempkin and Arteaga[75](1997). They tighten the relations in (2) and use a better lower bound on m to obtain

$$|\Omega| = 187363077a + 272500658b + 357638239c$$

where a, b, c are nonnegative integers, b ≥ 1 and ac = 0.

It is not apparent how the even-odd dissection of a cycle used in these results may be extended to a finer dissection of the terms in a cycle, say, mod 4. Related to this, Brox[17](2000) has proven that there are finitely many cycles such that

$$\sigma_1 < 2\log(\sigma_1 + \sigma_3)$$

where σ<sup>i</sup> equals the number of terms in a cycle congruent to i mod 4.

# 6 Extending T to Larger Spaces

A common problem-solving technique is to imbed a problem into a larger class of problems and use techniques appropriate to that new space. Much work has been done along these lines for the 3x + 1 problem. The subsequent subsections detail work done in increasingly larger spaces.

### 6.1 The Integers Z

The first natural extension of T is to all of ZZ. The definition of T suffices to cover this case. One soon finds three new cycles: {0}, {−5, −7, −10}, and the long cycle

$$\{-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34\}.$$

These new cycles could also be obtained (without minus signs) if one considered the map define T 0 (n) = −T(−n), which corresponds to the "3x − 1" problem. It is conjectured that these cycles are all the cycles of T on ZZ. This problem was considered by Seifert[68](1988).

### 6.2 Rational Numbers with Odd Denominators

Just as the study of the "3x-1" problem of the last subsection is equivalent to the 3x + 1 problem on Z <sup>−</sup>, Lagarias[46](1990) has extended the 3x + 1 to the rationals by considering the class of maps

$$T_k(x) = \begin{cases} \frac{3x+k}{2} & x \equiv 1 \pmod{2} \\ \frac{x}{2} & x \equiv 0 \pmod{2} \end{cases}$$

positive k ≡ ±1 mod 6 with (x, k) = 1. He has shown that cycles for T<sup>k</sup> correspond to rational cycles x/k for the 3x + 1 function T. Lagarias proves there are integer cycles of T<sup>k</sup> for infinitely many k (with estimates on the number of cycles and bounds on their lengths) and conjectures that there are integer cycles for all k. Halbeisen and Hungerbuhler[35 ¨ ](1997) derived similar bounds as Eliahou[30](1993) on cycle lengths for rational cycles.

### 6.3 The Ring of 2-adic Integers Z<sup>2</sup>

The next extension is to the ring Z<sup>2</sup> of 2-adic integers consisting of infinite binary sequences of the form

$$a = a_0 + a_1 2 + a_2 2^2 + \dots = \sum_{j=0}^{\infty} a_j 2^j$$

where a<sup>j</sup> ∈ {0, 1} for all non-negative integers j. Congruence is defined by a ≡ a<sup>0</sup> mod 2.

Chisala[22](1994) extends C to Z<sup>2</sup> but then restricts his attention to the rationals. He derives interesting restrictions on rational cycles, for example, if m is the least element of a positive rational cycle, then

$$m > 2^{\frac{\lceil m \log_2 3 \rceil}{m}} - 3.$$

A more developed extension of T, initiated by Lagarias[45](1985), defines

$$T: \mathbf{Z}_2 \to \mathbf{Z}_2, \quad T(a) := \left\{ \begin{array}{ll} a/2 & \text{if } a \equiv 0 \bmod 2 \\ (3a+1)/2 & \text{if } a \equiv 1 \bmod 2 \end{array} \right.$$

It has been shown (see Mathews and Watts[52](1984) and Muller[59 ¨ ](1991)) that the extended T is surjective, not injective, infinitely many times differentiable, not analytic, measure-preserving with respect to the Haar measure, and strongly mixing. Similar results concerning iterates of T may be found in Lagarias[45](1985), Muller[59 ¨ ](1991),[60](1994) and Terras[77](1976). Defining the shift map σ : Z<sup>2</sup> → Z<sup>2</sup> as

$$\sigma(x) = \begin{cases} \frac{x-1}{2} & x \equiv 1 \pmod{2} \\ \frac{x}{2} & x \equiv 0 \pmod{2} \end{cases},$$

Lagarias[45](1985) proved that T is conjugate to σ via the parity vector map Φ −1 : Z<sup>2</sup> → Z<sup>2</sup> defined by

$$\Phi^{-1}(x) = \sum_{k=0}^{\infty} 2^k \ (T^k(x) \bmod 2),$$

that is, Φ ◦ T ◦ Φ <sup>−</sup><sup>1</sup> = σ. Bernstein[11](1994) gives an explicit formula for the inverse conjugacy Φ, namely

$$\Phi(2^{d_0} + 2^{d_1} + 2^{d_2} + \cdots) = -\frac{1}{3}2^{d_0} - \frac{1}{9}2^{d_1} - \frac{1}{27}2^{d_2} - \cdots$$

where 0 ≤ d<sup>0</sup> < d<sup>1</sup> < d<sup>2</sup> < . . .. He also shows that the 3x + 1 problem is equivalent to having Z <sup>+</sup> <sup>⊂</sup> <sup>Φ</sup> 1 3 Z . Letting Qodd denote the set of rationals whose reduced form has an odd denominator, Bernstein and Lagarias[12](1996) proved that the 3x + 1 problem has no divergent orbits if Φ −1 (Qodd) ⊂ (Qodd).

Recent developments along these lines have been made by Monks and Yazinski[58](2002). Since Hedlund[36](1969) proved that the automorphism group of σ is simply Aut(σ) = {id, V }, where id is the identity map and V (x) = −1 − x, Monks and Yazinski define a function Ω as

$$\Omega = \Phi \circ V \circ \Phi^{-1}.$$

We then have that Ω is the unique nontrivial autoconjugacy of the 3x+1 map, i.e. Ω ◦T = T ◦ Ω and Ω <sup>2</sup> = id. Coupled with the results of Bernstein and Lagarias, the authors show that three statements are equivalent: Φ −1 (Qodd) ⊂ (Qodd), Ω(Qodd) ⊂ (Qodd), and no rational 2-adic integer has a divergent T-trajectory.

Monks and Yazinski also extend the results of Eliahou[30](1993) and Lagarias[45](1985) concerning the density of "odd" points in an orbit. Let  $\kappa_n(x)$  denote the number of ones in the first *n*-digits of the parity vector x. If  $x \in \mathbb{Q}_{odd}$  eventually enters an n-periodic orbit, then

$$\frac{\ln(2)}{\ln(3+1/m)} \le \lim_{n \to \infty} \frac{\kappa_n(x)}{n} \le \frac{\ln(2)}{\ln(3+1/M)}$$

where m, M are the least and greatest cyclic elements in the eventual cycle. If  $x \in \mathbb{Q}_{odd}$  diverges, then

$$\frac{\ln(2)}{\ln(3)} \le \liminf_{n \to \infty} \frac{\kappa_n(x)}{n}.$$

Monks and Yazinski define another extension of T, namely  $\xi: \mathbb{Z}_2 \to \mathbb{Z}_2$  as

$$\xi(x) = \begin{cases} \Omega(x) & x \equiv 1 \pmod{2} \\ \frac{x}{2} & x \equiv 0 \pmod{2} \end{cases}$$

and prove that the 3x + 1 problem is equivalent to having the number one in the  $\xi$ -orbit of every positive.

## 6.4 The Gaussian Integers and $\mathbb{Z}_2[i]$

Joseph[38](1998) extends T further to  $Z_2[i]$ , defining  $\tilde{T}$  as

$$\tilde{T}(\alpha) = \begin{cases} \alpha/2, & \text{if } \alpha \in [0] \\ (3\alpha + 1)/2, & \text{if } \alpha \in [1] \\ (3\alpha + i)/2, & \text{if } \alpha \in [i] \\ (3\alpha + 1 + i)/2, & \text{if } \alpha \in [1 + i] \end{cases}$$

where [x] denotes the equivalence class of x in  $\mathbb{Z}_2[i]/2\mathbb{Z}_2[i]$ . Joseph shows that  $\tilde{T}$  is not conjugate to  $T \times T$  via a  $\mathbb{Z}_2$ -module isomorphism, but is topologically conjugate to  $T \times T$ . Arguing akin to results of the last subsection, Joseph shows that  $\tilde{T}$  is chaotic (in the sense of Devaney). Kucinski[43](2000) studies cycles of Joseph's extension  $\tilde{T}$  restricted to the Gaussian integers  $\mathbb{Z}[i]$ .

#### 6.5 The Real Line $\mathbb{R}$

A further extension of T to the real line  $\mathbb{R}$  is interesting in that it allows tools from the study of iterating continuous maps. In an unpublished paper,

Tempkin[76](1993) studies what is geometrically the simplest such extension: the straight-line extension to the Collatz function C:

$$L(x) = \begin{cases} C(x), & x \in \mathbb{Z} \\ C(\lfloor x \rfloor) + (x - \lfloor x \rfloor)(C(\lceil x \rceil) - C(\lfloor x \rfloor)), & x \notin \mathbb{Z} \end{cases}$$
$$= \begin{cases} -(5n-2)x + n(10n-3), & x \in [2n-1, 2n] \\ (5n+4)x - n(10n+7), & x \in [2n, 2n+1] \end{cases}.$$

Tempkin proves that on each interval [n, n+1], n ∈ Z <sup>+</sup>, L has periodic points of every possible period. Capitalizing on the fact that iterates of piecewise linear functions are piecewise linear, he also shows that every eventually periodic point of L is rational, every rational is either eventually periodic or divergent, and rationals of the form k/5 with k 6≡ 0 mod 5 are divergent.

Tempkin also mentions a smooth extension to C, namely

$$E(x) := \frac{7x+2}{4} + \frac{5x+2}{4}\cos(\pi(x+1))$$

but conducts no specific analysis with it. Chamberland[20](1996) studies a similar extension to T:

$$f(x) := \frac{x}{2}\cos^2\left(\frac{\pi x}{2}\right) + \frac{3x+1}{2}\sin^2\left(\frac{\pi x}{2}\right)$$
$$= x + \frac{1}{4} - \frac{2x+1}{4}\cos(\pi x).$$

Chamberland shows that any cycle on Z <sup>+</sup> must be locally attractive. By also showing that the Schwarzian derivative of f is negative on lR <sup>+</sup>, this implies the long-term dynamics of almost all points coincides with the long-term dynamics of the critical points. One quickly finds that there are two attracting cycles,

$$A_1 := \{1, 2\}, \quad A_2 := \{1.192531907..., 2.138656335...\}.$$

Chamberland conjectures that these are the only two attractive cycles of f on lR <sup>+</sup>. This is equivalent to the 3x + 1 problem. It is also shown that a monitonically increasing divergent orbit exists. Chamberland compactifies the map via the homeomorphism σ(x) = 1/x on [µ1, ∞) (µ<sup>1</sup> is the first positive

Figure 4: Julia set of Chamberland's map extended to the complex plane

fixed point of the map f), yielding a dynamically equivalent map h defined on [0, µ1] as

$$h(x) = \begin{cases} \frac{4x}{4+x-(2+x)\cos(\pi x)}, & x \in (0, \mu_1] \\ 0, & x = 0 \end{cases}$$

.

Lastly, Chamberland makes statements regarding any general extension of f: it must have 3-cycle, a homoclinic orbit (snap-back repeller), and a monotonically increasing divergent trajectory. To illustrate how chaos figures into this extension, Ken Monks replaced x with z in Chamberland's map and numerically generated the filled-in Julia set. A portion of the set is indicated in Figure 4.

In a more recent paper, Dumont and Reiter[28](2003) produce similar results for the real extension

$$f(x) := \frac{1}{2} \left( 3^{\sin^2(\pi x/2)} x + \sin^2(\pi x/2) \right).$$

The authors have produced several other extensions, as well as figures representing stopping times; see Dumont and Reiter[29](2001).

Borovkov and Pfeifer[15](2000) also show that any continuous extension of T has periodic orbits of every period by arguing that the map is turbulent: there exist compact intervals A<sup>1</sup> and A<sup>2</sup> such that A<sup>1</sup> ∪ A<sup>2</sup> = f(A1) ∩ f(A2).

### 6.6 The Complex Plane Cl

Letherman, Schleicher and Wood[50](1999) offer the next refinement of this approach: they extend T to the complex plane with

$$f(z) := \frac{z}{2} + \frac{1}{2} \left( 1 - \cos(\pi z) \right) \left( z + \frac{1}{2} \right) + \frac{1}{\pi} \left( \frac{1}{2} - \cos(\pi z) \right) \sin(\pi z) + h(z) \sin^2(\pi z).$$

Note that the first two terms (with z replaced by x) match Chamberland's extension. The clear dynamic advantage of this new function is that the set of critical points on the real line is exactly ZZ. They improve Chamberland's result by showing that on [n, n + 1], with n ∈ Z <sup>+</sup>, there is a Cantor set of points that diverge monotonically. On the complex plane, Letherman et al. use techniques of complex dynamics to derive results about Fatou components. In particular, they show that no integer is in a Baker domain (domain at infinity). One concludes then that any integer either belongs to a super-attracting periodic orbit or a wandering domain.

# 7 Generalizations of 3x + 1 Dynamics

There have been many investigations of maps which have similar dynamics to T but are not extensions of T. Here one is usually changing the function, as opposed to last section where the space was extended.

Belaga and Mignotte[10](1998) considered the "3x+d" problem, and conjecture that for any odd d ≥ −1 and not divisible by three, all integer orbits enter a finite set (hence every orbit is eventually periodic). Note that the "3x − 1" problem is equivalent to the 3x+1 problem on the negative integers, considered in the previous section.

Another obvious generalization is the class of "qx+1" problems. Steiner[72, 73](1981) extended his cycle results and showed that for q = 5, there is only one non-trivial circuit (13 → 208 → 13), while q = 7 has no non-trivial circuits. Franco and Pomerance[32](1995) showed that if q is a Wieferich number<sup>2</sup> , then some x ∈ Z <sup>+</sup> never iterates to one. Crandall[26](1978) conjectured that this is

<sup>2</sup>An odd integer q is called a Wieferich number if 2 <sup>l</sup>(q) ≡ 1 mod q 2 , where l(q) is the order

true for any odd q ≥ 5. Wirsching[87](1998) offers a heuristic argument using p-adic averages that for q ≥ 5, the qx + 1 problem admits either a divergent trajectory or infinitely-many different periodic orbits.

Mignosi[55](1995) looked at a related generalization, namely

$$T_{\beta}(n) = \begin{cases} \lceil \beta n \rceil & n \equiv 1 \pmod{2} \\ \frac{x}{2} & n \equiv 0 \pmod{2} \end{cases}$$

for any β > 1 and r ∈ lR. The case β = 3/2 is equivalent to T. Mignosi conjectures that for any β > 1, there are finitely many periodic orbits. This is proven for β = √ 2 and a hueristic argument is made that this conjecture holds for almost all β ∈ (1, 2). Brocco[16](1995) modifies the map to

$$T_{\alpha,r}(n) = \begin{cases} \lceil \alpha n + r \rceil & n \equiv 1 \pmod{2} \\ \frac{x}{2} & n \equiv 0 \pmod{2} \end{cases}$$

for 1 < α < 2. He shows for his map that the Mignosi's conjecture is false if the interval ((r − 1)/(α − 1), r/(α − 1)) contains an odd integer and α is a Salem number or a PV number<sup>3</sup> .

Matthews and Watts[52, 53](1984,1985) deal with multiple-branched maps of the form

$$T(x) := \frac{m_i x - r_i}{d}$$
, if  $x \equiv i \mod d$ 

where d ≥ 2 is an integer, m0, m1, . . . , md−<sup>1</sup> are non-zero integers, and r0, r1, rd−<sup>1</sup> ∈ Z such that r<sup>i</sup> ≡ im<sup>i</sup> mod d. They mirror their earlier results (seen in the last section) by extending this map to the ring of d-adic integers and show it is measure-preserving with respect to the Haar measure. Information about divergent trajectories may be found in Leigh[49](1986) and Buttsworth and Matthews[18](1990). Ergodic properties of these maps has been studied by Venturini[80, 82, 83](1982,1992,1997). An encapsulating result of [83](1997) of 2 in the multiplicative group (ZZ/qZZ). Wiefereich numbers have density one in the odd numbers.

<sup>3</sup>A Salem number is a real algebraic number greater than 1 all of whose conjugates z satisfy |z| ≤ 1, with at least one conjugate satisfying |z| = 1. A Pisot-Vijayaraghavan (PV) number is a real algebraic number greater than 1 all of whose conjugates z satisfy |z| < 1.

essentially claims that the condition |m0m<sup>1</sup> · · · md−1| < 1 gives "converging" behavior, while divergent orbits may occur if |m0m<sup>1</sup> · · · md−1| > 1. A special class of these maps – known as Hasse functions, which are "closer" to the 3x+1 map T – have been studied by Allouche[1](1979), Heppner[37](1978), Garcia and Tal[33](1999) and M¨oller[56](1978), with similar results. A recent survey of these generalized mappings – with many examples – has been written by Matthews[54](2002).

Seemingly farther removed from the 3x + 1 problem are results due to Stolarsky[74](1998) who completely solves a problem of "similar appearance." First, recall Beatty's Theorem which states that if α, β > 1 are irrational and satisfy 1/α + 1/β = 1, then the sets

$$A = \{ \lfloor n\alpha \rfloor : n \in \mathbf{Z}^+ \}, \ B = \{ \lfloor n\beta \rfloor : n \in \mathbf{Z}^+ \}$$

form a partition of Z <sup>+</sup>. If α = φ := (1 + √ 5)/2, we have β = φ <sup>2</sup> = (3 + √ 5)/2. Stolarsky considers the map

$$f(m) = \begin{cases} \lceil \lceil \frac{m}{\phi^2} \rceil \phi^2 \rceil + 1, & m \in A \\ \lceil \frac{m}{\phi^2} \rceil, & m \in B \end{cases}.$$

He proves that f admits a unique periodic orbit, namely {3, 7}. Defining b(n) = bnβc, the set {b (k) (3) : k ∈ Z <sup>+</sup>} – which has density zero – characterizes the eventually periodic points. All other positive integers have divergent orbits. The symbolic dynamics are simple: any trajectory has an itinerary of either Bl (AB)<sup>∞</sup> or B<sup>l</sup> (AB) <sup>k</sup>A<sup>∞</sup> for some integers k, <sup>l</sup> <sup>≥</sup> 0.

## 8 Miscellaneous

Margenstern and Matiyasevich[51](1999) have encoded the 3x + 1 problem as a logical problem using one universal quantifier and several existential quantifiers. Specifically, they showed that T (m) (2a) = b for some m ∈ Z <sup>+</sup> if and only if there exist w, p, r, s ∈ Z <sup>+</sup> such that a, <sup>b</sup> <sup>≤</sup> <sup>w</sup> and

$$\left(\begin{array}{c} 4(w+1)(p+r)+1\\ p+r \end{array}\right) \left(\begin{array}{c} pw\\ s \end{array}\right) \left(\begin{array}{c} rw\\ t \end{array}\right) \quad \times$$

$$\begin{pmatrix} 2w+1 \\ w \end{pmatrix} \begin{pmatrix} 2s+2t+r+b((4w+3)(p+r)+1) \\ 3a+(4w+4)(3t+2r+s) \end{pmatrix} \times \begin{pmatrix} p+r \\ p \end{pmatrix} \begin{pmatrix} 3a+(4w+4)(3t+2r+s) \\ 2s+2t+r+b((4w+3)(p+r)+1) \end{pmatrix} \equiv 1 \mod 2.$$

Gluck and Taylor[34](2002) have studied another "global statistic" besides the total stopping time function  $\sigma_{\infty}(n)$ . If  $\sigma_{\infty}(a_1) = p$  under the map C, the authors define a function<sup>4</sup> A as

$$A(a_1) = \frac{a_1 a_2 + a_2 a_3 + \dots + a_p a_1}{a_1^2 + a_2^2 + \dots + a_p^2}.$$

where  $a_2, a_3, \ldots, a_p$  are the consecutive C-iterates of  $a_1$ . For any odd m > 3, they show that

$$\frac{9}{13} < A(m) < \frac{5}{7}.$$

Moreover, these bounds are sharp since

$$\lim_{n \to \infty} A\left(\frac{4^n - 1}{3}\right) = \frac{9}{13}$$

and

$$\lim_{k \to \infty} A\left(\frac{2^k(2^{3^{k-1}}+1)}{3^k}\right) = \frac{5}{7}.$$

Gluck and Taylor also produce a normalized histogram of A for values between  $2^{20}$  and  $2^{20}+20001$ , and its randomized counterpart. These two histograms bear a resemblance, hinting at the stochastic/probabilistic approach to this problem.

**Acknowledgement:** The author is grateful to Jeff Lagarias and Ken Monks for sharing some the most recent developments on this problem, and to Ken Monks and Toni Guillamon i Grabolosa for many helpful suggestions.

# References

 J.-P. Allouche. Sur la conjecture de "Syracuse-Kakutani-Collatz". Séminaire de Théorie des Nombres, 1978–1979, Exp. No. 9, 15 pp., CNRS, Talence, 1979.

 $<sup>^4</sup>$ Gluck and Taylor used the symbol C for their new function; to avoid confusion with the Collatz function C, I am using the symbol A.

- [2] J.M. Amigo. Accelerated Collatz Dynamics. Centre de Recerca Matem`atica preprint, no. 474, July 2001.
- [3] P. Andaloro. On total stopping times under 3x + 1 iteration. Fibonacci Quarterly, 38, (2000), 73–78.
- [4] P. Andaloro. The 3x + 1 problem and directed graphs. Fibonacci Quarterly, 40(1), (2002), 43–54.
- [5] S. Andrei, M. Kudlek and R.S. Niculescu. Some Results on the Collatz Problem. Acta Informatica , 37(2), (2000), 145–160.
- [6] D. Applegate and J. Lagarias. Density Bounds for the 3x + 1 Problem. I. Tree-search method. Mathematics of Computation, 64, (1995), 411–426.
- [7] D. Applegate and J. Lagarias. Density Bounds for the 3x + 1 Problem. II. Krasikov-Inequalities. Mathematics of Computation, 64, (1995), 427–438.
- [8] D. Applegate and J. Lagarias. The Distribution of 3x + 1 Trees. Experimental Mathematics, 4(3), (1995), 193–209.
- [9] D. Applegate and J. Lagarias. Lower Bounds for the Total Stopping Time of 3x + 1 Iterates. Mathematics of Computation, 72(242), (2002), 1035–1049.
- [10] E. Belaga and M. Mignotte. Embedding the 3x + 1 Conjecture in a 3x + d Context. Experimental Mathematics, 7(2), (1998), 145–151.
- [11] D. Bernstein. A Non-iterative 2-adic Statement of the 3N +1 Conjecture . Proceedings of the American Mathematical Society, 121, (1994), 405–408.
- [12] D. Bernstein and J. Lagarias. The 3x + 1 Conjugacy Map. Canadian Journal of Mathematics, 48, (1996), 1154–169.
- [13] R. Blecksmith, M. McCallum and J. Selfridge. 3-Smooth Representations of Integers. American Mathematical Monthly, 105(6), (1998), 529–543.
- [14] C. B¨ohm and G. Sontacchi. On the Existence of Cycles of given Length in Integer Sequences like xn+1 = xn/2 if x<sup>n</sup> even, and xn+1 = 3x<sup>n</sup> + 1 otherwise. Atti della Accademia Nazionale dei Lincei. Rendiconti. Classe di Scienze Fisiche, Matematiche e Naturali. Serie VIII , 64, (1978), 260–264.
- [15] K. Borovkov and D. Pfeifer. Estimates for the Syracuse Problem via a Probabilistic Model. Theory Probab. Appl., 45, (2000), 300–310.

- [16] S. Brocco. A note on Mignosi's generalization of the (3X + 1)-problem. Journal of Number Theory, 52(2), (1995), 173–178.
- [17] T. Brox. Collatz Cycles with Few Descents. Acta Arithmetica, 92(2), (2000), 181–188.
- [18] R. Buttsworth and K. Matthews. On some Markov matrices arising from the generalized Collatz mapping . Acta Arithmetica, 55(1), (1990), 43–57.
- [19] C. Cadogan. A Note on the 3x + 1 Problem. Caribbean Journal of Mathematics, 3, (1984), 67–72.
- [20] M. Chamberland. A Continuous Extension of the 3x + 1 Problem to the Real Line. Dynamics of Continuous, Discrete and Impulsive Systems, 2, (1996), 495–509.
- [21] M. Chamberland. Announced at the "Roundatable Discussion", International Conference on the Collatz Problem and Related Topics, August 5-6, 1999, Katholische Universit¨at Eichst¨att, Germany .
- [22] B. Chisala. Cycles in Collatz Sequences. Publicationes Mathematicae Debrecen, 45, (1994), 35–39.
- [23] K. Conrow. http : //www − personal.ksu.edu/~ kconrow/gentrees.html.
- [24] J. Conway. Unpredictable Iterations. Proceedings of the Number Theory Conference (University of Colorado, Boulder), (1972), 49–52.
- [25] J. Conway. FRACTRAN: A Simple Universal Programming Language for Arithmetic. Open Problems in Communication and Computation (Ed. T.M. Cover and B. Gopinath), Springer, New York, (1987), 4–26.
- [26] R.E. Crandall. On the "3x + 1" Problem. Mathematics of Computation, 32, (1978), 1281–1292.
- [27] J. Davison. Some Comments on an Iteration Problem. Proceedings of the Sixth Manitoba Conference on Numerical Mathematics , (1976), 155–159.
- [28] J. Dumont and C. Reiter. Real Dynamics Of A 3-Power Extension Of The 3x + 1 Function. Dynamics of Continuous, Discrete and Impulsive Systems, (2003), to appear.
- [29] J. Dumont and C. Reiter. Visualizing Generalized 3x+1 Function Dynamics. Computers & Graphics, 25(5), (2001), 883–898.
- [30] S. Eliahou. The 3x + 1 Problem: New Lower Bounds on Nontrivial Cycle Lengths. Discrete Mathematics, 118, (1993), 45–56.

- [31] C.J. Everett. Iteration of the Number-Theoretic Function f(2n) = n, f(2n+1) = 3n+2. Advances in Mathematics, 25, (1977), 42–45.
- [32] Z. Franco and C. Pomerance. On a Conjecture of Crandall concerning the qx + 1 Problem. Mathematics of Computation, 64(211), (1995), 1333–1336.
- [33] M. Garcia and F. Tal. A Note on the Generalized 3n + 1 Problem. Acta Arithmetica, 90(3), (1999), 245–250.
- [34] D. Gluck and B. Taylor. A New Statistic for the 3x + 1 Problem. Proceedings of the American Mathematical Society, 130(5), (2002), 1293–1301.
- [35] L. Halbeisen and N. Hungerbuhler. ¨ Optimal Bounds for the Length of Rational Collatz Cycles. Acta Arithmetica, 78(3), (1997), 227–239.
- [36] G. Hedlund. Endomorphisms and Automorphisms of the Shift Dynamical System. Mathematical Systems Theory, 3, (1969), 320–375.
- [37] E. Heppner. Eine Bemerkung zum Hasse-Syracuse Algorithmus. Archiv der Mathematik, 31(3), (1978), 317–320.
- [38] J. Joseph. A Chaotic Extension of the 3x + 1 Function to Z2[i]. Fibonacci Quarterly, 36(4), (1998), 309–316.
- [39] I. Korec. A Density Estimate for the 3x + 1 Problem. Mathematica Slovaca, 44(1), (1994), 85–89.
- [40] I. Korec and S. ˇ Zn´am. A Note on the 3x+1 Problem. American Mathematical Monthly, 94, (1987), 771–772.
- [41] I. Krasikov. How many numbers satisfy the 3X + 1 conjecture? International Journal of Mathematics and Mathematical Sciences , 12, (1989), 791–796.
- [42] I. Krasikov and J. Lagarias. Bounds for the 3x+1 Problem using Difference Inequalities. arXiv:math.NT/0205002 v1, April 30, 2002.
- [43] G. Kucinski. Cycles of the 3x + 1 Map on the Gaussian Integers. Preprint dated May, 2000.
- [44] J. Kuttler. On the 3x + 1 Problem. Advances in Applied Mathematics, 15, (1994), 183–185.
- [45] J. Lagarias. The 3x + 1 Problem and its Generalizations. American Mathematical Monthly, 92, (1985), 1–23. Available online at www.cecm.sfu.ca/organics/papers.

- [46] J. Lagarias. The Set of Rational Cycles for the 3x + 1 Problem. Acta Arithmetica, 56, (1990), 33–53.
- [47] J. Lagarias and A. Weiss. The 3x + 1 Problem; Two Stochastic Models. Annals of Applied Probability, 2, (1992), 229–261.
- [48] J. Lagarias. 3x + 1 Problem Annotated Bibliography. http://www.research.att.com/ ˜ jcl/doc/3x+1bib.ps, July 26, 1998.
- [49] G.M. Leigh. A Markov process underlying the generalized Syracuse algorithm. Acta Arithmetica, 46(2), (1986), 125–143.
- [50] S. Letherman, D. Schleicher, and R. Wood. The 3n + 1-Problem and Holomorphic Dynamics. Experimental Mathematics, 8(3), (1999), 241–251.
- [51] M. Margenstern and Y. Matiyasevich. A binomial representation of the 3x + 1 problem. Acta Arithmetica, 91(4), (1999), 367–378.
- [52] K. Matthews and A.M. Watts. A Generalization of Hasse's Generalization of the Syracuse Algorithm. Acta Arithmetica, 43(2), (1984), 167–175.
- [53] K. Matthews and A.M. Watts. A Markov Approach to the generalized Syracuse Algorithm. Acta Arithmetica, 45(1), (1985), 29–42.
- [54] K. Matthews. http : //www.maths.uq.edu.au/~ krm, August 15, 2002.
- [55] F. Mignosi. On a generalization of the 3x + 1 problem. Journal of Number Theory, 55(1), (1995), 28–45.
- [56] H. M¨oller. Ub¨ er Hasses Verallgemeinerung des Syracuse-Algorithmus (Kakutanis Problem). Acta Arithmetica, 34(3), (1978), 219–226.
- [57] K. Monks. 3x + 1 Minus the +. Discrete Mathematics and Theoretical Computer Science, 5(1), (2002), 47–54.
- [58] K. Monks and J. Yazinski. The Autoconjugacy of the 3x + 1 Function. Discrete Mathematics, to appear.
- [59] H. Muller. ¨ Das '3n + 1' Problem. Mitteilungen der Mathematischen Gesellschaft in Hamburg, 12, (1991), 231–251.
- [60] H. Muller. ¨ Ub¨ er eine Klasse 2-adischer Funktionen im Zusammenhang mit dem '3x+1'- Problem. Abhandlungen aus dem Mathematischen Seminar der Universit¨at Hamburg , 64, (1994), 293–302.

- [61] T. Oliveira e Silva. Maximum excursion and stopping time record-holders for the 3x + 1 problem: computational results. Mathematics of Computation, 68(225), (1999), 371–384.
- [62] T. Oliveira e Silva. http : //www.ieeta.pt/~ tos/3x + 1.html.
- [63] S. Puddu. The Syracuse Problem (spanish). Notas de la Sociedad de Matemtica de Chile , 5, (1986), 199-200.
- [64] D. Rawsthorne. Imitation of an Iteration. Mathematics Magazine, 58, (1985), 172–176.
- [65] E. Roosendaal. http : //personal.computrain.nl/eric/wondrous/.
- [66] O. Rozier. D´emonstration de l'absense de cycles d'une certain forme pour le Probl`eme de Syracuse. Singularit´e, 1, (1990), 9–12.
- [67] J. Sander. On the (3N + 1)-Conjecture. Acta Arithmetica, 55, (1990), 241–248.
- [68] B. Seifert. On the Arithmetic of Cycles for the Collatz-Hasse ('Syracuse') Problem. Discrete Mathematics, 68, (1988), 293–298.
- [69] D. Shanks. Comments on Problem 63-13. SIAM Review, 7, (1965), 284–286.
- [70] Y. Sinai. Statistical (3x+1) Problem. Communications on Pure and Applied Mathematics, 56(7), (2003), 1016–1028.
- [71] R. Steiner. A Theorem on the Syracuse Problem. Proceedings of the Seventh Manitoba Conference on Numerical Mathematics and Computing , (1977), 553–559.
- [72] R. Steiner. On the "QX + 1 problem", Q odd. Fibonacci Quarterly, 19(3), (1981), 285–288.
- [73] R. Steiner. On the "QX + 1 problem", Q odd. II. Fibonacci Quarterly, 19(4), (1981), 293–296.
- [74] K. Stolarsky. A Prelude to the 3x + 1 Problem. Journal of Difference Equations and Applications, 4, (1998), 451–461.
- [75] J. Tempkin and S. Arteaga. Inequalities Involving the Period of a Nontrivial Cycle of the 3n + 1 Problem. Draft of Circa October 3, 1997.
- [76] J. Tempkin. Some Properties of Continuous Extensions of the Collatz Function. Draft of Circa October 5, 1993.
- [77] R. Terras. A Stopping Time Problem on the Positive Integers. Acta Arithmetica, 30, (1976), 241–252.

- [78] R. Terras. On the Existence of a Density. Acta Arithmetica, 35, (1979), 101–102.
- [79] T. Urvoy. Regularity of congruential graphs. Mathematical foundations of computer science 2000 (Bratislava), 680–689, Lecture Notes in Computer Science, 1893, Springer, Berlin, (2000), see also http : //www.irisa.fr/galion/turvoy/ .
- [80] G. Venturini. Behavior of the iterations of some numerical functions. (Italian). Istituto Lombardo. Accademia di Scienze e Lettere. Rendiconti. Scienze Matematiche e Applicazioni. A , 116, (1982), 115–130.
- [81] G. Venturini. On the 3x + 1 problem. Advances in Applied Mathematics, 10(3), (1989), 344–347.
- [82] G. Venturini. Iterates of number-theoretic functions with periodic rational coefficients (generalization of the 3x + 1 problem). Studies in Applied Mathematics, 86(3), (1992), 185–218.
- [83] G. Venturini. On a generalization of the 3x + 1 problem. Advances in Applied Mathematics, 19(3), (1997), 295–305.
- [84] S. Wagon. The Collatz Problem. Mathematical Intelligencer, 7(1), (1985), 72–76.
- [85] G. Wirsching. An Improved Estimate concerning 3n + 1 Predecessor Sets. Acta Arithmetica, 63, (1993), 205–210.
- [86] G. Wirsching. A Markov Chain underlying the Backward Syracuse Algorithm. Revue Roumaine de Math´ematiques Pures et Appliqu´ees, 39, (1994), 915–926.
- [87] G. Wirsching. The Dynamical System Generated by the 3n + 1 Function. Springer, Heidelberg, (1998)
- [88] Z.H. Yang. An Equivalent Set for the 3x+1 Conjecture. Journal of South China Normal University, Natural Science Edition, no.2, (1998), 66–68.
- [89] R. Zarnowski. Generalized Inverses and the Total Stopping Times of Collatz Sequences. Linear and Multilinear Algebra, 49(2), (2001), 115–130.