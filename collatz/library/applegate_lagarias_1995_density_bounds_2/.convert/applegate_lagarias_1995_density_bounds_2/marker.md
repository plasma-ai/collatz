## DENSITY BOUNDS FOR THE 3x + 1 PROBLEM. II. KRASIKOV INEQUALITIES

#### DAVID APPLEGATE AND JEFFREY C. LAGARIAS

Dedicated to the memory of D. H. Lehmer

ABSTRACT. The 3x+1 function T(x) takes the values (3x+1)/2 if x is odd and x/2 if x is even. Let a be any integer with  $a \not\equiv 0 \pmod{3}$ . If  $\pi_a(x)$  counts the number of n with  $|n| \le x$  which eventually reach a under iteration by T, then for all sufficiently large x,  $\pi_a(x) \ge x^{.81}$ . The proof is based on solving nonlinear programming problems constructed using difference inequalities of Krasikov.

#### 1. Introduction

The 3x+1 problem concerns the iteration of the function  $T: \mathbb{Z} \to \mathbb{Z}$  defined by

(1.1) 
$$T(x) = \begin{cases} \frac{3x+1}{2} & \text{if } x \equiv 1 \pmod{2}, \\ \frac{x}{2} & \text{if } x \equiv 0 \pmod{2}. \end{cases}$$

The 3x+1 conjecture asserts that, for all  $n \ge 1$ , some iterate  $T^{(k)}(n) = 1$  (see [4]). This paper studies, for  $a \in \mathbb{Z}$ , the function

(1.2) 
$$\pi_a(x) = \#\{n : |n| \le x \text{ and some } T^{(k)}(n) = a, k \ge 0\}.$$

It is well known that the growth of  $\pi_a(x)$  depends on the residue class of  $a \pmod{3}$ . If  $a \equiv 0 \pmod{3}$ , then the preimages of a under T are exactly  $\{2^k a \colon k \geq 0\}$ ; hence  $\pi_a(x)$  grows logarithmically with x. Consequently, we assume  $a \not\equiv 0 \pmod{3}$ , and our object is to prove lower bounds of the form

(1.3) 
$$\pi_a(x) \ge x^{\gamma} \quad \text{for } x \ge x_0(a) \,,$$

for some constant  $\gamma > 0$ . In part I we showed one can take  $\gamma = .65$  using an approach initiated by Crandall [2] and extended by Sander [5].

In this paper we derive bounds (1.3) using systems of difference inequalities found by Krasikov [3]. For each  $k \ge 2$  there is a system  $\mathcal{I}_k$  of such inequalities; Krasikov [3] used  $\mathcal{I}_2$  to obtain  $\gamma = .43$  in (1.3), and Wirsching [6] used  $\mathcal{I}_3$  to obtain  $\gamma = .48$ . We extract information from the inequalities  $\mathcal{I}_k$ , by constructing families of auxiliary linear programs whose entries depend (nonlinearly) on a parameter  $\lambda := 2^{\gamma}$ . These linear programs have the property that a nonzero feasible solution yields a proof of (1.3) for its associated value of  $\gamma$ . In this fashion, using a well-chosen linear program derived from  $\mathcal{I}_9$ , we obtain by a computer-assisted proof the following result.

Received by the editor May 3, 1993 and, in revised form, December 17, 1993. 1991 Mathematics Subject Classification. Primary 11B37, 26A18; Secondary 39B12, 58F08.

Theorem 1.1. For each a^O (mod 3), there is a positive constant ca such that

(1.4) 
$$\pi_a(x) \ge c_a x^{.81} \quad \text{for all } x \ge a.$$

The proof of Theorem 1.1 consists of writing down the linear program and an explicit nonzero feasible solution. This proof is too long to write down conveniently, as the linear program has 5(39 - 1) variables. In §3 we indicate how the linear program is obtained.

The Krasikov inequality approach for bounding y in (1.3) appears superior to the tree-search approach studied in part I. The weakness of the tree-search approach is that it does not make full use of the fact that the leaves of the trees are somewhat well distributed in congruence classes (mod 3k), so that the worst-case behavior assumed in the estimate of Theorem 2.1 of [1] cannot occur. Krasikov inequalities capture this "mixing" effect to some degree, even while searching to a much smaller depth k. On the other hand, the Krasikov inequality approach cannot give bounds for the quantities nk(a) studied in part I, nor does it seem adaptable to obtain any sort of upper bound estimates.

In §4 we discuss Krasikov's conjecture that, for any e > 0, a bound of the form

(1.5) 
$$\pi_a(x) \ge x^{1-\varepsilon} \quad \text{for } x \ge x_0(a, \varepsilon)$$

is implied by the inequalities J% , for sufficiently large k . The numerical evidence strongly suggests that this is true. We indicate obstacles to obtaining a rigorous proof of ( 1.5).

# 2. Krasikov-based lower bounds

Krasikov [3] developed a set of difference inequalities for counting the number of 3x + 1 iterates below a given bound. Define (2.1)

$$\pi_a^*(x) := \#\{n : |n| \le x, \text{ some } T^{(j)}(n) = a, \text{ all } |T^{(i)}(n)| \le x \text{ for } 0 \le i \le j\}.$$

Note that n\*(x) < na(x). For each residue class m (mod 3\*) with m ^ 0 (mod 3), Krasikov defines the function

(2.2) 
$$\phi_k^m(y) := \inf\{\pi_a^*(2^y a) : a \equiv m \pmod{3^k} \text{ and } a \text{ is not in a cycle}\}.$$

This is well defined because there always exists some a = m (mod 3\*) not in a cycle, namely a = 2l for suitable1 / > 3, because 2 is a primitive root (mod 3\*) for all k > 1. The definition immediately implies that

(2.3) 
$$\phi_{k-1}^m(y) = \min\{\phi_k^m(y), \phi_k^{m+3^{k-1}}(y), \phi_k^{m+2\cdot 3^{k-1}}(y)\},$$

and also that

(2.4a) 
$$\phi_k^m(y)$$
 is a nondecreasing function of y

$$\phi_m^k(y) \ge 1 \quad \text{for } y \ge 0.$$

<sup>&#</sup>x27;The infimum in (2.2) is actually attained by some a = 2l . The infimum is attained because 4>™(y) is integer-valued, so let a0 be the minimal choice of a = m (mod 3\*) attaining it, and let j be maximal with T^(n) = <zo .for any n counted in n\* (2yao). It suffices to choose 2'sao (mod3J+í:).

It is easy to see that

(2.5) 
$$\phi_k^m(y) = \phi_k^{2m}(y-1), \quad \text{if } m \equiv 1 \pmod{3},$$

and this relation can be used to express information purely in terms of (j)k(y) with m = 2 (mod 3). Krasikov's inequalities2 are as follows.

Proposition 2.1. Set a = log2 3 = 1.585. Then, for all k>2,

$$(2.6a) \quad \phi_k^m(y) \ge \phi_k^{4m}(y-2) + \phi_{k-1}^{(4m-2)/3}(y+\alpha-2) \quad \text{if } m \equiv 2 \pmod{9},$$

(2.6b) 
$$\phi_k^m(y) \ge \phi_k^{4m}(y-2)$$
 if  $m \equiv 5 \pmod{9}$ ,

$$(2.6c) \quad \phi_k^m(y) \ge \phi_k^{4m}(y-2) + \phi_{k-1}^{(2m-1)/3}(y+\alpha-1) \quad \text{if } m \equiv 8 \pmod{9}.$$

Proof. Let (T\*)~x denote the inverse operator to T on the domain {«: « = 1 or 2 (mod 3)} , which is

$$(T^*)^{-1}(n) = \begin{cases} \{2n\} & \text{if } n \equiv 1, 4, 5, \text{ or } 7 \pmod{9}, \\ \{2n, \frac{2n-1}{3}\} & \text{if } n \equiv 2 \text{ or } 8 \pmod{9}. \end{cases}$$

The inequalities essentially encode (T\*)~x iterated the minimal number of times necessary to give images in the set {«: « = 2 (mod 3)} , which is

$$(T^{**})^{-1}(n) = \begin{cases} \left\{4n, \frac{4n-2}{3}\right\} & \text{if } n \equiv 2 \pmod{9}, \\ \left\{4n\right\} & \text{if } n \equiv 5 \pmod{9}, \\ \left\{4n, \frac{2n-1}{3}\right\} & \text{if } n \equiv 8 \pmod{9}. \end{cases}$$

For more details, see [3, Lemma 4]. G

For convenience in what follows, we use the abbreviation

$$[3^k] := \{ m \pmod{3^k} \colon m \equiv 2 \pmod{3} \}.$$

Let Jfc denote the system of inequalities (2.6) for {(j)k(y): m e [3\*]}. We want to use these difference inequalities to get lower bounds for the j>k(y). These inequalities relate the functions (f)k at a value y to </>£",' atother values y', some of which are retarded values y' <y , while others are advanced values y' > y. We cannot immediately extract lower bounds, owing to the presence of advanced values. We can get lower bounds directly from sets of inequalities containing no advanced values. Property (2.4) allows us to obtain weaker inequalities containing only retarded values, by replacing each y' > y with the value y — p for some p > 0. We call this replacement operation p-truncation.

Next, note that the right sides of the inequalities (2.6a)-(2.6c) involve only (j)" with « = 2 (mod 3). We can obtain new inequalities by replacing any term <f>"(y') appearing on the right side of such an inequality by substituting the Krasikov inequality (2.6) for 4>"(y'). We call this procedure splitting the term. Splitting operations can be applied repeatedly, in many possible orders.

We consider the following general method to obtain a set of inequalities starting from the 3k~x inequalities J^ • Perform some finite sequence of splittings of terms for each of these inequalities, and after this, /¿-truncate each inequality to obtain a system of 3\*"' inequalities of the form

(2.8) 
$$\phi_k^m(y) \ge \sum_{i \in I_m} \phi_{k_i}^{m_i}(y - \alpha_i), \quad \text{all } m \in [3^k].$$

<sup>2</sup>Krasikov actually proves the slightly stronger bound 4>^(y) > <pkm{y - 2) + \y + a], if m = 5 (mod 9), but we will not make use of this.

Here, each Im is a different finite indexing set, and in this system of inequalities all arguments are strictly retarded, i.e., all a, > 0. As an example of this method applied to a single inequality, start with

$$\phi_3^{26}(y) \ge \phi_3^{23}(y-2) + \phi_2^{8}(y+\alpha-1),$$

split the last term to obtain

$$\phi_3^{26}(y) \ge \phi_3^{23}(y-2) + \phi_2^5(y+\alpha-3) + \phi_1^2(y+2\alpha-2),$$

then split the second term to obtain

$$\phi_3^{26}(y) \ge \phi_3^{23}(y-2) + \phi_2^2(y+\alpha-5) + \phi_1^2(y+2\alpha-2)$$

then /¿-truncate to get

$$\phi_3^{26}(y) \ge \phi_3^{23}(y-2) + \phi_2^2(y+\alpha-5) + \phi_1^2(y-\mu).$$

For a fixed k, one can obtain infinitely many different systems (2.8) by this method. It is important that p > 0, to apply Theorem 2.1 below.

Let ¿¿?u denote a system of 3k~x inequalities (2.8) obtained by this method, where p indicates the value of the /¿-truncation parameter. Any such system potentially yields exponential lower bounds for all (j)k(y), of the form

$$\phi_k^m(y) \ge ac_k^m \lambda^y$$
, all  $y > 0$ ,

where a > 0 and X > 1 is fixed, by associating to it a linear program (L¿) given by

$$\begin{array}{ll} \text{(2.9a)} & \left\{ \begin{array}{ll} \text{maximize } c_1^2 \\ c_k^m \leq \sum_{i \in I_m} c_{k_i}^{m_i} \lambda^{-\alpha_i} \,, & \text{all } m \in [3^k] \,, \\ c_j^n \leq c_{j+1}^{n+l \cdot 3^j} \,, \ l = 0 \,, \, 1 \,, \, 2 \,, & \text{all } n \in [3^j] \,, \ 1 \leq j \leq k-1 \,, \\ c_j^n \geq 0 \,, & \text{all } n \in [3^j] \,, \ 1 \leq j \leq k \,, \\ c_j^n \geq 0 \,, & \text{all } n \in [3^j] \,, \ 1 \leq j \leq k \,, \\ c_1^n \geq 1 \,. & \text{all } n \in [3^j] \,, \ 1 \leq j \leq k \,, \end{array}$$

The key ingredients in this linear program are (2.9a) and (2.9b), which encode a reversing of the inequalities (2.8) and the inequalities (2.3), respectively.

Theorem 2.1. Suppose that the linear program (L¿) associated with a system of inequalities (2.8) has a feasible solution with c2 > 0. Then c" > 0 for all « G [3j], 1 < j < k, and there exists a positive constant a such that

(2.10) 
$$\phi_j^n(y) \ge ac_j^n \lambda^y, \quad all \ y > 0,$$

for all n e [3-'], l<j<k.

Proof. Let p = min{a,: i in some Im}, and note that necessarily p > 0 because /¿-truncation was used. We prove, by induction on the integer /, that (2.10) holds for all y £ [0, Ip]. To handle the base case, define the integer M by

$$(M-1)\tilde{\mu} \leq \max\{\alpha_i : i \text{ in some } I_m\} < M\tilde{\mu}.$$

Since <t>"j(y) >1, if we choose a > 0 small enough, then (2.10) will hold for all y e [0, M p.]. For the induction step, suppose / > M and that (2.10) holds on [0, lp]. If y e (lp, (I + l)/¿], then all y - a¡■ e [0, I p.], and the induction hypothesis and (2.9a) give

$$\phi_k^m(y) \ge \sum_{i \in I_m} \phi_{k_i}^{m_i}(y - \alpha_i)$$

$$\ge \sum_{i \in I_m} a c_{k_i}^{m_i} \lambda^{y - \alpha_i} = a \lambda^y \left( \sum_{i \in I_m} c_{k_i}^{m_i} \lambda^{-\alpha_i} \right)$$

$$\ge a c_k^m \lambda^y, \quad \text{all } m \in [3^k].$$

It remains to treat 0"(y) having 1 < /' < /c. We proceed by a second, downward induction on \_/', the base case j = k being proved. Now suppose case j +1 is proved; then

$$\phi_{j}^{n}(y) = \min(\phi_{j+1}^{n}(y), \phi_{j+1}^{n+3^{j}}(y), \phi_{j+1}^{n+2 \cdot 3^{j}}(y))$$

$$\geq \min(ac_{j+1}^{n}\lambda^{y}, ac_{j+1}^{n+3^{j}}\lambda^{y}, ac_{j+1}^{n+2 \cdot 3^{j}}\lambda^{y})$$

$$= a\lambda^{y} \min(c_{j+1}^{n}, c_{j+1}^{n+3^{j}}, c_{j+1}^{n+2 \cdot 3^{j}})$$

$$\geq ac_{j}^{n}\lambda^{y}, \quad \text{all } n \in [3^{j}],$$

using the induction hypothesis and (2.9b). This completes the second induction which in turn completes the first induction. Finally, c\ > 0 implies that all c] >0, on using (2.9b). D

We now have two problems: first, for a given system Sfu to maximize the allowable value of X, and second, to find that system .5^ maximizing this quantity. We consider these in order.

For any fixed system =2^ given by (2.8), if it has a solution with c\ > 0, it has one with c2 = 1 by rescaling the variables. Hence the problem of finding the maximal X attainable using Theorem 2.1 is just the nonlinear programming problem

(N) 
$$\begin{cases} \text{maximize } \lambda \\ (L_{\lambda}) \text{ has a feasible solution with } c_1^2 = 1. \end{cases}$$

Let X\*(J\*?ß) denote the optimal value of (N); note that this value is attained. We let p -+ 0 and consider the limiting system obtained with p = 0, since one has

$$\lim_{\mu \to 0^+} \lambda^*(\mathscr{L}_{\mu}) = \lambda^*(\mathscr{L}_0).$$

However, for the limiting system Sf§ we can only conclude via Theorem 2.1 that there are values c" > 0 such that for each e > 0 there is some a(e) > 0 with

$$\phi_i^n(y) \ge a(\varepsilon)c_i^n(\lambda^*(\mathcal{L}_0))^{(1-\varepsilon)y}$$
, all  $y > 0$ .

To solve the system (N) for a given .26. we treat it for each fixed value of X as a linear programming program (L0 and see if the optimal solution3 has c\ > 0. Now we numerically locate an approximation Â\*(-26) to the maximal value

<sup>3</sup> Since all the constraints in (L¿i) are homogeneous except the last constraint c2 < 1 , and since taking all cj = 0 is always a feasible solution, the optimal solution has either c2 = 0 or c2 = 1 .

X\* (.26) by a bisection search, starting from the a priori bounds 1 < X\* < 2, such that

$$\hat{\lambda}^*(\mathscr{L}_0) \le \hat{\lambda}^*(\mathscr{L}_0) \le \hat{\lambda}^*(\mathscr{L}_0) + 10^{-6}.$$

The a priori upper bound X\* < 2 follows because a 3x + 1 tree has at most two branches at each node, hence no more than 2k nodes at depth k ; hence all (¡)k(y) < 2y . We discard any system J26 having X\* < 1.

It remains to choose .26 to maximize A\* (-26), over all systems .26 derivable from Krasikov's inequalities J^ . This seems to be a difficult problem which very likely does not have a nice answer. The splitting procedure and the ptruncation operation interact in a complicated fashion, as we now show.

# 3. Solving linear programs

We consider several splitting procedures based on heuristic splitting rules. The simplest case to consider is No Splitting: directly /¿-truncate the original inequalities (2.6). The resulting values A\* (.26) appear in Table 3.1, up to k = 9.

| K        | y'k      |
|----------|----------|
| 1.330924 | 0.412428 |
| 1.455956 | 0.541967 |
| 1.506537 | 0.591237 |
| 1.523923 | 0.607790 |
| 1.543372 | 0.626086 |
| 1.553768 | 0.635771 |
| 1.561429 | 0.642867 |
| 1.568114 | 0.649031 |

Table 3.1. Krasikov lower bounds: No Splitting

This table gives also the corresponding value for y in (1.3), which is computed for X = X\*(5?o) by

(3.1) 
$$\gamma = \log_2(\lambda) = \frac{\log \lambda}{\log 2}.$$

In Table 3.2 we give an optimal solution to the linear program (Lf) for k = 2 and 3, for X = X\*0(5?o) ■

Table 3.2. Optimal L. P. solution: No Splitting (k = 2,3)

| c\ = 1.771362 | c\ = 2.516443  | c\ = 1.037679     | c\ = 1.489515  |
|---------------|----------------|-------------------|----------------|
| c¡ = 1.000000 | c\x =2.119809  | .14 _<br>1.187108 | c]7 = 2.679816 |
| c¡ = 1.564538 | c20 = 2.199682 | c323= 1.000000    | c26= 1.961256  |
| depth k = 2   |                | depth k = 3       |                |

A theoretical upper bound for the value of X\*(S?) attainable using the No Splitting rule on Sk for any k is X = 1.596823, the positive root of

(3.2) 
$$1 = \lambda^{-2} + \frac{1}{3}(\lambda^{\alpha-2} + 1), \quad \alpha = \log_2 3.$$

To show this, note that (2.9b) implies that

(3.3) 
$$c_{k-1}^n \le \frac{1}{3} (c_k^n + c_k^{n+3^{k-1}} + c_k^{n+2 \cdot 3^{k-1}}).$$

The No Splitting inequalities (2.9a) are

$$(3.4a) c_k^m \le c_k^{4m} + c_{k-1}^{(4m-2)/3} \lambda^{\alpha-2} \text{if } m \equiv 2 \pmod{9},$$

$$(3.4b) c_k^m \le c_k^{4m} \text{if } m \equiv 5 \pmod{9},$$

$$(3.4c) c_k^m \le c_k^{4m} + c_{k-1}^{(2m-1)/3} \text{if } m \equiv 8 \pmod{9}.$$

$$(3.4b) c_{\nu}^{m} \leq c_{\nu}^{4m} \text{if } m \equiv 5 \pmod{9},$$

(3.4c) 
$$c_k^m \le c_k^{4m} + c_{k-1}^{(2m-1)/3}$$
 if  $m \equiv 8 \pmod{9}$ .

Let

$$\tilde{c}_k = \sum_{m \in [3^k]} c_k^m.$$

Then, adding up all the inequalities (3.4) over  $\{m: m \in [3^k]\}$  and substituting (3.3) on the right side of the resulting inequality yields

$$\tilde{c}_k \le \tilde{c}_k \lambda^{-2} + \frac{1}{3} \tilde{c}_k (\lambda^{\alpha - 2} + 1).$$

Since  $\tilde{c}_k > 0$ , the upper bound (3.2) on  $\lambda$  follows. The k = 9 bound in Table 3.1 is quite close to the upper bound  $\lambda \doteq 1.596823$ .

Next we consider the effect of splitting some terms in (2.6). We start with Advanced Splitting: if a term  $c_i^n(y')$  is advanced, i.e., y' > y, then split it. Do this until no more splitting is possible, which occurs when all remaining advanced terms are  $c_1^2$ . Advanced Splitting appears reasonable because  $\mu$ truncation only weakens advanced terms. The resulting optimal values  $\hat{\lambda}^*(\mathcal{L}_0)$ and exponents y for Advanced Splitting appear in Table 3.3. It shows that splitting terms helps in getting better exponent bounds, and these bounds exceed the theoretical limit possible using the No Splitting rule.

TABLE 3.3. Krasikov lower bounds: Advanced Splitting

| k | $\lambda_k^*$ | $\gamma_k^*$ |
|---|---------------|--------------|
| 2 | 1.330924      | 0.412428     |
| 3 | 1.454167      | 0.540193     |
| 4 | 1.533045      | 0.616400     |
| 5 | 1.598484      | 0.676704     |
| 6 | 1.651222      | 0.723534     |
| 7 | 1.688407      | 0.755663     |
| 8 | 1.716310      | 0.779311     |
| 9 | 1.738468      | 0.797817     |

In Table 3.4 we give optimal solutions to the linear program  $(L_{\lambda})$  for k=2and 3 for  $\lambda = \hat{\lambda}^*(\mathcal{L}_0)$ .

TABLE 3.4. Optimal L. P. solution: Advanced Splitting (k = 2, 3)

| $c_2^2 = 1.771362$ | $c_3^2 = 2.665871$    | $c_3^5 = 1.193517$    | $c_3^8 = 1.809290$    |
|--------------------|-----------------------|-----------------------|-----------------------|
| $c_2^5 = 1.000000$ | $c_3^{11} = 2.114611$ | $c_3^{14} = 1.260696$ | $c_3^{17} = 2.661316$ |
| $c_2^8 = 1.564538$ | $c_3^{20} = 2.523814$ | $c_3^{23} = 1.000000$ | $c_3^{26} = 2.061603$ |
| depth k = 2        |                       | depth k = 3           | _                     |

| k | $\lambda_k^*$ | $\gamma_k^*$ |
|---|---------------|--------------|
| 2 | 1.353400      | 0.436589     |
| 3 | 1.527333      | 0.611015     |
| 4 | 1.583694      | 0.663294     |
| 5 | 1.641865      | 0.715335     |
| 6 | 1.674310      | 0.743566     |
| 7 | 1.702186      | 0.767388     |
| 8 | 1.727744      | 0.788890     |
| 9 | 1.746603      | 0.804552     |

TABLE 3.5. Krasikov lower bounds: 8 (mod 9) Splitting

This splitting rule is not optimal. In the case k=2 it fails to do as well as Krasikov's bound  $\gamma=.43$ , which he analytically derived from the k=2 inequalities.

We next consider 8 (mod 9) Splitting: split every term  $c_j^n(y)$  having  $n \equiv 8 \pmod{9}$ , and also split any advanced term that can be split. For k = 2 this agrees with the splitting rule that Krasikov [3] implicitly used. The bounds we obtain for  $\hat{\lambda}^*(\mathcal{S}_0)$  for 8 (mod 9) Splitting are given in Table 3.5; they are superior to the Advanced Splitting bounds.

In Table 3.6 we give the optimal solutions for k=2 and 3 for the linear program  $(L_{\lambda})$  for  $\lambda=\hat{\lambda}^*(\mathcal{L}_0)$ , and in Table 3.7 we give the value for k=4. We notice a regularity in these optimal solutions, namely that all  $c_j^n=1$  when  $n\equiv 8\pmod 9$ . It seems nonintuitive that splitting all  $k\pmod 9$  functions, even when they have a retarded argument, yields a larger value of  $k \pmod 9$  than that obtained by not splitting terms with a retarded argument, but it so proves.

TABLE 3.6. Optimal L. P. solution: 8 (mod 9) Splitting (k = 2, 3)

| $c_2^2 = 1.831692$ | $c_3^2 = 2.701465$    | $c_3^5 = 1.064138$    | $c_3^8 = 1.000000$    |
|--------------------|-----------------------|-----------------------|-----------------------|
| $c_2^5 = 1.000000$ | $c_3^{11} = 2.332747$ | $c_3^{14} = 1.158062$ | $c_3^{17} = 1.000000$ |
| $c_2^8 = 1.000000$ | $c_3^{20} = 2.482365$ | $c_3^{23} = 1.000000$ | $c_3^{26} = 1.000000$ |
| depth $k=2$        | -                     | depth $k = 3$         | -                     |

We experimented with Partially Optimized Greedy Splitting: for each given inequality, compute which single terms will increase  $\lambda^*$  when split individually, then split all of these simultaneously for all inequalities, and iterate until either  $\lambda^*$  does not increase or else no more single terms improve  $\lambda^*$  when split. In fact this procedure continued to improve  $\lambda^*$  in smaller and smaller increments with no sign of terminating, so we halted the process when  $\lambda^*$  increased by less than .0001 in one step. This method improves on 8 (mod 9) Splitting for all  $k \geq 4$  that we tried. However, the regularity in an optimal solution of  $(L_{\lambda})$  that all  $c_j^n = 1$  when  $n \equiv 8 \pmod{9}$  does not hold. For k = 9 it gave the exponent  $\gamma = .810454$  when we halted it. The resulting linear program<sup>4</sup> gives a proof of Theorem 1.1.

<sup>&</sup>lt;sup>4</sup>Implementations of Partially Optimized Greedy Splitting are sensitive to roundoff error in implementing the decision rule for which terms to split, so that our particular computation may not be easily reproducible. The splitting rule used in 8 (mod 9) Splitting avoids this issue, allowing the exponent .804 to be more easily checked.

Table 3.7. Optimal L. P. solution: 8 (mod 9) Splitting (k = 4)

$$\begin{array}{c} c_4^2 = 3.179753 & c_4^5 = 1.313029 & c_4^8 = 1.000000 \\ c_4^{29} = 2.790878 & c_4^{32} = 1.434117 & c_4^{35} = 1.000000 \\ c_4^{56} = 3.354117 & c_4^{59} = 1.237611 & c_4^{62} = 1.000000 \\ c_4^{11} = 2.588165 & c_4^{14} = 1.337320 & c_4^{17} = 1.000000 \\ c_4^{38} = 2.647338 & c_4^{41} = 1.267799 & c_4^{44} = 1.000000 \\ c_4^{65} = 2.508088 & c_4^{68} = 1.112751 & c_4^{71} = 1.000000 \\ c_4^{20} = 3.293192 & c_4^{23} = 1.031927 & c_4^{26} = 1.000000 \\ c_4^{47} = 3.596892 & c_4^{50} = 1.055520 & c_4^{53} = 1.000000 \\ c_4^{74} = 3.104038 & c_4^{77} = 1.000000 & c_4^{80} = 1.000000 \\ 2 & (\text{mod } 9) & 5 & (\text{mod } 9) & 8 & (\text{mod } 9) \\ \end{array}$$

Finally we considered Ultimate Splitting: continue splitting until all terms are c2 for various values of j. At each level there remain theree variables c2+x, c2+f , c?\*? , and the latter two are then eliminated by substituting the inequalities (2.3) for them. In this way we get a linear program (L¿) that involves only the k variables {cj: 1 < j < k}. Table 3.8 gives the values of X\*(S?) and y obtained, up to k = 6. It seems evident that the exponents y are converging to a limit below 1. This procedure splits an exponential number of times and, empirically, Table 3.8 indicates that this discards too much information to get y —> 1 as k —> oo.

Table 3.8. Krasikov lower bounds: Ultimate Splitting

| K        | y'k      |
|----------|----------|
| 1.353400 | 0.436589 |
| 1.527463 | 0.611137 |
| 1.530090 | 0.613616 |
| 1.530094 | 0.613620 |
| 1.530094 | 0.613620 |

## 4. KrASIKOV'S CONJECTURE

Krasikov [3] conjectures that, for any e > 0, bounds of the form

(4.1) 
$$\pi_a(x) \ge x^{1-\varepsilon} \quad \text{for } x \ge x_0(a)$$

can be derived from the Krasikov inequalities (mod 3^), for sufficiently large k. This seems undoubtedly true. The result could potentially be rigorously proved by guessing a feasible solution to a suitable family of linear programs (Lt) derived by the method of §3. To do this, one hopes to find systems of inequalities (2.7) such that (L¿) has regularities in the optimal solutions of such linear programs.

| 2*Âk     | n        |
|----------|----------|
| 1.353400 | 0.436589 |
| 1.527595 | 0.611262 |
| 1.612286 | 0.689108 |
| 1.662760 | 0.733580 |
| 1.694451 | 0.760818 |
| 1.720191 | 0.782569 |
| 1.744963 | 0.803196 |
| 1.761532 | 0.816831 |

Table 4.1. Krasikov lower bounds: No truncation of advanced terms

What is the limit of the linear programming method using just the Krasikov inequalities J^ of level kl Consider the following linear program (L^7) which does no truncation:

$$(\mathbf{L}_k^{\text{NT}}) \left\{ \begin{array}{ll} \underset{k}{\text{maximize}} \ c_1^2 \\ c_k^m \leq c_k^{4m} \lambda^{-2} + c_{k-1}^{(4m-2)/3} \lambda^{\alpha-2} & \text{if } m \equiv 2 \; (\text{mod } 9) \,, \\ c_k^m \leq c_k^{4m} \lambda^{-2} & \text{if } m \equiv 5 \; (\text{mod } 9) \,, \\ c_k^m \leq c_k^{4m} \lambda^{-2} + c_{k-1}^{(2m-1)/3} \lambda^{\alpha-1} & \text{if } m \equiv 8 \; (\text{mod } 9) \,, \\ c_j^n \leq c_{j+1}^{n+l \cdot 3^j} \,, & \text{all } n \in [3^j] \,, \ l = 0 \,, \, 1 \,, \, 2 \,; \ 1 \leq j \leq k-1 \,, \\ c_j^1 \geq 0 \,, & \text{all } n \in [3^j] \,, \ 1 \leq j \leq k \,, \\ c_1^2 \leq 1 \,. \end{array} \right.$$

Now maximize A where (L^T) has a feasible solution with c\ = 1. Approximations ¿'(L^7) to the resulting quantities A\*(L^T) are given in Table 4.1, for 2 < k < 9. The values in Table 4.1 exceed all the lower bounds in §3.

It seems intuitively reasonable that the bounds A\*(L^T) should be theoretical upper bounds for the optimal value of A for any linear program (L¿) obtained by splitting from (2.6) with fixed k , with no truncation done. So far, we cannot prove this, although it is true on all examples we computed. However, we also have examples showing that, for linear programs (L¿) derived by splitting alone, with no truncation done, splitting a term can sometimes increase X\*. For definiteness we state a weaker conjecture.

Conjecture 4.1. For any linear program (L¿) derived by repeated splitting from the Krasikov inequalities J% (possibly using also J\*j for 1 < I < k) and then truncating, one has

$$\lambda^*(\mathbf{L}_k^{\mathrm{NT}}) \geq \lambda^*(\mathbf{L}_{\lambda}).$$

We note that A\*(L^T) are strictly increasing in k. This property is easy to prove, for a feasible solution to (L^T) can be constructed from a feasible solution to (L^J, ) by letting

$$c_k^m = c_k^{m+3^{k-1}} = c_k^{m+2\cdot 3^{k-1}} := c_{k-1}^m$$

for all m e [3k]. Furthermore, this feasible solution can be shown to be not

optimal5 for (L^T), hence

$$\lambda^*(\mathbf{L}_k^{\mathrm{NT}}) > \lambda^*(\mathbf{L}_{k-1}^{\mathrm{NT}})$$

The nontruncated linear program (Lj^17) is of a particularly simple form. If Conjecture 4.1 is true, then a necessary condition for Krasikov's Conjecture to hold is

$$\lambda^*(\mathbf{L}_k^{\rm NT}) \to 2 \quad \text{as } k \to \infty.$$

Now consider (L^7) and introduce the averaged variables:

(4.4) 
$$\overline{c}_{j,k} := \frac{1}{3^{j-1}} \sum_{m \in [3^j]} c_j^m.$$

Adding up all the J¿-equations in (L^7) yields

$$\overline{c}_{k,k} \le \overline{c}_{k,k} \lambda^{-2} + \frac{1}{3} \overline{c}_{k-1,k} (\lambda^{\alpha-1} + \lambda^{\alpha-2}).$$

At an optimal solution of (Lj^7), all of the m = 2, 5, 8 (mod 9) inequalities in (Lj^7) must hold with equality; hence (4.5) then holds with equality. Conversely, if (4.5) holds with equality for a feasible solution of (L^17), so must all of the w = 2,5,8 (mod 9) inequalities in (L^7). It follows that a necessary and sufficient condition for (4.3) to hold is that (L^17) have optimal solutions satisfying

$$(4.6) \frac{\overline{c}_{k-1,k}}{\overline{c}_{k,k}} \to 1 as k \to \infty.$$

Can any of the splitting methods of §3 be used to prove Krasikov's Conjecture? By (3.2), the No Splitting inequalities are not strong enough to yield (4.1). A proof of (4.1 ) definitely requires that some kind of nontrivial splitting rule be used. Both Advanced Splitting and 8 (mod 9) Splitting empirically appear to retain enough information to derive (4.1). However, there is no obvious pattern in the optimal solutions to such (L¿).

One can experiment with splitting rules that yield optimal solutions to (L¿) having a nice structure. For example, 8 (mod 9) Splitting had optimal solution with cf = 1 for all m = 8 (mod 9). We checked that splitting all terms that were 5 or 8 (mod 9) and forcing the solutions to have cf = 1 for all m = 5 or 8 (mod 9) by adding extra equality constraints led to little loss on the exponent: we obtained y = .788 for k = 9, compared with .804 for 8 (mod 9) Splitting. In this approach splitting is essentially being used to eliminate variables in the linear program. The results for Ultimate Splitting demonstrate that there are limitations to the amount of elimination of variables allowed using this approach.

These experiments show that the bounds implied by systems of difference inequalities for nondecreasing functions have a surprising complexity. It seems a fruitful area for further study.

<sup>5</sup>This holds because some inequality in J^ is strict for these values. Otherwise, all £•£■\_, = c™+i = c™\_?f'3 , and by downward induction on k, all c^ are equal, which contradicts optimality for k = 2 .

### BIBLIOGRAPHY

- 1. D. Applegate and J. C. Lagarias, Density bounds for the 3x + 1 problem, I. Tree-search method, Math. Comp. 64 (1995), 411-426.
- 2. R. E. Crandall, On the " 3x + 1 " problem, Math. Comp. 32 (1978), 1281-1292.
- 3. I. Krasikov, How many numbers satisfy the 3x + 1 conjecture?, Internat. J. Math. Math. Sei. 12(1989), 791-796.
- 4. J. C. Lagarias, The 3x+\ problem and its generalizations, Amer. Math. Monthly 92(1985), 3-21.
- 5. J. W. Sander, On the (3N + \)-conjecture, Acta Arith. 55 (1990), 241-248.
- 6. G. Wirsching, An improved estimate concerning 3N + 1 predecessor sets, Acta Arith. 63 (1993), 205-210.

AT&T Bell Laboratories, Murray Hill, New Jersey 07974 E-mail address, D. Applegate: davidcOreseaxch.att.com

E-mail address, J. C. Lagarias: jclC5research.att.com