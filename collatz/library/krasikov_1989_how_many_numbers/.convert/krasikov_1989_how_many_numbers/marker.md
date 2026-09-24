### HOW MANY NUMBERS SATISFY THE 3X + 1 CONJECTURE?

#### I. KRASIKOV

School of Mathematical Sciences Tel-Aviv University Israel

(Received March 25, 1988 and in revised form December 12, 1988)

ABSTRACT. Let  $\theta(x)$  be the number of numbers not exceeding x satisfy the 3X+1 conjecture. We obtain a system of difference inequalities on functions closely related to  $\theta$ . Solving this system in the simplest case, we

establish  $\theta(x) > cx^{\frac{3}{7}}$ . This improves a result of Crandall [1].

KEY WORDS AND PHRASES. 3X + 1 conjecture, residue class, difference inequality. 1980 AMS SUBJECT CLASSIFICATION CODES. 11A, 11B.

## 1. INTRODUCTION.

The famous conjecture of Collatz-Kakutani, also known as the Syracuse or the "3X  $\pm$  1" problem, claims that the sequence

$$\alpha_{n+1} = T(\alpha_n) = \begin{cases} \frac{3\alpha_n + 1}{2}, & \alpha_n \equiv 1 \pmod{2} \\ \\ \frac{\alpha_n}{2}, & \alpha_n \equiv 0 \pmod{2} \end{cases}$$
 (1.1)

converges to the cycle (1,2) for any  $\alpha_0 \in Z^+$ .

The following well-known heuristic argument serves as an evidence for its validity. Consider T as though it were a random walk. It is natural to suppose that odd and even numbers appear independently, with probability 1/2 at each jump.

(n) Then <sup>T</sup> (0) should co,verge since the mathematical expectation

of 
$$\frac{T(\alpha)}{\alpha}$$
 is about  $(\frac{3}{2} \cdot \frac{1}{2})^{1/2} < 1$ .

Although this conjecture seems to be intractable at present, some supporting results have been obtained. An interesting review on this problem can be found in [2]. In particular, Crandall [I] proved that the conjecture is true for many values of 0" Namely, set 9(x) {u T(k)(u) for some <sup>k</sup> <sup>0</sup> and <sup>u</sup> x} i" Thus, 0(x)is just the number of numbers not exceeding x satisfing the conjecture. Then Crandall's result is 0(x)> cxr, for appropriate constants c, <sup>r</sup> <sup>&</sup>gt; 0. However, his proof gives a very poor value for r, about 0.05.

Here we derive a system of difference inequalities on functions closely related to <sup>0</sup> (Lemma 4). Solving this system in the simplest case, we

3 establish 0(x) > cx Actually our proof gives a little more, namely:

given any v <sup>E</sup> or <sup>2</sup> (mod 3) that is not in a cycle, for all x )

$$| \{ n \le vx: T^{(k)}(n) = v \text{ for some } k > 1 \} | > c_0 x^{\frac{3}{7}},$$

where c o is a positive constant independent of v.

In some sense the proof may be regarded as an attempt to formalize the above mentioned heuristic argument.

### 2. RESULTS.

+ Consider the infinite directed graph G on the vertex set V Z and the edge set E [(T(v), v)}, who.e edges are oriented from T(v) to v. Denote by G(v,x) an induced subgraph of G whose vertex set consists of all integers n such that some Tk(n) v and Ti(n) x for 0 k. That is, it consists of all integers n whose trajectory hits v and remains below x the entire time. In particular G(v,x) is the empty set if x < v. We also put G(v) G(v,=). Observe that G(v) has at most one cycle since the in degree of each vertex, but may be v, is one. Moreover, if v does not lie in a cycle of G then G(v) is a tree.

Here we prefer to deal with U, the mapping inverse to T, namely:

$$U(\alpha) = \begin{cases} 2\alpha, & \alpha \equiv 0,1 \pmod{3} \\ 2\alpha & 0 & \frac{2\alpha - 1}{3}, & \alpha \equiv 2 \pmod{3} \end{cases}$$
 (2.1)

Since only numbers a--2 (rood 3) have two inverses under T, we wish to analyze -I iterates under <sup>U</sup> <sup>T</sup> restricted to integers <sup>2</sup> (rood 3). To do this we must consider values of a (rood 9).

6396, 1989, 4, Downloaded from https://onlinelibrary.wiley.com/doi/1.0115580161171289000999, Wiley Online Library or pl. 1092026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons. Licenses

Let S be a complete system of residue classes modulo 3  $^{n}$ . We split S as follows:

$$S_n = \bigcup_{i=0}^{2} R_n^i$$
, where  $\alpha \in R_n^i \iff \alpha \equiv i \pmod{3}$ .

Furthermore, put

$$R_n^2 = Q_n^2 \cup Q_n^5 \cup Q_n^8$$
, where  $\alpha \in Q_n^i \iff \alpha \equiv i \pmod{9}$ .

Obviously, U:  $R_n^o \to R_n^o$  and U:  $R_n^l \to R_n^2$ . The action of U on  $R_n^2$  can be split into the four following operators:

$$U_{1}: R_{n}^{2} + R_{n}^{2}, U_{1}(\alpha) = 4\alpha$$

$$U_{2}: Q_{n}^{5} + R_{n-1}^{0}, U_{2}(\alpha) = \frac{2\alpha - 1}{3}$$

$$U_{3}: Q_{n}^{2} + R_{n-1}^{2}, U_{3}(\alpha) = \frac{4\alpha - 2}{3}$$

$$U_{4}: Q_{n}^{8} + R_{n-1}^{2}, U_{4}(\alpha) = \frac{2\alpha - 1}{3}$$

The following lemma is an easy exercise in elementary number theory:

- (i)  $U_1$  is a bijection  $R_n^2 \leftrightarrow R_n^2$ . Moreover, if  $\alpha \in R_n^2$  then  $\ell = 3^{n-1}$  is the smallest positive integer such that  $U_1^{(\ell)}(\alpha) = \alpha$ .
- (ii)  $U_3$  is a bijection  $Q_n^2 \leftrightarrow R_{n-1}^2$
- (iii)  $U_4$  is a bijection  $Q_n^8 \leftrightarrow R_{n-1}^2$ .

The action of U on  $R_n^0$  and  $R_n^1$  is much simpler. Namely, U:  $R_n^0 \to R_n^0$  and

U:  $R_n^1 + R_n^2$  are bijections. Moreover, since  $\alpha \in R_n^0$  implies  $U(\alpha) = 2\alpha \in R_n^0$  we get

LEMMA 2. If  $v \in R_n^0$  then G(v) is a chain.

Now we define the functions we deal with in this paper.

Let  $v \equiv m \pmod{3^n}$ . We set  $f(v,x) = f_n^m(v,x) = |G(v,x)|$ . (The reason for using the redundant notation  $f_n^m(v,x)$  instead of f(v,x) is to simplify the statement of the difference inequalities that follow.)

Observe that for v ≤ x

$$f_n^m(v,x) = 1 + [\log_2 \frac{x}{v}], m \in R_n^0,$$
 (2.2)

$$f_n^m(v,x) = 1 + f_n^{2m}(2v,x), m \in R_n^1.$$
 (2.3)

794 I. KRASIKOV

Furthermore, let  $W = \{w\}$  be the set of those vertices of G which do not belong to a cycle. For instance,  $U^k(4) \in W$  for all K > 0. Then G(w) is a tree and we set

$$\phi_n^m(y) = \inf_{v \in W} f_n^m(v, 2^y v) = \inf\{f(v, 2^y v) : v \in W \text{ and } v \in m \pmod{3}^n\} \}.$$

Note that for any  $m \equiv 2 \pmod{3}$  and n, the set  $\{v: v \in G(u), v \equiv m \pmod{3^n}\} \neq \emptyset$  because  $2^k v$  is in this set and 2 is a primitive root  $(\text{mod } 3^n)$  for all n.

LEMMA 3.  $\phi_n^m(y)$  is nondecreasing function of y.

PROOF. Obviously,  $f_n^m(v,x)$  is a nondecreasing function of x.

Hence,  $\phi_n^m(y) = \inf_n f_n^m(v, 2^y v)$  is nondecreasing function of y. The following lemma gives important recurrent inequalities on  $\phi_n^m(y)$ . LEMMA 4. For  $y \ge 0$ ,

$$\phi_{n}^{m}(y) > \phi_{n}^{4m}(y-2) + \phi_{n-1}^{4m-2}(y+\alpha-2), m \in \mathbb{Q}_{n}^{2}$$

$$\phi_{n}^{m}(y) > \phi_{n}^{4m}(y-2) + \phi_{n-1}^{2v-1}(y+\alpha-1), m \in \mathbb{Q}_{n}^{8}$$

$$\phi_{n}^{m}(y) > \phi_{n}^{4m}(y-2) + [y+\alpha], m \in \mathbb{Q}_{n}^{5}$$

$$(2.4)$$

where  $\alpha = \log_2 3 \approx 1.585$  and

$$\phi_{n-1}^{m}(y) = \min \left(\phi_{n}^{m}(y), \phi_{n}^{m+3}\right)^{n-1}(y), \phi_{n}^{m+2\cdot 3}(y).$$
 (2.5)

PROOF. (2.5) follows immediately from the definition of  $\phi_n^m(y)$ . Let us demonstrate (2.4). If  $v = m \pmod{3^n}$ ,  $m \in Q_n^5$  then, by (2.1), if  $v \le x$ ,

$$|G(v,x)| > |G(4v,x)| + |G(\frac{2v-1}{3},x)|.$$

If  $\frac{2v-1}{3} \equiv 0 \pmod{3}$  then  $G(\frac{2v-1}{3},x)$  is a chain by lemma 2. Thus, by (2.2), if  $v \leq x$ ,

$$f_n^m(v,x) = f_n^{4m}(4v,x) + 1 + [\log_2 \frac{3x}{2v-1}].$$

Hence,  $\phi_n^m(y) > \phi_n^{4m}(y-2) + [y+\alpha]$ .

If m  $\in Q_n^8$  then G(v,x) is a forest. Hence,

$$|G(v,x)| = |G(4v,x)| + |G(\frac{2v-1}{3},x)|$$

By  $\frac{2v-1}{3} < \frac{2v}{3}$  and by lemma 3 we get, if y > 0 and  $x = 2^y v$ , then

$$\psi_n^n(y) = \inf_{r} f_n^m(v,x) = \inf_{r} (f_n^{4m}(4v,x) + f_{n-1}^{\frac{2v-1}{3}}(\frac{2v-1}{3},x)) >$$

$$= \inf_{n} f_{n}^{4m}(4v, x) + \inf_{n-1} f_{n-1}^{\frac{2v-1}{3}}(\frac{2v-1}{3}, x) > \phi_{n}^{4m}(y-2) + \phi_{n-1}^{\frac{2v-1}{3}}(y+\alpha-1).$$

The case m  $\epsilon$   $\varrho_n^2$  may be considered similarly to the case m  $\epsilon$   $\varrho_n^8$ . We omit the details

THEOREM 1.  $\theta(x) > c_2 x^{\frac{3}{7}}$ .

PROOF. For n = 2 the system (2.4) becomes for y > 0,

$$\phi_2^2(y) > \phi_2^8(y-2) + \phi_1^2(y+\alpha-2)$$
,

$$\varphi_2^8(y) > \phi_2^5(y-2) + \phi_1^2(y + \alpha - 1),$$

$$\phi_2^5(y) > \phi_2^2(y-2)$$
,

where  $\phi_1^2(y) = \min(\phi_2^2(y), \phi_2^8(y), \phi_2^5(y))$ . Observe that  $\phi_2^8(y) > \phi_1^2(y)$  for  $y \ge 2$  by

$$\varphi_2^8(y) > \varphi_2^5(y-2) + \varphi_1^2(y+\alpha-1) > \varphi_1^2(y),$$

since  $\phi_1^2(y + \alpha - 1) > \phi_1^2(y)$  and  $\phi_2^5(y - 2) > 0$  if y > 2. Hence,

$$\phi_1^2(y) = \min (\phi_2^2(y), \phi_2^5(y)) > \min (\phi_2^2(y), \phi_2^2(y-2)) = \phi_2^2(y-2)$$
.

This yields if y > 6,

$$\phi_2^2(y) > \phi_2^5(y - 4) + \phi_1^2(y + \alpha - 1) + \phi_1^2(y + \alpha - 2)$$

$$> \phi_2^2(y - 6) + \phi_1^2(y + \alpha - 1) + \phi_1^2(y + \alpha - 2)$$

$$> \phi_2^2(y - 6) + \phi_2^2(y + \alpha - 5) + \phi_2^2(y + \alpha - 4).$$

The initial conditions  $\phi_2^2(0) = 1$  imply  $\phi_2^2(y) > 1$  for y > 6, whence one proves by induction on n, that for  $n \le y \le n + 1$ , one has  $\phi_2^2(y) > c_1 \lambda^y$ , where  $\lambda = 1.3534$  is the

largest root of 1 =  $\lambda^{-6}$  +  $\lambda^{\alpha-5}$  +  $\lambda^{\alpha-4}$ .

 $\log_2\lambda \qquad \frac{3}{7},$  Finally, we obtain  $\theta(x) \ge c_2x \qquad > c_2x \qquad > c_2$  where  $\log_2\lambda \le 0.436$ . REMARK. Although system (2.4) seems to be very complicated and we were unable to

solve it for  $n \ge 3$ , averaging it over all residue classes modulo  $3^{n-1}$  looks much more attractive. Namely, define

$$F_n(y) = 3^{-n+1} \sum_{m \in \mathbb{R}_n^2} \phi_n^m(y).$$

Using lemmas 1 and 4 we get

$$3^{n-1}F_{n}(y) = \sum_{m \in \mathbb{R}_{n}^{2}} \phi_{n}^{m}(y) \ge \sum_{m \in \mathbb{R}_{n}^{2}} \phi_{n}^{m}(y-2) + \sum_{m \in \mathbb{R}_{n-1}^{2}} \phi_{n-1}^{m}(y+\alpha-2) + \sum_{m \in \mathbb{R}_{n-1}^{2}} \phi_{n-1}^{m}(y+\alpha-1) =$$

$$= 3^{n-1}F_{n}(y-2) + 3^{n-2}F_{n-1}(y+\alpha-2) + 3^{n-2}F_{n-1}(y+\alpha-1).$$

Thus,

$$F_n(y) > F_n(y-2) + \frac{1}{3} F_{n-1}(y+\alpha-2) + \frac{1}{3} F_{n-1}(y+\alpha-1)$$

Observe that the associated limit equation  $1=\lambda^{-2}+\frac{1}{3}(\lambda^{\alpha-2}+\lambda^{\alpha-1})$  has  $\lambda=2$  as the smallest positive root. Therefore, one might expect that the solution of the

difference ineqalities gives  $\theta(x) > c_n^x$ , where  $r_n + 1$  when n tends to infinity.

# REFERENCES

- 1. CRANDALL, R.E., On the "3X + 1" problem Math. Comp. 32, (1972), 1281-1292.
- LAGARIAS, J.C., The 3X + 1 problem and its generalizations, <u>The American Math.</u> Monthly 92, (1985), 3-23.