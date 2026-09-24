# THE AUTOCONJUGACY OF THE $3x + 1$ FUNCTION

KENNETH G. MONKS AND JONATHAN YAZINSKI

ABSTRACT. The  $3x + 1$  map  $T$  is defined on the 2-adic integers by  $T(x) = x/2$  for even  $x$  and  $T(x) = (3x + 1)/2$  for odd  $x$  and the  $3x + 1$  conjecture states that the  $T$ -orbit of any positive integer contains 1. We define and study properties of the unique nontrivial autoconjugacy  $\Omega$  of  $T$ . This autoconjugacy sends  $x$  to the unique 2-adic integer whose parity vector is the one's complement of the parity vector of  $x$ . We prove that if  $\Omega$  maps rational numbers to rational numbers then there are no divergent  $T$ -orbits of positive integers. The map  $\Omega$  is then used to restate the  $3x + 1$  conjecture in a parity neutral form. We derive a necessary and sufficient condition for a cycle to be self conjugate and show that self conjugate cycles contain only positive elements. It is then shown that the only self-conjugate cycle of integers is  $\{1, 2\}$ . Finally, we prove that for any rational 2-adic integer  $x$ ,  $\lim_{\frac{\kappa_n(x)}{n}} + \lim_{\frac{\kappa_n(\Omega(x))}{n}} = 1$  where  $\kappa_n(x)$  is the number of ones in the first  $n$  digits of the parity vector of  $x$ , and we use this along with generalizations of known restrictions on  $\lim_{\frac{\kappa_n(x)}{n}}$  to prove most of the results in the paper.

## 1. INTRODUCTION

Let  $X$  be a topological space,  $f, g : X \rightarrow X$ , and  $x \in X$ . The  $f$ -orbit of  $x$  is the infinite sequence

$$x, f(x), f^2(x), f^3(x), \dots$$

where  $f^k = f \circ f^{k-1}$  for all  $k \geq 1$  and  $f^0$  is the identity map. Define  $\mathcal{O}_f(x) = \{f^k(x) : k \in \mathbb{N}\}$ . The  $f$ -orbit of  $x$ ,  $x$  itself, and  $\mathcal{O}_f(x)$  are all said to be *eventually cyclic* if  $\mathcal{O}_f(x)$  is finite and *divergent* otherwise. If  $f^k(x) = x$  for some  $k \geq 1$  then  $\mathcal{O}_f(x)$  is called an  $f$ -cycle and in this case we say  $x$  is *cyclic*. Maps  $f$  and  $g$  are *conjugate with conjugacy*  $h$  if and only if there exists a bijective homeomorphism  $h : X \rightarrow X$  such that  $g \circ h = h \circ f$ . Conjugacy is an equivalence relation on the set of maps from  $X$  to  $X$ . The set of autoconjugacies of  $f$  forms a group under composition called  $\text{Aut}(f)$ .

Let  $\mathbb{Z}_2$  denote the ring of 2-adic integers and define  $T : \mathbb{Z}_2 \rightarrow \mathbb{Z}_2$  by

$$T(x) = \begin{cases} \frac{x}{2} & \text{if } x \text{ is even} \\ \frac{3x+1}{2} & \text{if } x \text{ is odd.} \end{cases}$$

In this terminology we have the famous

**3x + 1 Conjecture:** The  $T$ -orbit of any positive integer contains 1.

The *shift map*,  $\sigma : \mathbb{Z}_2 \rightarrow \mathbb{Z}_2$ , is defined by

$$\sigma(x) = \begin{cases} \frac{x}{2} & \text{if } x \text{ is even} \\ \frac{x-1}{2} & \text{if } x \text{ is odd.} \end{cases}$$

*Date:* July 10, 2002.

*1991 Mathematics Subject Classification.* Primary 11B75 .

*Key words and phrases.* 3x+1 problem, conjugacy, Collatz problem.

Lagarias [4] proved that  $T$  is conjugate to  $\sigma$  with conjugacy *the parity vector map*<sup>1</sup>  $\Phi^{-1} : \mathbb{Z}_2 \rightarrow \mathbb{Z}_2$  defined by  $\Phi^{-1}(x) = \sum_{k=0}^{\infty} (T^k(x) \bmod 2) \cdot 2^k$  where

$$a \bmod 2 = \begin{cases} 0 & \text{if } a \text{ is even} \\ 1 & \text{if } a \text{ is odd} \end{cases}.$$

If  $x \in \mathbb{Z}_2$  then  $\Phi^{-1}(x)$  is called the *parity vector* of  $x$ . Bernstein [1] gives an explicit formula for the inverse conjugacy  $\Phi$ , namely,

$$(1.1) \quad \Phi(2^{d_0} + 2^{d_1} + 2^{d_2} + \dots) = - \sum_i \frac{1}{3^{i+1}} 2^{d_i}$$

whenever  $0 \leq d_0 < d_1 < d_2 < \dots$  is a finite or infinite sequence of natural numbers.

Hedlund [6] proved that  $\text{Aut}(\sigma) = \{id, V\}$  with respect to the standard 2-adic metric topology where  $id$  is the identity map and  $V(x) = -1 - x$ . If we define

$$\boxed{\Omega := \Phi \circ V \circ \Phi^{-1}}$$

it follows immediately that

$$\text{Aut}(T) = \{id, \Omega\}.$$

Thus  $\Omega$  is the unique nontrivial autoconjugacy of the  $3x+1$  map. Hence  $\Omega \circ T = T \circ \Omega$  and  $\Omega^2 = id$ .

The purpose of this paper is to describe some relationships between the map  $\Omega$  and the  $3x+1$  problem. In the next section we state our main results and illustrate their implications without proof. In Section 3 we provide some background on the qualitative behavior of the  $T$ -orbits of rational 2-adic integers. The proofs of theorems stated in Section 2 are then provided in Section 4.

## 2. MAIN RESULTS

Let  $x \in \mathbb{Z}_2$ . It can be expressed uniquely as a 0,1-valued infinite sequence  $x_0 x_1 x_2 x_3 \dots$  where  $x_k = (\sigma^k(x) \bmod 2)$  so that  $x = \sum_{k=0}^{\infty} x_k \cdot 2^k$ . We refer to this sequence as the *binary representation* of  $x$ .

Let  $\mathbb{Q}_{odd}$  be the set of rational numbers which have an odd denominator in reduced fraction form<sup>2</sup>. The elements of  $\mathbb{Q}_{odd}$  are ordered by the usual relation  $<$  on  $\mathbb{Q} \subseteq \mathbb{R}$ . It is well known that  $\mathbb{Q}_{odd}$  is isomorphic to the subring of  $\mathbb{Z}_2$  consisting of those 2-adic integers whose binary representation is eventually periodic, i.e. those which are eventually cyclic for  $\sigma$ . Since  $T$  and  $\sigma$  are conjugate and conjugacies map eventually cyclic points to eventually cyclic points, the parity vector of  $x$  is rational if and only if  $x$  is eventually cyclic for  $T$ . Furthermore, as eventually cyclic elements  $x$  satisfy  $T^k(x) = T^j(x)$  for some  $k, j$  with  $k \neq j$ , they are the root of a linear polynomial with rational coefficients and so must be rational. Thus  $\Phi(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$ .

The binary representations of  $\Phi^{-1}(x)$ ,  $\sigma(x)$ , and  $V(x)$ , can be easily described as follows:  $\Phi^{-1}(x) = y_0 y_1 y_2 y_3 \dots$  where  $y_k = (T^k(x) \bmod 2)$  for all  $k \in \mathbb{N}$ ,  $\sigma(x) = x_1 x_2 x_3 \dots$ , and  $V(x) = x_0^* x_1^* x_2^* x_3^* \dots$  where  $0^* = 1$  and  $1^* = 0$ . Thus the binary representation of  $\Phi^{-1}(x)$  is obtained from the  $T$ -orbit of  $x$  by replacing each term with its value  $\bmod 2$ , the shift map removes the leading binary digit of  $x$ , and  $V$  maps  $x$  to the 2-adic integer whose binary representation is the one's complement of the binary representation of  $x$ .

Consequently the autoconjugacy  $\Omega$  can be thought of in this way:  $\Omega$  maps a 2-adic integer  $x$  to the unique 2-adic integer  $\Omega(x)$  whose parity vector is the one's complement of the parity vector of  $x$ . In other words, all corresponding terms in the  $T$ -orbits of  $x$  and  $\Omega(x)$  have opposite parity.

<sup>1</sup>The map  $\Phi^{-1}$  is called  $Q_\infty$  in [4]

<sup>2</sup> $\mathbb{Q}_{odd}$  is called  $\mathbb{Q}[(2)]$  in [5].

**Example 1.** The  $T$ -orbit of  $-11/3$  is

$$-\frac{11}{3}, \overline{-5, -7, -10}$$

(where the overbar denotes a periodic sequence) and the  $T$ -orbit of  $8/5$  is

$$\frac{8}{5}, \overline{4, 2, 1}$$

Since the corresponding terms of these orbits have opposite parity, by uniqueness we conclude that  $\Omega(-11/3) = 8/5$ .

**Example 2.** Suppose we wish to compute  $\Omega(3)$ . Notice that the  $T$ -orbit of 3 is

$$3, 5, 8, 4, \overline{2, 1}$$

so that  $\Phi^{-1}(3) = 1100\overline{01}$  and its one's complement is  $V \circ \Phi^{-1}(3) = 0011\overline{10}$ . By (1.1) we obtain

$$\Omega(3) = \Phi \circ V \circ \Phi^{-1}(3) = \Phi(0011\overline{10}) = -\frac{4}{9}$$

whose  $T$ -orbit is

$$-\frac{4}{9}, -\frac{2}{9}, -\frac{1}{9}, \frac{1}{3}, \overline{1, 2}.$$

It is well known that the  $3x + 1$  Conjecture is equivalent to the conjunction of the two conjectures:

**Divergent Orbits Conjecture:** No positive integer has a divergent  $T$ -orbit.

**Nontrivial Cycles Conjecture:** The only  $T$ -cycle of positive integers is  $\{1, 2\}$ .

Bernstein and Lagarias [2] have shown that the Divergent Orbits Conjecture is implied by their

**Periodicity Conjecture:**  $\Phi^{-1}(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$ .

Since  $\Phi(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$  and  $V(\mathbb{Q}_{odd}) = \mathbb{Q}_{odd}$ , the Periodicity Conjecture implies that  $\Omega(\mathbb{Q}_{odd}) = \Phi \circ V \circ \Phi^{-1}(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$ . For this reason we are led to make the

**Autoconjugacy Conjecture:**  $\Omega(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$ .

Our first result is that the latter two conjectures are equivalent to a strong form of the Divergent Orbits Conjecture.

**Theorem 2.1.** The following are equivalent.

(a) The Periodicity Conjecture.

(b) The Autoconjugacy Conjecture.

(c) No rational 2-adic integer has a divergent  $T$ -orbit.

Furthermore, the statement  $\Omega(\mathbb{Z}^+) \subseteq \mathbb{Q}_{odd}$  is equivalent to the Divergent Orbits Conjecture.

Thus in particular, the Autoconjugacy Conjecture implies the Divergent Orbits Conjecture, i.e. if  $\Omega(x)$  is rational for every rational 2-adic integer  $x$  then there are no divergent  $T$ -orbits of positive integers.

It is also possible to restate the  $3x + 1$  Conjecture in terms of  $\Omega$ . Define  $\xi : \mathbb{Z}_2 \rightarrow \mathbb{Z}_2$  by

$$\xi(x) = \begin{cases} \frac{x}{2} & \text{if } x \text{ is even} \\ \Omega(x) & \text{if } x \text{ is odd} \end{cases}$$

for all  $x \in \mathbb{Z}_2$ .

Also define a relation  $\sim$  on  $\mathbb{Z}_2$  by

$$x \sim y \Leftrightarrow (x = y \text{ or } x = \Omega(y))$$

for all  $x, y \in \mathbb{Z}_2$ . It is easy to verify that  $\sim$  is an equivalence relation on  $\mathbb{Z}_2$  and that

$$\mathbb{Z}_2/\sim = \{\{x, \Omega(x)\} : x \in \mathbb{Z}_2 \text{ and } x \text{ is odd}\}$$

i.e. the equivalence classes are two element sets containing one odd 2-adic integer and one even 2-adic integer that are  $\Omega$ -conjugates of each other. For example,  $\{-11/3, 8/5\}$  is one such equivalence class (see Example 1). We write  $[x]$  as an abbreviation for  $\{x, \Omega(x)\}$ , i.e.  $[x]$  denotes the equivalence class of  $x$ . For example,  $\Omega(1) = 2$  so that we have  $[1] = \{1, 2\} = [2]$ . Since  $\Omega(T(x)) = T(\Omega(x))$ , the map  $T$  induces a well defined map  $\Psi : \mathbb{Z}_2/\sim \rightarrow \mathbb{Z}_2/\sim$  by  $\Psi([x]) = [T(x)]$  for all  $x \in \mathbb{Z}_2$ .

We can restate the  $3x + 1$  Conjecture in terms of both  $\xi$  and the induced map  $\Psi$ .

**Theorem 2.2.** *The following are equivalent.*

- (a) *The  $T$ -orbit of any positive integer contains 1.*
- (b) *The  $\xi$ -orbit of any positive integer contains 1.*
- (c) *The  $\Psi$ -orbit of the class of any positive integer contains  $[1]$ .*

Define  $T_0(x) = x/2$  and  $T_1(x) = (3x + 1)/2$  so that

$$T(x) = \begin{cases} T_0(x) & \text{if } x \text{ is even} \\ T_1(x) & \text{if } x \text{ is odd.} \end{cases}$$

In this notation Theorem 2.2 (b) says that we can replace  $T_1$  by  $\Omega$  in the definition of  $T$ , and an equivalent conjecture is obtained.

**Example 3.** *The  $T$ -orbit of 3 is*

$$3, 5, 8, 4, \overline{2, 1}$$

while the  $\xi$ -orbit of 3 is

$$3, -4/9, -2/9, -1/9, 8, 4, \overline{2, 1}$$

and the  $\Psi$ -orbit of  $[3]$  is

$$\left\{3, -\frac{4}{9}\right\}, \left\{-\frac{2}{9}, 5\right\}, \left\{-\frac{1}{9}, 8\right\}, \left\{4, \frac{1}{3}\right\}, \overline{\{2, 1\}}$$

The map  $\Psi$  is a *parity neutral* version of the  $3x + 1$  map in the following sense. Let  $z \in \mathbb{Z}_2/\sim$ . Then  $z = \{a, b\}$  for some  $a, b \in \mathbb{Z}_2$  with  $a$  even and  $b$  odd. Hence  $\Psi(z) = \{T_0(a), T_1(b)\}$ . Consequently each iteration of  $\Psi$  uses both branches of the  $3x + 1$  map simultaneously. Thus  $\Psi$  completely eliminates parity considerations but at the same time encodes the essential dynamics of  $T$  in the sense of Theorem 2.2.

In light of Theorems 2.1 and 2.2 we would very much like to understand the properties of the map  $\Omega$ . In particular it would be quite valuable to have an explicit formula for the binary representation of  $\Omega(x)$  in terms of the binary representation of  $x$ . Still, there are some properties of  $\Omega$  which can be obtained without an explicit formula.

Since a conjugacy preserves cycles,  $\Omega$  maps any cycle to another cycle. We say that a  $T$ -cycle  $C$  is *self conjugate* if  $\Omega(C) = C$ . For example,  $\{1, 2\}$  is a self-conjugate  $T$ -cycle. We can determine all self-conjugate  $T$ -cycles by describing their parity vectors.

**Theorem 2.3.** *A  $T$ -cycle  $C$  is self conjugate if and only if  $C = \mathcal{O}_T(x)$  where*

$$x = \Phi(v_0 v_1 \cdots v_k v_0^* v_1^* \cdots v_k^*)$$

for some  $v_0, v_1, \dots, v_k \in \{0, 1\}$ .

**Example 4.** To illustrate the theorem, start with any finite binary sequence, e.g. 11, and catenate its one's complement:

$$111^*1^* = 1100.$$

Extend this to a periodic sequence,  $\overline{1100}$ , and compute  $x = \Phi(\overline{1100}) = 5/7$  by (1.1). Then by Theorem 2.3 the  $T$ -orbit of  $5/7$  is self conjugate. Indeed  $\mathcal{O}_T(\frac{5}{7}) = \{\frac{5}{7}, \frac{11}{7}, \frac{20}{7}, \frac{10}{7}\}$  and  $\Omega(5/7) = 20/7$ . Table 1 lists all self conjugate cycles having ten elements or less.

Table 1: Self Conjugate  $T$ -cycles with ten elements or less

| Table 1: Self Conjugate $T$ -cycles with ten elements or less                                                                  |                                                                                                                                                                                        |
|--------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| $\{1, 2\}$                                                                                                                     | $\{ \frac{13}{35}, \frac{37}{35}, \frac{73}{35}, \frac{127}{35}, \frac{208}{35}, \frac{104}{35}, \frac{52}{35}, \frac{26}{35} \}$                                                      |
| $\{ \frac{5}{7}, \frac{11}{7}, \frac{20}{7}, \frac{10}{7} \}$                                                                  | $\{ \frac{211}{781}, \frac{707}{781}, \frac{1451}{781}, \frac{2567}{781}, \frac{4241}{781}, \frac{6752}{781}, \frac{3376}{781}, \frac{1688}{781}, \frac{844}{781}, \frac{422}{781} \}$ |
| $\{ \frac{19}{37}, \frac{47}{37}, \frac{89}{37}, \frac{152}{37}, \frac{76}{37}, \frac{38}{37} \}$                              | $\{ \frac{373}{781}, \frac{950}{781}, \frac{475}{781}, \frac{1103}{781}, \frac{2045}{781}, \frac{3458}{781}, \frac{1729}{781}, \frac{2984}{781}, \frac{1492}{781}, \frac{746}{781} \}$ |
| $\{ \frac{17}{25}, \frac{38}{25}, \frac{19}{25}, \frac{41}{25}, \frac{74}{25}, \frac{37}{25}, \frac{68}{25}, \frac{34}{25} \}$ | $\{ \frac{383}{781}, \frac{965}{781}, \frac{1838}{781}, \frac{919}{781}, \frac{1769}{781}, \frac{3044}{781}, \frac{1522}{781}, \frac{761}{781}, \frac{1532}{781}, \frac{766}{781} \}$  |

One immediate consequence of Theorem 2.3 is that any self conjugate cycle must have an even number of elements. Notice also that all of the cycles listed in Table 1 contain only positive elements. This is not a coincidence as indicated by the following theorem. Let  $\mathbb{Q}_{odd}^+ = \mathbb{Q}_{odd} \cap (0 \dots \infty)$ .

**Theorem 2.4.** If  $C$  is a self conjugate  $T$ -cycle then  $C \subseteq \mathbb{Q}_{odd}^+$ , i.e. any self conjugate  $T$ -cycle contains only positive rational entries.

Given that  $\{1, 2\}$  is a self conjugate cycle of positive integers, one might ask if an analogue of the Nontrivial Cycles Conjecture holds for self conjugate cycles. We answer this question in the affirmative with the following theorem.

**Theorem 2.5.** For any self conjugate  $T$ -cycle  $C$ 

$$\min(C) \leq 1 < \max(C).$$

Hence, the only self conjugate  $T$ -cycle of integers is  $\{1, 2\}$ .

In other words, all self conjugate  $T$ -cycles must contain an element that is less than or equal to 1 and another that is greater than 1. Thus if one could show, for example, that any cycle of positive integers must be self-conjugate, it would prove the Nontrivial Cycles Conjecture.

**Example 5.** For the five known integer  $T$ -cycles, the cycles  $\{0\}$  and  $\{-1\}$  are  $\Omega$ -conjugates of each other,  $\{1, 2\}$  is self conjugate, and we have

$$\Omega(\{-5, -7, -10\}) = \{ \frac{4}{5}, \frac{2}{5}, \frac{1}{5} \},$$

and

$$\begin{aligned} & \Omega(\{-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34\}) \\ &= \{ \frac{5296}{1967}, \frac{2648}{1967}, \frac{1324}{1967}, \frac{662}{1967}, \frac{331}{1967}, \frac{1480}{1967}, \frac{740}{1967}, \frac{370}{1967}, \frac{185}{1967}, \frac{1261}{1967}, \frac{2875}{1967} \}. \end{aligned}$$

The key idea behind the proofs of most of these results is that the sizes of the elements in the  $T$ -orbit of a rational number are restricted by the limiting ratio of odd elements to all elements in the finite initial subsequences of the orbit. More precisely, let  $x \in \mathbb{Q}_{odd}$  and  $n \in \mathbb{N}^+$ . Define  $\kappa_n(x) = \sum_{i=0}^{n-1} (T^i(x) \text{ Mod } 2)$ , i.e.  $\kappa_n(x)$  is the number of ones in the first  $n$  digits of the parity vector of  $x$ .<sup>3</sup> Since the parity vector of  $\Omega(x)$  is the one's complement of the parity vector of  $x$ , we have the following obvious but useful relationship

$$(2.1) \quad \kappa_n(x) + \kappa_n(\Omega(x)) = n.$$

<sup>3</sup> $\kappa_n(x)$  is called  $N^*(n)$  in [4].

Dividing this by  $n$  gives us

$$(2.2) \quad \frac{\kappa_n(x)}{n} + \frac{\kappa_n(\Omega(x))}{n} = 1$$

which says that the percentage of ones in the first  $n$  digits of the parity vectors of  $x$  and  $\Omega(x)$  must sum to 1. However, it is easy to see that if  $a_0, a_1, \dots$  is any sequence of rational numbers in  $[0 \dots 1]$  then  $\lim_{n} a_n + \lim_{n} (1 - a_n) = 1$ , so we have

**Theorem 2.6.** *Let  $x \in \mathbb{Z}_2$ . Then*

$$\lim_{n} \frac{\kappa_n(x)}{n} + \lim_{n} \frac{\kappa_n(\Omega(x))}{n} = 1.$$

However, we have restrictions on these percentages for the  $T$ -orbits of rational numbers. For the remainder of the paper “orbits” refers to “ $T$ -orbits” and  $\mathcal{O}(x)$  means  $\mathcal{O}_T(x)$ .

Eliahou [3, Thm 2.1] proved that if  $\mathcal{O}(x)$  is a cycle,  $m = \min \mathcal{O}(x)$ ,  $M = \max \mathcal{O}(x)$ , and  $p = |\mathcal{O}(x)|$  then

$$(2.3) \quad \frac{\ln 2}{\ln\left(3 + \frac{1}{m}\right)} \leq \frac{\kappa_p(x)}{p} \leq \frac{\ln 2}{\ln\left(3 + \frac{1}{M}\right)}.$$

In [4, equation (2.31)] Lagarias states that  $\frac{\ln(2)}{\ln(3)} \leq \lim_{n} \frac{\kappa_n(x)}{n}$  for integers  $x$  whose orbit diverges to  $\pm\infty$ . We will show that this inequality also holds for any divergent  $x \in \mathbb{Q}_{odd}$  as well. The situation can be summarized as follows.

**Theorem 2.7.** *Let  $x \in \mathbb{Q}_{odd}$ .*

(a) *If the orbit of  $x$  is eventually cyclic then  $\lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n}$  exists and*

$$\frac{\ln 2}{\ln\left(3 + \frac{1}{m}\right)} \leq \lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n} \leq \frac{\ln 2}{\ln\left(3 + \frac{1}{M}\right)}$$

where  $m, M$  are the least and greatest cyclic elements in  $\mathcal{O}(x)$ .

(b) *If the orbit of  $x$  is divergent then*

$$\frac{\ln 2}{\ln 3} \leq \lim_{n} \frac{\kappa_n(x)}{n}.$$

Combining this theorem with Theorem 2.6 allows us to prove most of the results in this paper.

Thus a study of the properties of  $\Omega$  reveals some essential features of the  $3x + 1$  map and shows that further investigation of this interesting underlying duality can lead to important conclusions about the  $3x + 1$  problem itself.

### 3. BASIC FACTS ABOUT RATIONAL ORBITS

In this section we derive some useful lemmas that describe the qualitative behavior of the  $T$ -orbits of rational numbers. These facts will be required for the proofs in the next section.

We begin with the elementary fact that  $T$  maps positive rationals to themselves and cannot introduce new factors into the denominator.

**Lemma 3.1.** *Let  $h$  be an odd positive integer. Then*

- (a)  $T\left(\frac{1}{h}\mathbb{Z}\right) \subseteq \frac{1}{h}\mathbb{Z}$ .
- (b)  $T\left(\mathbb{Q}_{odd}^+\right) \subseteq \mathbb{Q}_{odd}^+$ .

**Proof:** (a) Let  $h = 2j + 1$  for some  $j \in \mathbb{N}$ . Let  $x \in T\left(\frac{1}{h}\mathbb{Z}\right)$ . Then  $x = T\left(\frac{a}{h}\right)$  for some  $a \in \mathbb{Z}$ . If  $a$  is even, then  $a = 2k$  for some  $k \in \mathbb{Z}$  and so

$$x = T\left(\frac{a}{h}\right) = T\left(\frac{2k}{h}\right) = \frac{k}{h} \in \frac{1}{h}\mathbb{Z}.$$

If  $a$  is odd then  $a = 2k + 1$  for some  $k \in \mathbb{Z}$  and so

$$\begin{aligned} x = T\left(\frac{a}{h}\right) &= \frac{3\left(\frac{a}{h}\right) + 1}{2} = \frac{3\left(\frac{2k+1}{h}\right) + \frac{h}{h}}{2} = \frac{6k + 3 + h}{2h} \\ &= \frac{6k + 3 + 2j + 1}{2h} = \frac{6k + 2j + 4}{2h} = \frac{3k + j + 2}{h} \in \frac{1}{h}\mathbb{Z}. \end{aligned}$$

So in both cases,  $x \in \frac{1}{h}\mathbb{Z}$ . Thus  $T\left(\frac{1}{h}\mathbb{Z}\right) \subseteq \frac{1}{h}\mathbb{Z}$ .

(b) Let  $x \in T\left(\mathbb{Q}_{odd}^+\right)$ . Then  $x = T(y)$  for some  $y \in \mathbb{Q}_{odd}^+$ . So  $y > 0$  and  $x = y/2$  if  $y$  is even and  $x = \frac{3y+1}{2}$  if  $y$  is odd. Thus  $x > 0$  and  $x \in \mathbb{Q}_{odd}$ , so  $x \in \mathbb{Q}_{odd}^+$ . Hence  $T\left(\mathbb{Q}_{odd}^+\right) \subseteq \mathbb{Q}_{odd}^+$ .

 $\diamond$ 

Thus for any  $x$ , if  $x \in \frac{1}{h}\mathbb{Z}$  (respectively  $\mathbb{Q}_{odd}^+$ ) then  $\mathcal{O}(x) \subseteq \frac{1}{h}\mathbb{Z}$  (respectively  $\mathbb{Q}_{odd}^+$ ). Note that in addition to having  $\mathbb{Q}_{odd} \subseteq \mathbb{Z}_2$  we also have  $\mathbb{Q}_{odd} \subseteq \mathbb{R}$ . Using the previous Lemma it is easy to see that the orbit of a rational number can only have finitely many distinct values in any bounded real interval,  $[a \dots b] := \{x \in \mathbb{R} : a \leq x \leq b\}$ , i.e. we immediately have the following lemma.

**Lemma 3.2.** *Let  $x \in \mathbb{Q}_{odd}$  and  $a, b \in \mathbb{R}$ . Then  $\mathcal{O}(x) \cap [a \dots b]$  is finite.*

Thus the  $T$ -orbit of a rational number cannot have any accumulation points in  $\mathbb{R}$ . From this we immediately obtain the following corollary.

**Corollary 3.3.** *Let  $x \in \mathbb{Q}_{odd}$ .*

- (a)  $\mathcal{O}(x)$  is bounded if and only if the  $T$ -orbit of  $x$  is eventually cyclic.
- (b) If  $\mathcal{O}(x)$  has a lower bound then it has a minimum value.
- (c) If  $\mathcal{O}(x)$  has an upper bound then it has a maximum value.

Lemma 3.1 also allows us to classify the  $T$ -orbits of rational numbers. We say the orbit of  $x$  is *strictly positive* (respectively *strictly nonnegative*, *strictly negative*) if every element of  $\mathcal{O}(x)$  is positive (respectively nonnegative, negative). The following lemma shows that the orbit of every rational number  $x$  is either strictly positive, strictly negative, or eventually strictly nonnegative.

**Lemma 3.4.** *Let  $x \in \mathbb{Q}_{odd}$ .*

- (a) If  $x > 0$  then  $\mathcal{O}(x)$  is strictly positive.
- (b) If  $-1 < x \leq 0$  then  $\mathcal{O}(x)$  is eventually strictly nonnegative.
- (c) If  $\mathcal{O}(x)$  is strictly negative then  $x \leq -1$  and  $\mathcal{O}(x) \subseteq (-\infty \dots -1]$ .

**Proof:** The proof of part (a) follows immediately from Lemma 3.1 (b). Part (c) follows immediately from parts (a) and (b) as it is the only remaining possibility. That leaves us with the task of proving part (b).

Let  $x \in \mathbb{Q}_{odd}$  and  $-1 < x \leq 0$ . If  $x = 0$  the statement is trivially true. Assume  $-1 < x < 0$ . Notice that  $T(0) = 0$  and  $T(-1) = -1$  so that the binary representations of the parity vectors of 0 and  $-1$  are  $\overline{0}$  and  $\overline{1}$  respectively. Thus the  $T$ -orbit of every number other than 0 and  $-1$  contains both odd and even terms, because the parity vector function  $\Phi^{-1}$  is a conjugacy and hence a bijection. We have three cases.

If  $x \in (-\frac{1}{4} \dots 0)$  then  $-\frac{1}{8} < \frac{x}{2} < 0$  and  $\frac{1}{8} < \frac{3x+1}{2}$ . Thus  $T$  maps even numbers in  $(-\frac{1}{4} \dots 0)$  to numbers in  $(-\frac{1}{4} \dots 0)$  and  $T$  maps odd numbers in  $(-\frac{1}{4} \dots 0)$  to a positive number. Since the  $T$ -orbit of  $x$  must contain an odd number, it must also contain a positive number.

On the other hand, if  $x \in (-\frac{1}{2} \dots 0)$  then  $-\frac{1}{4} < \frac{x}{2}$  and  $-\frac{1}{4} < \frac{3x+1}{2}$ . Thus  $T(x) \in (-\frac{1}{4} \dots \infty)$  and so the  $T$ -orbit of  $x$  has a nonnegative element by the previous case.

Finally, if  $x \in (-1 \dots \infty)$  then  $-1 < \frac{3x+1}{2}$  and  $-\frac{1}{2} < \frac{x}{2}$ . Thus  $T$  maps odd numbers greater than  $-1$  to a number greater than  $-1$  and  $T$  maps even numbers greater than  $-1$  to a number greater than  $-\frac{1}{2}$ . Since the  $T$ -orbit of  $x$  must contain an even number, it must also contain a nonnegative number by the previous case.

Thus for any rational  $x > -1$  the  $T$ -orbit of  $x$  contains a nonnegative number. Since 0 is a fixed point and positive numbers map to positive numbers by Lemma 3.1,  $\mathcal{O}(x)$  is eventually strictly nonnegative.

 $\diamond$ 

#### 4. PROOFS OF THEOREMS IN SECTION 2

We now use the results of Section 3 to prove the results stated in Section 2. We first prove Theorem 2.7 and Theorem 2.6 as they are required for some of the other proofs. After that we prove Theorems 2.1, 2.2, 2.3, 2.4, and 2.5 in that order.

**4.1. The Proof of Theorem 2.7.** We break this proof down into a sequence of Lemmas. First we prove the intuitively clear fact that the  $\liminf$  of the sequence formed by taking the ratio of odd elements to all elements in the first  $n$  terms of the orbit of  $x$  will not change if  $x$  is replaced by any  $T$ -iterate of  $x$ .

**Lemma 4.1.** *Let  $x \in \mathbb{Q}_{odd}$ . For any  $j \in \mathbb{N}$ ,*

$$\underline{\lim} \frac{\kappa_n(T^j(x))}{n} = \underline{\lim} \frac{\kappa_n(x)}{n}.$$

**Proof:** Let  $x \in \mathbb{Q}_{odd}$  and  $j \in \mathbb{N}$ . Define  $\omega = \sum_{k=0}^{j-1} (T^k(x) \bmod 2)$  and define  $L_1 = \underline{\lim} \frac{\kappa_n(x)}{n}$  and  $L_2 = \underline{\lim} \frac{\kappa_n(T^j(x))}{n}$ . Note that  $L_1, L_2 \in [0 \dots 1]$  as both sequences are bounded below by 0 and above by 1. Then for  $n > j$ 

$$\begin{aligned} \frac{\kappa_n(x)}{n} &= \frac{\sum_{k=0}^{n-1} (T^k(x) \bmod 2)}{n} \\ &= \frac{\sum_{k=0}^{j-1} (T^k(x) \bmod 2) + \sum_{k=j}^{n-1} (T^k(x) \bmod 2)}{n} \\ &= \frac{\omega}{n} + \frac{\sum_{k=0}^{n-j-1} (T^{j+k}(x) \bmod 2)}{n} \\ &= \frac{\omega}{n} + \left( \frac{n-j}{n} \right) \frac{\kappa_{n-j}(T^j(x))}{n-j}. \end{aligned}$$

Notice  $\frac{\omega}{n} \rightarrow 0$  and  $\frac{n-j}{n} \rightarrow 1$  as  $n \rightarrow \infty$ , so that applying  $\underline{\lim}$  to both sides of this equation proves the result.

 $\diamond$ 

The next Lemma proves an inequality similar to (2.3) for arbitrary positive rational 2-adic integers.

**Lemma 4.2.** *Let  $x \in \mathbb{Q}_{odd}$  with  $\mathcal{O}(x)$  strictly positive and let  $0 < m \leq \min \mathcal{O}(x)$ . Then*

$$\frac{\ln 2}{\ln \left( 3 + \frac{1}{m} \right)} \leq \underline{\lim} \frac{\kappa_n(x)}{n}.$$

**Proof:** Let  $x_0 \in \mathbb{Q}_{odd}$  with  $\mathcal{O}(x_0)$  strictly positive.  $\mathcal{O}(x_0)$  is bounded below by 0 so  $\min \mathcal{O}(x_0)$  exists by Corollary 3.3 (b). Let  $0 < m \leq \min (\mathcal{O}(x_0))$ . Let  $v = \Phi^{-1}(x_0)$  be the parity vector of  $x_0$ . Let  $v = v_0 v_1 v_2 \dots$  be the binary representation of  $v$  where  $v_i \in \{0, 1\}$ . Define maps  $w_0, w_1$  from  $\mathbb{R}$  to itself by  $w_0(x) = T_0(x) = \frac{x}{2}$ , and  $w_1(x) = \left( \frac{3+\frac{1}{m}}{2} \right) x$ . Define  $w \langle 0 \rangle = x_0$  and  $w \langle k \rangle = w_{v_{k-1}} \circ \dots \circ w_{v_0}(x_0)$  for all  $k \in \mathbb{N}^+$ .

For any  $x \in \mathbb{Q}_{odd}$ , if  $m \leq x$  then

$$\begin{aligned} w_1(x) - T_1(x) &= \left( \frac{3 + \frac{1}{m}}{2} \right) x - \frac{3x + 1}{2} \\ &= \frac{1}{2} \frac{(x - m)}{m} \\ &\geq 0. \end{aligned}$$

Thus  $T_1(x) \leq w_1(x)$ . Since  $w_0(x) = T_0(x)$  we have shown

$$(4.1) \quad \forall x \in \mathbb{Q}_{odd}, m \leq x \Rightarrow T_0(x) = w_0(x) \text{ and } T_1(x) \leq w_1(x).$$

We now show that  $w \langle k \rangle \geq T^k(x_0)$  for all  $k \in \mathbb{N}$  by induction on  $k$ . For the base case we note that  $w \langle 0 \rangle = x_0 = T^0(x_0) \geq T^0(x_0)$ . Let  $k \in \mathbb{N}$  and assume that  $w \langle k \rangle \geq T^k(x_0)$ . Then

$$\begin{aligned} w \langle k + 1 \rangle &= w_{v_k}(w \langle k \rangle) \\ &\geq w_{v_k}(T^k(x_0)) \text{ because } w_{v_k} \text{ is an increasing function} \\ &\geq T_{v_k}(T^k(x_0)) \text{ by (4.1) since } T^k(x_0) \geq m \\ &= T^{k+1}(x_0). \end{aligned}$$

So for all  $k \in \mathbb{N}$ ,  $w \langle k \rangle \geq T^k(x_0)$ .

Let  $n \in \mathbb{N}^+$  and define  $\kappa = \kappa_n(x_0)$ . Then we have

$$\begin{aligned} m &\leq T^n(x_0) \\ &\leq w \langle n \rangle \\ &= \left( \frac{3 + \frac{1}{m}}{2} \right)^\kappa \left( \frac{1}{2} \right)^{n-\kappa} x_0 \\ &= \frac{(3 + \frac{1}{m})^\kappa}{2^n} x_0. \end{aligned}$$

Taking logarithms of both sides of this inequality yields

$$\frac{\ln 2}{\ln \left( 3 + \frac{1}{m} \right)} - \omega \frac{1}{n} \leq \frac{\kappa}{n}$$

where  $\omega = \frac{\ln(\frac{x_0}{m})}{\ln(3 + \frac{1}{m})}$ . But  $\omega \frac{1}{n} \rightarrow 0$  as  $n \rightarrow \infty$  so that

$$\forall \varepsilon > 0, \exists N > 0, \forall n > N, \frac{\ln 2}{\ln \left( 3 + \frac{1}{m} \right)} - \varepsilon \leq \frac{\kappa_n(x_0)}{n}$$

Hence  $\frac{\ln 2}{\ln(3 + \frac{1}{m})} \leq \underline{\lim}_{n \rightarrow \infty} \frac{\kappa_n(x_0)}{n}$ .

 $\diamond$ 

Using a similar argument, we can prove an inequality similar to Theorem 2.7 (b) for arbitrary strictly negative orbits.

**Lemma 4.3.** *Let  $x \in \mathbb{Q}_{odd}$  with  $\mathcal{O}(x)$  strictly negative. Then*

$$\frac{\ln 2}{\ln 3} \leq \underline{\lim}_{n \rightarrow \infty} \frac{\kappa_n(x)}{n}.$$

**Proof:** Let  $x_0 \in \mathbb{Q}_{odd}$  with  $\mathcal{O}(x_0)$  strictly negative. Let  $v = \Phi^{-1}(x_0)$  be the parity vector of  $x_0$ . Let  $v = v_0 v_1 v_2 \dots$  be the binary representation of  $v$  where  $v_i \in \{0, 1\}$ . Define maps  $u_0, u_1$  from  $\mathbb{R}$  to itself by  $u_0 = T_0$ , and  $u_1(x) = \frac{3}{2}x$ . Define  $u(\langle 0 \rangle) = x_0$  and  $u(\langle k \rangle) = u_{v_{k-1}} \circ \dots \circ u_{v_0}(x_0)$  for all  $k \in \mathbb{N}^+$ .

For any  $x \in \mathbb{Q}_{odd}$ ,

$$\begin{aligned} T_1(x) - u_1(x) &= \frac{3x+1}{2} - \frac{3}{2}x \\ &= \frac{1}{2} \\ &\geq 0. \end{aligned}$$

Thus  $u_1(x) \leq T_1(x)$ . Since  $u_0(x) = T_0(x)$  we have shown

$$(4.2) \quad \forall x \in \mathbb{Q}_{odd}, u_0(x) = T_0(x) \text{ and } u_1(x) \leq T_1(x).$$

We now show that  $u(\langle k \rangle) \leq T^k(x_0)$  for all  $k \in \mathbb{N}$  by induction on  $k$ . For the base case we note that  $u(\langle 0 \rangle) = x_0 = T^0(x_0) \leq T^0(x_0)$ . Let  $k \in \mathbb{N}$  and assume that  $u(\langle k \rangle) \leq T^k(x_0)$ . Then

$$\begin{aligned} u(\langle k+1 \rangle) &= u_{v_k}(u(\langle k \rangle)) \\ &\leq u_{v_k}(T^k(x_0)) \text{ because } u_{v_k} \text{ is an increasing function} \\ &\leq T_{v_k}(T^k(x_0)) \text{ by (4.2)} \\ &= T^{k+1}(x_0). \end{aligned}$$

So for all  $k \in \mathbb{N}$ ,  $u(\langle k \rangle) \leq T^k(x_0)$ .

Let  $n \in \mathbb{N}^+$  and define  $\kappa = \kappa_n(x_0)$ . Notice that  $-1$  is an upper bound for  $\mathcal{O}(x_0)$  by Lemma 3.4 (c), so we have

$$\begin{aligned} -1 &\geq T^n(x_0) \\ &\geq u(\langle n \rangle) \\ &= \left(\frac{3}{2}\right)^\kappa \left(\frac{1}{2}\right)^{n-\kappa} x_0 \\ &= \frac{3^\kappa}{2^n} x_0. \end{aligned}$$

Multiplying this inequality by  $-1$  (which reverses it) and then taking logarithms yields

$$\frac{\ln 2}{\ln 3} - \omega \frac{1}{n} \leq \frac{\kappa}{n}$$

where  $\omega = \frac{\ln(-x_0)}{\ln 3}$ . But  $\omega \frac{1}{n} \rightarrow 0$  as  $n \rightarrow \infty$  so that

$$\forall \varepsilon > 0, \exists N > 0, \forall n > N, \frac{\ln 2}{\ln 3} - \varepsilon \leq \frac{\kappa_n(x_0)}{n}$$

Hence  $\frac{\ln 2}{\ln 3} \leq \underline{\lim} \frac{\kappa_n(x_0)}{n}$ .

 $\diamond$ 

Using these results we can now prove Theorem 2.7.

**Proof of Theorem 2.7:** Let  $x \in \mathbb{Q}_{odd}$ .

Assume  $x$  is eventually cyclic. Then  $\beta = T^j(x)$  is cyclic for some  $j \in \mathbb{N}$ . Let  $m, M$  be the smallest and largest cyclic elements in  $\mathcal{O}(x)$  respectively. Eliahou's inequality (2.3) tells us that

$$\frac{\ln 2}{\ln \left(3 + \frac{1}{m}\right)} \leq \frac{\kappa_p(\beta)}{p} \leq \frac{\ln 2}{\ln \left(3 + \frac{1}{M}\right)}.$$

where  $p = |\mathcal{O}(\beta)|$ .

Let  $\Phi^{-1}(\beta) = \overline{a_0, \dots, a_{p-1}}$  and let  $n \in \mathbb{N}^+$ . For all  $t \in \mathbb{N}$ , define  $\alpha(t) = \sum_{i=0}^{t-1} a_i$ . Let  $n = qp + r$  where  $q, r$  are the quotient and remainder when  $n$  is divided by  $p$  (and thus  $0 \leq r \leq p - 1$ ). Then

$$\frac{\kappa_n(\beta)}{n} = \frac{\alpha(n)}{n} = \frac{\alpha(qp + r)}{n} = \frac{q\alpha(p) + \alpha(r)}{qp + r} = \frac{\alpha(p) + \frac{\alpha(r)}{q}}{p + \frac{r}{q}}.$$

But  $q \rightarrow \infty$  as  $n \rightarrow \infty$  so  $\lim_{n \rightarrow \infty} \frac{\kappa_n(\beta)}{n} = \frac{\alpha(p)}{p} = \frac{\kappa_p(\beta)}{p}$ . Thus Theorem 2.7 (a) follows immediately by noting that  $\lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n} = \lim_{n \rightarrow \infty} \frac{\kappa_n(\beta)}{n}$  by Lemma 4.1.

For part (b) assume  $x$  has a divergent orbit.

Case 1: Assume  $\mathcal{O}(x)$  is strictly positive. Let  $m \in \mathbb{N}^+$ . By Lemma 3.2 only finitely many elements of  $\mathcal{O}(x)$  are between 0 and  $m$ . Thus there exists  $N > 0$  such that  $\forall j \geq N, m \leq T^j(x)$ . By Lemma 4.2,  $\frac{\ln 2}{\ln(3 + \frac{1}{m})} \leq \underline{\lim}_n \frac{\kappa_n(T^N(x))}{n}$ . But  $\underline{\lim}_n \frac{\kappa_n(T^N(x))}{n} = \underline{\lim}_n \frac{\kappa_n(x)}{n}$  by Lemma 4.1 and  $m$  was arbitrary, so we have shown

$$\forall m \in \mathbb{N}^+, \frac{\ln 2}{\ln(3 + \frac{1}{m})} \leq \underline{\lim}_n \frac{\kappa_n(x)}{n}$$

Thus,

$$(4.3) \quad \frac{\ln 2}{\ln 3} \leq \underline{\lim}_n \frac{\kappa_n(x)}{n}$$

Case 2: Assume  $\mathcal{O}(x)$  is neither strictly positive nor strictly negative (i.e. contains both positive and negative elements). Then by Lemma 3.4,  $\mathcal{O}(T^j(x))$  is strictly positive for some  $j$ . Since  $\underline{\lim}_n \frac{\kappa_n(x)}{n} = \underline{\lim}_n \frac{\kappa_n(T^j(x))}{n}$  by Lemma 4.1 the theorem holds by Case 1.

Case 3: Assume  $\mathcal{O}(x)$  is strictly negative. Then the theorem holds by Lemma 4.3.

Thus in every case the theorem holds.

 $\diamond$ 

**4.2. The Proof of Theorem 2.1.** We are now ready to prove Theorem 2.1. As stated in Section 2, we will also prove that the statement  $\Omega(\mathbb{Z}^+) \subseteq \mathbb{Q}_{odd}$  is equivalent to the Divergent Orbits Conjecture.

**Proof:** ((a) $\Rightarrow$ (b)) The proof that (a) implies (b) was given in Section 2.

((b) $\Rightarrow$ (c)) Assume the Autoconjugacy Conjecture is true so that  $\Omega(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$ . Let  $x \in \mathbb{Q}_{odd}$  and assume  $x$  has a divergent orbit. Then  $\Omega(x) \in \mathbb{Q}_{odd}$  by the assumption. Since  $\Omega$  is a conjugacy and conjugacies map divergent orbits to divergent orbits, the orbit of  $\Omega(x)$  is also divergent. Hence by Theorem 2.7,  $\underline{\lim}_n \frac{\kappa_n(x)}{n} \geq \frac{\ln 2}{\ln 3}$  and  $\underline{\lim}_n \frac{\kappa_n(\Omega(x))}{n} \geq \frac{\ln 2}{\ln 3}$ . But by Theorem 2.6

$$\begin{aligned} 1 &= \underline{\lim}_n \frac{\kappa_n(x)}{n} + \underline{\lim}_n \frac{\kappa_n(\Omega(x))}{n} \\ &\geq \underline{\lim}_n \frac{\kappa_n(x)}{n} + \underline{\lim}_n \frac{\kappa_n(\Omega(x))}{n} \\ &\geq \frac{\ln 2}{\ln 3} + \frac{\ln 2}{\ln 3} \\ &> 1 \end{aligned}$$

which is a contradiction. Therefore the Autoconjugacy Conjecture implies there are no divergent orbits of rational 2-adics. Thus (b) implies (c).

Note that the same proof shows that  $\Omega(\mathbb{Z}^+) \subseteq \mathbb{Q}_{odd}$  implies the Divergent Orbits Conjecture if we take  $x \in \mathbb{Z}^+$  instead of  $x \in \mathbb{Q}_{odd}$ .

On the other hand, assume the Divergent Orbits Conjecture holds. Let  $y \in \mathbb{Z}^+$ . By our assumption the orbit of  $y$  is eventually cyclic, so that  $\Phi^{-1}(y)$  has eventually periodic digits in its binary representation and hence is rational. But both  $V$  and  $\Phi$  map rational numbers to rational numbers so that  $\Omega(y) = \Phi V \Phi^{-1}(y)$  is rational as well. Since  $y$  was arbitrary,  $\Omega(\mathbb{Z}^+) \subseteq \mathbb{Q}_{odd}$ . Thus the Divergent Orbits Conjecture implies that  $\Omega(\mathbb{Z}^+) \subseteq \mathbb{Q}_{odd}$ . So the statement  $\Omega(\mathbb{Z}^+) \subseteq \mathbb{Q}_{odd}$  is equivalent to the Divergent Orbits Conjecture.

((c) $\Rightarrow$ (a)) The fact that (c) implies (a) is essentially stated by Bernstein and Lagarias in [2]. To see this, assume no rational 2-adic integer has a divergent  $T$ -orbit. Let  $x \in \mathbb{Q}_{odd}$ . Since  $\mathcal{O}(x)$  is not divergent, it is finite and hence eventually periodic. Thus  $\Phi^{-1}(x) \in \mathbb{Q}_{odd}$  by the argument at the beginning of Section 2. Hence  $\Phi^{-1}(\mathbb{Q}_{odd}) \subseteq \mathbb{Q}_{odd}$ . So (c) implies (a).

 $\diamond$ 

**4.3. Proof of Theorem 2.2.** ((a) $\Rightarrow$ (b)) Assume that the  $T$ -orbit of any positive integer contains 1. It suffices to show that

$$(4.4) \quad \forall n \in \mathbb{N}^+, T^k(n) = 1 \Rightarrow \text{the } \xi\text{-orbit of } n \text{ contains 1}$$

holds for all  $k \in \mathbb{N}$  by induction on  $k$ .

Let  $n \in \mathbb{N}^+$ . Assume  $T^0(n) = 1$ . Then  $\xi^0(n) = n = T^0(n) = 1$ . So (4.4) holds for  $k = 0$ .

Let  $k \in \mathbb{N}$ . Assume (4.4) holds for  $k$ . Let  $n \in \mathbb{N}^+$ . Assume  $T^{k+1}(n) = 1$ . Then  $T^k(T(n)) = 1$ , so by the inductive hypothesis  $\xi^s(T(n)) = 1$  for some  $s \in \mathbb{N}$ . Since  $\Omega$  is an autoconjugacy of  $T$  we have  $\Omega \circ T = T \circ \Omega$  so that

$$T^k(T^2\Omega(n)) = T\Omega T^{k+1}(n) = T(\Omega(1)) = T(2) = 1.$$

So once again by the inductive hypothesis  $\xi^r(T^2\Omega(n)) = 1$  for some  $r \in \mathbb{N}$ .

By the definition of  $\xi$ , for any  $m \in \mathbb{N}$ ,  $\xi(m) = T(m)$  if  $m$  is even and  $\xi(m) = \Omega(m)$  if  $m$  is odd.

Case 1: If  $n$  is even then  $\xi^{s+1}(n) = \xi^s(\xi(n)) = \xi^s(T(n)) = 1$ .

Case 2a: If  $n$  is odd and  $T(\Omega(n))$  is even then  $\Omega(n)$  is even and

$$\xi^{r+3}(n) = \xi^{r+2}(\Omega(n)) = \xi^{r+1}(T\Omega(n)) = \xi^r(T^2\Omega(n)) = 1$$

Case 2b: If  $n$  is odd and  $T(\Omega(n))$  is odd then  $\Omega(n)$  is even and

$$\xi^{s+3}(n) = \xi^{s+2}(\Omega(n)) = \xi^{s+1}(T\Omega(n)) = \xi^s(\Omega T\Omega(n)) = \xi^s(\Omega^2 T(n)) = \xi^s(T(n)) = 1.$$

So in every case, the  $\xi$ -orbit of  $n$  contains 1. Thus (4.4) holds for all  $k$  by induction.

((b) $\Rightarrow$ (c)) Assume the  $\xi$ -orbit of any positive integer contains 1. Let  $n$  be a positive integer. Then  $\xi^k(n) = 1$  for some  $k \geq 0$ . For  $0 \leq i < k$ , if  $\xi^i(n)$  is even then

$$[\xi^{i+1}(n)] = [\xi(\xi^i(n))] = [T(\xi^i(n))] = \Psi([\xi^i(n)])$$

and if  $\xi^i(n)$  is odd then

$$[\xi^{i+1}(n)] = [\xi(\xi^i(n))] = [\Omega(\xi^i(n))] = [\xi^i(n)] = id([\xi^i(n)])$$

where  $id$  is the identity map on  $\mathbb{Z}_2/\sim$ . Since  $\xi$  always maps odd numbers to even numbers, there exists natural numbers  $a_0, a_1, \dots, a_p$  such that

$$[1] = [\xi^k(n)] = \Psi^{a_0} \circ id \circ \Psi^{a_1} \circ \dots \circ \Psi^{a_{p-1}} \circ id \circ \Psi^{a_p}([n]) = \Psi^{a_0+\dots+a_p}([n]).$$

Thus the  $\Psi$ -orbit of  $[n]$  for any positive integer  $n$  contains  $[1]$ .

((c) $\Rightarrow$ (a)) Assume the  $\Psi$ -orbit of the class of any positive integer  $n$  contains  $[1]$ . Let  $n$  be a positive integer. Then  $\Psi^k([n]) = [1]$  for some  $k \geq 0$ . But  $\Psi^k([n]) = [T^k(n)]$  so  $[T^k(n)] = [1] = \{1, 2\}$ . Thus  $T^k(n) \in \{1, 2\}$  so that either  $T^k(n) = 1$  or  $T^{k+1}(n) = 1$ . Hence the  $T$ -orbit of every positive integer contains 1.

 $\diamond$ 

**4.4. Proof of Theorem 2.3.** Let  $C = \mathcal{O}(x)$  be a self conjugate  $T$ -cycle so that  $\Omega(C) = C$ . Then  $x \in C$  so  $\Omega(x) \in C$  also. By the definition of orbit,  $\Omega(x) = T^k(x)$  for some  $k \in \mathbb{N}$ . Let  $v = \Phi^{-1}(x)$  be the parity vector of  $x$  and  $v = v_0 v_1 v_2 \dots$  with  $v_i = \{0, 1\}$  for all  $i \in \mathbb{N}$  its binary representation.

Then

$$\begin{aligned} \Phi^{-1}(\Omega(x)) &= \Phi^{-1} \Phi V \Phi^{-1}(x) \\ &= V(v_0 v_1 v_2 \dots) \\ &= v_0^* v_1^* v_2^* \dots \end{aligned}$$

and also  $\sigma \circ \Phi^{-1} = \Phi^{-1} \circ T$  so

$$\Phi^{-1}(\Omega(x)) = \Phi^{-1}(T^k(x)) = \sigma^k(\Phi^{-1}(x)) = \sigma^k(v_0 v_1 \dots) = v_k v_{k+1} v_{k+2} \dots$$

so that

$$(4.5) \quad \forall i \in \mathbb{N}, v_i^* = v_{i+k}.$$

However, for any  $i \in \mathbb{N}$ ,

$$(4.6) \quad v_{i+2k} = v_{i+k}^* = v_i^* = v_i$$

so that combining (4.5) and (4.6) gives  $v = \overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*}$  and so

$$x = \Phi(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*})$$

as claimed.

To prove the reverse implication, let  $x = \Phi(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*})$  for some  $v_0, v_1, \dots, v_{k-1} \in \{0, 1\}$ . Then

$$\begin{aligned} x &= \Phi(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*}) \\ &= \Phi(\sigma^{2k}(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*})) \\ &= T^{2k}(\Phi(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*})) \\ &= T^{2k}(x) \end{aligned}$$

so  $x$  is cyclic and

$$\begin{aligned} \Omega(x) &= \Phi V \Phi^{-1}(x) \\ &= \Phi V \Phi^{-1} \Phi(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*}) \\ &= \Phi V(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*}) \\ &= \Phi(\overline{v_0^* v_1^* \dots v_{k-1}^* v_0 v_1 \dots v_{k-1}}) \\ &= \Phi(\sigma^k(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*})) \\ &= T^k \Phi(\overline{v_0 v_1 \dots v_{k-1} v_0^* v_1^* \dots v_{k-1}^*}) \\ &= T^k(x) \end{aligned}$$

so that  $\Omega(x) \in \mathcal{O}(x)$ . But  $x \in \mathcal{O}(x)$  so  $\Omega(x) \in \Omega(\mathcal{O}(x))$  and thus  $\Omega(x) \in \Omega(\mathcal{O}(x)) \cap \mathcal{O}(x)$ . As conjugacies map cycles to cycles  $\Omega(\mathcal{O}(x))$  is a cycle. Since two cycles are either disjoint or equal, so  $\Omega(\mathcal{O}(x)) = \mathcal{O}(x)$ . Hence  $\mathcal{O}(x)$  is self conjugate.

 $\diamond$ 

**4.5. Proof of Theorem 2.4.** Let  $C$  be a self conjugate  $T$ -cycle. By Theorem 2.3,  $C = \mathcal{O}(x)$  where  $x = \Phi(v_0 v_1 \cdots v_k v_0^* v_1^* \cdots v_k^*)$  for some  $v_0, v_1, \dots, v_{k-1} \in \{0, 1\}$ . Since  $\mathcal{O}(0)$  is not self conjugate, it follows by Lemma 3.4 that  $C$  is either strictly negative or strictly positive. Since  $\frac{\kappa_{2k}(x)}{2k} = \frac{k}{2k} = \frac{1}{2}$  it follows that

$$(4.7) \quad \lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n} = \lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n} = \frac{1}{2}.$$

If  $x$  is negative then  $\lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n} \geq \frac{\ln 2}{\ln 3} > 1/2$  by Lemma 4.3. Hence  $x$  is positive and so  $C$  is strictly positive.

 $\diamond$ 

**4.6. Proof of Theorem 2.5.** Let  $C$  be a self conjugate  $T$ -cycle. By Theorem 2.3,  $C = \mathcal{O}(x)$  where  $x = \Phi(v_0 v_1 \cdots v_k v_0^* v_1^* \cdots v_k^*)$  for some  $v_0, v_1, \dots, v_{k-1} \in \{0, 1\}$ . Thus  $\lim_{n \rightarrow \infty} \frac{\kappa_n(x)}{n} = \frac{1}{2}$  as shown in (4.7). Combining this with Theorem 2.7 (a) we have

$$(4.8) \quad \frac{\ln 2}{\ln\left(3 + \frac{1}{m}\right)} \leq \frac{1}{2} \leq \frac{\ln 2}{\ln\left(3 + \frac{1}{M}\right)}$$

where  $m = \min(C)$  and  $M = \max(C)$  are positive by Theorem 2.4. Solving (4.8) for  $m$  and  $M$  gives

$$(4.9) \quad \min(C) \leq 1 \leq \max(C)$$

as desired. Since the cycle containing 1 is  $\{1, 2\}$  it follows that  $1 < \max(C)$ .

To prove the theorem, notice that it is easy to verify by direct computation that  $\{1, 2\}$  is self-conjugate. Let  $C$  be any self conjugate  $T$ -cycle  $C$  of integers. By Theorem 2.4 the orbit  $C$  is strictly positive. But by (4.9) the minimum value of  $C$  must be 1. Thus  $C = \{1, 2\}$ .

 $\diamond$ 

## 5. ACKNOWLEDGEMENT

We give special thanks to Jeffrey Lagarias for several helpful comments on an earlier draft of this paper, and in particular for pointing out that (c) implies (a) in Theorem 2.1.

This project was funded in part by two summer research grants from the University of Scranton.

## REFERENCES

- [1] Bernstein, D.J., *A non-iterative 2-adic statement of the  $3x + 1$  conjecture*, Proc. Amer. Math. Soc. **121** (1994), 405-408
- [2] Bernstein, D.J. and Lagarias, J. C., *The  $3x + 1$  Conjugacy Map*, Can. J. Math. **48** (1996), 1154-1169
- [3] Eliahou, S, *The  $3x + 1$  problem: new lower bounds on nontrivial cycle lengths*, Discrete Math. **188** (1993), 45-56
- [4] Lagarias, J. C., *The  $3x + 1$  problem and its generalizations*, Am. Math. Monthly **92** (1985), 3-23
- [5] Lagarias, J. C., *The set of rational cycles for the  $3x+1$  problem*, Acta Arithmetica **56** (1990), 33-53
- [6] Hedlund, G., *Endomorphisms and automorphisms of the shift dynamical system*, Math. Systems Theory **3** (1969), 320-375
- [7] Wirsching, G., *The Dynamical System Generated by the  $3n + 1$  Function*, Lecture Notes in Mathematics **1681**, Springer-Verlag, 1998, ISBN: 3-540-63970-5

DEPARTMENT OF MATHEMATICS, UNIVERSITY OF SCRANTON, SCRANTON, PA USA 18510

E-mail address: monks@scranton.edu

URL: <http://www.scranton.edu/~monks>

DEPARTMENT OF MATHEMATICS, UNIVERSITY OF SCRANTON, SCRANTON, PA USA 18510

E-mail address: yazinskij2@scranton.edu