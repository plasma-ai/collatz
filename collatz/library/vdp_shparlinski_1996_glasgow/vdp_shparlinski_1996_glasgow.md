# ON LINEAR RECURRENCE SEQUENCES WITH POLYNOMIAL COEFFICIENTS

by A. J. VAN DER POORTEN and I. E. SHPARLINSKI

(Received 4 October, 1994)

**1. Introduction.** We consider sequences  $(A_n)$  defined over the field  $\mathbb{Q}$  of rational numbers and satisfying a linear homogeneous recurrence relation

$$S_0(h)A_{h+n} = S_1(h)A_{h+n-1} + \dots + S_n(h)A_n, \quad h = 0, 1, \dots, \quad (1)$$

with polynomial coefficients  $S_j$ . We shall assume without loss of generality, as we may, that the  $S_j$  are defined over  $\mathbb{Z}$  and the initial values  $A_0, A_1, \dots, A_{n-1}$  are integer numbers.

Also, without loss of generality we may assume that  $S_0$  and  $S_n$  have no non-negative integer zero. Indeed, any other case can be reduced to this one by making a shift  $h \mapsto h - l - 1$  where  $l$  is an upper bound for zeros of the corresponding polynomials (and which can be effectively estimated in terms of their heights).

There are a great many familiar sequences satisfying recurrence equations of the present kind (see, say, [6], [11], [17]). Indeed,  $(A_h)$  is always the sequence of Taylor coefficients of a formal power series satisfying a linear differential equation with coefficients which are rational functions; a particular case is that of a power series representing an algebraic function (note [17, Theorem 2.1]).

Here we obtain a lower bound for the growth of such sequences. In the special case of recurrence sequences, thus the present sequences with constant coefficients, quite sharp results have been obtained. But even there we do not as yet have an effectively computable exponential lower bound in every case (see [3], [7], [11], [12], [13], [14]).

The height  $H(a)$  of a rational number  $a = r/s$ , where  $\gcd(r, s) = 1$ , is given by  $\max(|r|, |s|)$ . We write  $H_N(A)$  for the maximum  $\max(H(A_0), \dots, H(A_{N-1}))$ .

Let  $\|A\|$  be an upper bound for the height of the initial values  $A_0, \dots, A_{n-1}$ ; that is,  $\|A\| = H_n(A)$ .

It should be well known that if  $H_N(A)$  is bounded then  $(A_h)$  is a periodic sequence; it is therefore a rather special linear recurrence sequence with constant coefficients. The first part of the theorem below gives a quantitative form of this statement (and relies on its qualitative form given in Lemma 1).

Then, in the second part of the theorem we show, by using a modification of the approach of [16], that in the opposite case, that is when  $H_N(A) \rightarrow \infty$ , it is possible to obtain a fairly weak but effectively computable lower bound for  $H_N(A)$ .

We define the length  $L(S)$  of a polynomial  $S(h) \in \mathbb{Z}[h]$  as the sum of the absolute value of its coefficients. Set

$$L = \max\{\mathcal{L}(S_0), \mathcal{L}(S_1), \dots, \mathcal{L}(S_n)\}, \quad d = \max\{\deg S_0, \deg S_1, \dots, \deg S_n\}.$$

**THEOREM.** Let  $(A_h)$  be a sequence of rationals.

(1) If  $H_N(A)$  is bounded, then  $(A_h)$  is pure periodic with minimal period

$$\tau \leq \exp((6n \log n)^{1/2}),$$

and thus

$$H_N(A) \leq \|A\| \exp(O(\tau \log L + d\tau \log \tau)).$$

(2) If  $H_N(A) \rightarrow \infty$  then there exists an effective absolute constant  $C > 0$  such that

$$H_N(A) > C \left( \frac{\log N}{d \log(L \log N)} \right)^{1/(2n+2)}.$$

These two statements result in an effective test to check whether  $H_N(A)$  is bounded, and therefore whether  $(A_h)$  is periodic. This result is a direct generalization of Theorem 3 of [2] dealing with the corresponding question for sequences satisfying linear recurrence relations with constant coefficients.

**2. Bounded  $H_N(A)$ .** Here we are dealing with the first case of the theorem. Below we refer to the generating function

$$f(X) = \sum_{h=0}^{\infty} A_h X^h.$$

**LEMMA 1.** Let  $(A_h)$  be a sequence of rationals, and suppose that  $H_N(A)$  is bounded. Then  $(A_h)$  is eventually periodic and thus is a sequence satisfying a linear homogeneous recurrence relation with constant coefficients.

*Proof.* Since inter alia there are only finitely many denominators among the  $A_h$  we may multiply by their lowest common multiple. Thus we lose no generality in supposing that the  $A_h$  are integers. Then a theorem of Carlson and Pólya reports (see the comments on Problem 165, Part VIII in Pólya and Szegő [9]; and for more general results see the related discussion of Amice [1, Chapter 5]) that the generating function  $f(X)$  is either rational or has the unit circle as a natural boundary.

On the other hand it is well known (see for example [5] but note that this result can also be found in [17]), that the generating function satisfies a linear differential equation with polynomial coefficients (Lemma 2 below gives a slightly more precise form of this statement). Functions satisfying a linear differential equation with polynomial coefficients do not have a natural boundary. Hence if  $H_N(A)$  is bounded then  $f(X)$  must represent a rational function.

So the sequence  $(A_h)$  satisfies a linear homogeneous recurrence relation with constant coefficients and so, from some  $h$  on, the  $A_h$  are given by a generalised power sum

$$A_h = \sum_{i=1}^m P_i(h) \alpha_i^h. \tag{2}$$

Since the  $A_h$  are integers and are bounded it follows that the roots  $\alpha_i$  must be roots of unity and that the polynomial coefficients  $P_i(h)$  must be constants. Hence the sequence  $(A_h)$  is, as asserted, eventually periodic.  $\square$ 

**LEMMA 2.** The function  $f(X)$  satisfies a differential equation

$$\sum_{i=0}^d R_i(X) f^{(i)}(X) = R_{-1}(X),$$

where the  $R_i(X)$ ,  $i = -1, 0, \dots, d$ , are polynomials with coefficients not all equal to zero and of degree at most  $n$ .

*Proof.* Having defined the differential operators

$$D_i = \frac{d^i}{i! dX^i}, \quad i = 0, 1, \dots,$$

one sees that

$$D_i f(X) = \sum_{h=0}^{\infty} A_h \binom{h}{i} X^{h-i}, \quad i = 0, 1, \dots$$

(under the standard agreement that  $\binom{h}{i} = 0$  for  $h < i$ ). Further, we define the coefficients  $t_{i,j}$  by the representations

$$T_j(X) = \sum_{i=0}^d t_{i,j} \binom{h}{i} X^i, \quad j = 0, \dots, n,$$

where  $T_n(X) = S_n(X)$  and  $T_j(X) = -S_j(X)$ ,  $j = 1, \dots, n-1$ . Therefore, from (1) we obtain

$$\begin{aligned} \sum_{j=0}^n \sum_{i=0}^d t_{i,j} X^i D_i \sum_{h=0}^{\infty} A_{h+j} X^h &= \sum_{j=0}^n \sum_{i=0}^d t_{i,j} \sum_{h=0}^{\infty} A_{h+j} \binom{h}{i} X^{h+j} \\ &= \sum_{h=0}^{\infty} X^h \sum_{j=0}^n A_{h+j} \sum_{i=0}^d t_{i,j} \binom{h}{i} \\ &= \sum_{h=0}^{\infty} X^h \sum_{j=0}^n A_{h+j} T_j(h) = 0. \end{aligned}$$

Multiplying the last identity by  $n!X^n$  and changing the order of the summation, we get

$$\sum_{i=0}^d R_i(X) f^{(i)}(X) = R_{-1}(X)$$

where

$$R_i(X) = \frac{n!}{i!} \sum_{j=0}^n t_{i,j} X^{n+i-j}, \quad i = 0, \dots, d,$$

and

$$R_{-1}(X) = \sum_{i=0}^d \frac{n!}{i!} \sum_{j=0}^n t_{i,j} X^{n+i-j} \sum_{h=0}^{j-1} A_h.$$

It is evident that at least one of the polynomials above is not identical to zero.  $\square$ 

*Proof of the theorem: Part 1.* As in the proof of Lemma 1 we obtain a representation (2) of the  $A_h$  as a power sum with the  $P_i(h)$  constants and the  $\alpha_i$  roots of unity,  $i = 1, \dots, m$ . Thus the only poles of the generating function  $f(X)$  are the reciprocals  $1/\alpha_i$ ,  $i = 1, \dots, m$ , and they are roots of unity. On the other hand, it follows from Lemma 2 that all poles of  $f(X)$  are zeros of the first non-zero polynomial among  $R_d, R_{d-1}, \dots, R_0$ . Each is of degree at most  $n$ . Therefore, the degree of the field extension  $\mathbb{Q}(\alpha_1, \dots, \alpha_m)$ , is at most  $n$ . Also, it is well known that if  $\alpha$  is a root of unity of degree  $N$  and  $T$  is the minimal positive integer  $t$  such that  $\alpha^t = 1$  —we shall refer to  $T$  as the period of  $\alpha$ —then  $\phi(T) = N$ , where  $\phi(T)$  is the Euler function. Thus if  $T_1, \dots, T_m$  are the periods of  $\alpha_1, \dots, \alpha_m$ , respectively, then  $\tau \leq \text{LCM}(T_1, \dots, T_m)$ . The maximal possible value of this

least common multiple is estimated in [2, Theorem 1] as  $\exp((6n \log n)^{1/2})$  and the bound for  $\tau$  follows.

Moreover,  $(A_h)$  is pure periodic. Assume that this is not so, and that  $k$  is minimal so that  $A_k \neq A_{k-\tau}$ . Then  $A_{k+r} = A_{k+r-\tau}$  for all integer  $r \geq 1$ . In particular, from (1) we obtain

$$\begin{aligned} S_0(k + l\tau)A_{k+n} - S_1(k + l\tau)A_{k+n-1} - \dots - S_n(k + l\tau)A_k \\ = S_0(k + l\tau)A_{k+l\tau+n} - S_1(k + l\tau)A_{k+l\tau+n-1} - \dots - S_n(k + l\tau)A_{k+l\tau} = 0 \end{aligned}$$

for all positive integers  $l$ . Therefore we have the polynomial identity

$$S_0(X)A_{k+n} - S_1(X)A_{k+n-1} - \dots - S_n(X)A_k = 0.$$

It yields

$$\begin{aligned} S_n(k - \tau)A_{k-\tau} &= S_0(k - \tau)A_{k+n-\tau} - S_1(k - \tau)A_{k+n-1} - \dots - S_{n-1}(k - \tau)A_{k-\tau+1} \\ &= S_0(k - \tau)A_{k+n} - S_1(k - \tau)A_{k+n-1} - \dots - S_{n-1}(k - \tau)A_{k+1} \\ &= S_n(k - \tau)A_k. \end{aligned}$$

As the polynomial  $S_n(h)$  has no integer positive zeros, we obtain  $A_{k-\tau} = A_k$ , and this contradiction shows that  $A_h = A_{h+\tau}$  for all  $h = 0, 1, \dots$ 

Finally, we notice that from (1) we have the representation

$$A_h = \frac{Q_h}{\prod_{k=0}^{h-n} S_0(k)}, \quad h = 0, 1, \dots,$$

where  $Q_h$  are integers satisfying the recurrence equation

$$Q_{h+n} = \sum_{i=1}^n S_i(h) Q_{h+n-i} \prod_{k=h-i+1}^h S_0(k), \quad h = 0, 1, \dots$$

Therefore,

$$|Q_{h+n}| \leq \sum_{i=1}^n (L(h+1)^d)^{i+1} |Q_{h+n-i}|, \quad h = 0, 1, \dots$$

Together with

$$\max\{|Q_0|, \dots, |Q_{n-1}|\} = \max\{|A_0|, \dots, |A_{n-1}|\} = \|A\|$$

we obtain the estimate  $|Q_{h+n}| \leq 2 \|A\| (L(h+1)^d)^{2h}$ . Also, of course we have

$$\left| \prod_{k=0}^h S_0(k) \right| \leq \prod_{k=0}^h L(k+1)^d = L^{h+1} ((h+1)!)^d.$$

Therefore  $H_h(A) \leq H_{h+n}(A) = \|A\| \exp(O(h \log L + dh \log h))$  for any  $h$ . On replacing  $h$  by  $\tau$  we obtain the asserted bound for  $H_N(A)$ .  $\square$ 

**3. Unbounded  $H_N(A)$ .** Here we consider Part 2 of the theorem:  $H_N(A) \rightarrow \infty$ . The proof relies on Lemmata 3–5 but first of all we recall some standard notation and several well known facts.

For a polynomial  $S(h) \in \mathbb{Z}[h]$ , beside its length  $\mathcal{L}(S)$ , we define its height  $H(S)$  simply as the maximum absolute value of its coefficients, and its Mahler measure as

$$\mathcal{M}(S) = s_0 \prod_{j=1}^{\deg S} \max\{1, |\sigma_j|\},$$

where  $s_0$  is the leading coefficient of  $S$  and the product is over all zeros of  $S$  repeated according to their multiplicity.

Then the following inequalities can be found in [8]:

$$H(S) \leq \mathcal{L}(S) \leq (\deg S + 1)H(S), \quad \mathcal{M}(S) \leq \mathcal{L}(S) \leq 2^{\deg S} \mathcal{M}(S).$$

For  $S(h)$ ,  $T(h) \in \mathbb{Z}[h]$ , it is evident that  $\mathcal{M}(ST) = \mathcal{M}(S)\mathcal{M}(T)$ , whence the previous inequalities yield

$$\mathcal{L}(S + T) \leq \mathcal{L}(S) + \mathcal{L}(T), \quad \mathcal{L}(ST) \leq 2^{\deg S + \deg T} \mathcal{L}(S)\mathcal{L}(T).$$

LEMMA 3. For every nonnegative integer  $l$  there are polynomials

$$S_{i,l}[h] \in \mathbb{Z}[h], \quad i = 1, \dots, n,$$

of degree at most  $ld$  and of length at most

$$L_l = n^l 2^{nl(l+1)/2} L^{nl}$$

such that

$$S'_0(h)A_{h+l} = S_{1,l}(h)A_{h+n-1} + \dots + S_{n,l}(h)A_h, \quad h = 1, 2, \dots$$

*Proof.* We use induction on  $l$ . For  $l \leq n - 1$  the assertion is trivial and for  $l = n$  we may set  $S_{i,n} = S_i S_0^{n-1}$ ,  $i = 1, \dots, n$ . It is clear that  $\deg S_{i,n} \leq nd$  and that

$$\mathcal{L}(S_{i,n}) \leq 2^{nd} \mathcal{M}(S_{i,n}) \leq 2^{nd} L^n \leq L_n, \quad i = 1, \dots, n.$$

For  $l > n$  we have

$$\begin{aligned} S'_0(h)A_{h+l} &= \sum_{j=1}^n S_j(h)S_0(h)^{j-1}A_{h+l-j} = \sum_{j=1}^n S_j(h)S_0(h)^{j-1} \sum_{i=1}^n S_{i,l-j}(h)A_{h+n-i} \\ &= \sum_{i=1}^n A_{h+n-i} \sum_{j=1}^n S_j(h)S_0(h)^{j-1} S_{i,l-j}(h), \end{aligned}$$

and we may set

$$S_{i,l} = \sum_{j=1}^n S_j S_0^{j-1} S_{i,l-j}.$$

But each term  $S_j S_0^{j-1} S_{i,l-j}$  in the last sum is a polynomial of degree at most  $ld$  and of length at most

$$\begin{aligned} \mathcal{L}(S_j S_0^{j-1} S_{i,l-j}) &\leq 2^{ld} \mathcal{M}(S_j S_0^{j-1} S_{i,l-j}) \\ &= 2^{ld} \mathcal{M}(S_j) \mathcal{M}(S_0)^{j-1} \mathcal{M}(S_{i,l-j}) \leq 2^{ld} L^n L_{l-j} \leq 2^{ld} L^n L_{l-1}. \end{aligned}$$

Hence

$$L_l \leq n 2^{ld} L^n L_{l-1} \leq n^l 2^{dl(l+1)/2} L^{nl},$$

It will be convenient to use a compact notation whereby we write

$$\mathcal{U}_h^j = A_h^{j_0} \dots A_{h+n-1}^{j_{h-1}^j}$$

for a monomial of total degree  $|j| = j_0 + \dots + j_{n-1}$  in  $n$  consecutive  $A$ 's.

LEMMA 4. For each pair of integers  $l \geq 0$  and  $k = |j|$  there is a polynomial

$$G_{j,l}[h] \in \mathbb{Z}[h], \quad j = (j_0, \dots, j_{n-1})$$

of degree at most  $kld$  and of length at most

$$\Lambda_{l,k} = n^{k(l+1)} 2^{dkl(l+3)/2} L^{knl}$$

such that

$$S_0^{kl}(h) A_{h+l}^k = \sum_{|j|=k} G_{j,l}(h) \mathcal{U}_h^j.$$

*Proof.* It follows from Lemma 3 that we may set

$$G_{j,l} = C(j) \prod_{i=0}^{n-1} S_{n-i,l}^{j_i}$$

where

$$C(j) = \frac{k!}{j_1! \dots j_{n-1}!} \leq n^k.$$

Therefore  $\deg G_{j,l} \leq kld$  and

$$\mathcal{L}(G_{j,l}) \leq n^k 2^{kld} M \left( \prod_{i=0}^{n-1} S_{n-i,l}^{j_i} \right) \leq n^k 2^{kld} L^k = n^{k(l+1)} 2^{dkl(l+3)/2} L^{knl}. \quad \square$$

LEMMA 5. A linear homogeneous system of  $M$  polynomial equations

$$\sum_{l=0}^M P_{j,l}(h) Q_l(h) = 0, \quad j = 1, \dots, M$$

with  $M+1$  unknowns  $Q_l$ , polynomials  $P_{j,l} \in \mathbb{Z}[h]$ ,  $l = 0, \dots, M$  and  $j = 1, \dots, M$ , of degree at most  $\delta$  and height at most  $H$ , has a nonzero solution in polynomials of degree at most  $\Delta = \delta M$  and of height at most  $((M+1)H)^{M+1}$ .

*Proof.* The data amounts to our having a linear homogeneous system of

$$(\delta + \Delta + 1)M < (\Delta + 1)(M + 1)$$

equations with coefficients whose absolute values do not exceed  $H$ , in the

$$(\Delta + 1)(M + 1)$$

unknown integer coefficients of the polynomials  $Q_l$  of degree at most  $\Delta$ . By "Siegel's lemma" such a system has a nonzero integer solution of height not exceeding  $((M+1)H)^{M+1}$  (see [4] for a survey of various sharpenings of this result).  $\square$ 

*Proof of the theorem: Part 2.* Set  $H_N(A) = Q$  and consider the polynomial

$$\Psi(\alpha) = \prod_{u=1}^Q \prod_{v=-Q}^Q (u\alpha - v)$$

of degree  $D = (2Q + 1)Q$ , and height  $H(\Psi) \leq 2^D Q^D < D^D$ . Define the sequence  $(W_h)$  by  $W_h = \Psi(A_h)$ . If  $\Psi(h) = \sum_{k=0}^D B_k h^k$  then, by Lemma 4 we have the representation

$$S_0^{D/l}(h) W_{h+l} = \sum_{k=0}^D B_k S_0^{(D-k)l}(h) \sum_{|j|=k} G_{j,l}(h) \mathcal{U}_h^j.$$

Hence we may write, for non-negative integer  $l$ ,

$$S_0^{D/l}(h) W_{h+l} = \sum_{|j| \leq D} P_{j,l}(h) \mathcal{U}_h^j, \quad h = 1, 2, \dots, \quad (3)$$

with polynomials  $P_{j,l}$  of degree at most  $ldD$  and of height at most

$$\begin{aligned} H_l(D) &= \max_{k=0, \dots, D} |B_k| 2^{(D-k)ld} L^{D-k} \Lambda_{l,k} \\ &= \max_{k=0, \dots, D} |B_k| 2^{(D-k)ld} L^{D-k} n^{k(l+1)} 2^{dkl(l+3)/2} L^{knl} \\ &\leq H(\Psi) n^{D(l+1)} 2^{dDl(l+3)/2} L^{Dnl} \leq \exp(c_1 dn \log LD \log D); \end{aligned}$$

here  $c_1 > 0$  is some absolute constant.

The number of  $j = (j_0, \dots, j_{n-1})$  with  $|j| \leq D$  is  $M = \binom{D+n}{n}$ . Accordingly, we consider the system of  $M$  equations

$$\sum_{l=0}^M P_{j,l}(h) Q_l(h) = 0, \quad j = 1, \dots, M,$$

in the  $M + 1$  unknowns  $Q_l(h)$ ,  $l = 0, \dots, M$ . By (3) we have that

$$\sum_{l=0}^M S_0^{D/l}(h) Q_l(h) W_{h+l} = 0, \quad h = 1, 2, \dots.$$

From the bounds for  $H_l(D)$  and Lemma 5 we see that for some  $m \leq M$  and some polynomials  $R_l \in \mathbb{Z}[h]$ ,  $l = 0, \dots, m$ , the sequence  $(W_h)$  satisfies a linear recurrence equation

$$\sum_{l=0}^m R_l(h) W_{h+l} = 0, \quad h = 1, 2, \dots, \quad (4)$$

of order  $m$  and with polynomial coefficients of height

$$H \leq \exp(c_2 dn \log LD^{n+1} \log D),$$

where  $c_2 > 0$  is some absolute constant.

Clearly,  $W_h = 0$  for  $h = 0, \dots, N-1$ . On the other hand, since  $H_N(A) \rightarrow \infty$  the sequence has nonzero values. But any integer zero of the polynomial  $R_m(h)$  is plainly at most  $H$  (because it divides the constant coefficient of  $R_m$ ). Hence, of  $m$  consecutive

values  $W_h$ ,  $h = H + 1, \dots, H + m$ , at least one must be nonzero. Thus  $H + m \geq N$ . The upper bounds for  $H$  and  $m$  now yield the result.  $\square$ 

**4. Several remarks.** As mentioned above, the theorem leads to an effective test to check whether the sequence  $(A_h)$  is periodic. It is enough to compute  $H_N(A)$  for some  $N$  for which the estimates of the first and the second parts of the theorem contradict one another.

Unfortunately, such an  $N$  is astronomically large, being multi-exponential with respect to all its parameters. Indeed, suppose we define the “input-size” as  $I = n \log \|A\| + nd \log L + 1$ . Then the minimal  $N$  up to which we have to compute  $H_N(A)$  is of order

$$N(I) = \exp \exp \exp(I^{1/2+\epsilon}).$$

For  $n$  fixed this can be reduced to  $N(I) = \exp \exp(I^{1+\epsilon})$ . A natural question is if one can do better. In particular we would like to stress the importance of the following problem.

**OPEN QUESTION 1.** *Is it possible to determine whether  $H_N(A) \rightarrow \infty$  in polynomial time  $T = I^{O(1)}$ ?*

For linear recurrence sequences over an arbitrary field  $\mathbb{K}$  it is natural to consider the number  $V_N(A)$  of different values among  $A_1, \dots, A_N$ , instead of the height  $H_N(A)$ .

It is not difficult to see that the method used here allows one to prove that the sum and product of any two linear recurrence sequences satisfying equations of the shape (1) over an arbitrary field  $\mathbb{K}$  are linear recurrence sequences of the same type with explicit bounds for the order of their corresponding equations and the degree of their coefficients. This is an explicit version of the well known fact that the set of all linear recurrence sequences satisfying equations of the shape (1) over an arbitrary field  $\mathbb{K}$  form a ring ([6], [11], [17]).

For example, in [15], the aforementioned result of [2] was generalized to linear recurrence sequences of algebraic numbers. Accordingly our results can be extended to this case as well.

Unfortunately, over an arbitrary field we cannot readily bound the maximal zero of a polynomial; yet that is a crucial point of the final part of our method.

On the other hand, if all the coefficients of the equation (1) over an arbitrary field  $\mathbb{K}$  are constant, then one can readily obtain

$$V_N(A) \geq N^{1/n}$$

for the number  $V_N(A)$  of different values among  $A_1, \dots, A_N$ . This holds provided that  $N \leq \tau$  where  $\tau$  is a period of the linear recurrence sequence, if such exists (for example in the case of a finite field  $\mathbb{K} = \mathbb{F}_q$ ); otherwise we formally set  $\tau = \infty$ . Indeed, if  $N \leq \tau$  then all  $N$  vectors  $(A_h, \dots, A_{h+n-1})$ ,  $h = 1, \dots, N$ , must be distinct, therefore  $V(N)^n \geq N$ . There are improvements on this idea in [16] in the case of a finite field  $\mathbb{K} = \mathbb{F}_q$ .

In respect of the general case we ask:

**OPEN QUESTION 2.** *Does the collection of all linear recurrence sequences, satisfying equations with leading coefficient  $S_0(h)$  without an integer zero, form a ring?*

field, independent of any bounds for the height of the polynomials coefficients or for their zeros. Certainly a most interesting generalization would be on sequences over  $p$ -adic fields. The following question could be the first step in this direction.

OPEN QUESTION 3. *Can the approach of this paper be adjusted to get non-trivial lower bounds in  $p$ -adic norms of sequences of rational numbers satisfying the equation (1)?*

ACKNOWLEDGMENT. The authors would like to thank the referee for many valuable comments, in particular, for the question about the possibility of a  $p$ -adic generalization.

This work was supported in part by grants from the Australian Research Council and a research agreement with Digital Equipment Corporation.

## REFERENCES

1. 1. Y. Amice, *Les nombres  $p$ -adiques* (Presses Universitaires de France, 1975).
2. 2. J. Berstel and M. Mignotte, Deux properties decidables des suites recurrences linéaires, *Bull. Soc. Math. France* **104** (1976), 175–184.
3. 3. J.-H. Evertse, On sums of  $S$ -units and linear recurrences, *Compositio Math.* **53** (1984), 225–244.
4. 4. M. R. Flahive, Integral solutions of linear systems, in *Number theory*, J.-M. De Koninck, ed. (Walter de Gruyter & Co., Berlin, 1989), 213–219.
5. 5. L. Lipshitz,  $D$ -finite power series, *J. Algebra* **122** (1989), 353–373.
6. 6. L. Lipshitz and A. J. van der Poorten, Rational functions, diagonals, automata and arithmetic, in *Number theory*, R. A. Mollin, ed., (Walter de Gruyter & Co., Berlin, 1990), 339–358.
7. 7. J. H. Loxton and A. J. van der Poorten, On the growth of recurrence sequences, *Math. Proc. Camb. Phil. Soc.* **81** (1977), 369–376.
8. 8. M. Mignotte, An inequality about irreducible factors of integer polynomials, *J. Number Theory* **30** (1988), 156–166.
9. 9. G. Pólya and G. Szegő, *Problems and theorems in analysis*, 4th edition, (Springer-Verlag, 1975).
10. 10. A. J. van der Poorten, Some facts that should be better known, especially about rational functions, in *Number theory and applications*, R. A. Mollin ed., (Kluwer Acad. Publ., The Netherlands, 1989), 497–528.
11. 11. A. J. van der Poorten, Power series representing algebraic functions, in *Séminaire de théorie des nombres, Paris 1990–91*, S. David, ed. (Birkhäuser, Boston, 1992), 241–262.
12. 12. A. J. van der Poorten and H. P. Schlickewei, Zeros of recurrence sequences, *Bull. Austral. Math. Soc.* **44** (1991), 215–223.
13. 13. A. J. van der Poorten and H. P. Schlickewei, Additive relations in fields, *J. Austral. Math. Soc.* **51** (1991), 154–170.
14. 14. A. J. van der Poorten and I. E. Shparlinski, On the number of zeros of exponential polynomials and related questions, *Bull. Austral. Math. Soc.* **46** (1992), 401–412.
15. 15. P. Robba, Zeros de suites recurrentes linéaires, *Groupe d'etude d'Analyse ultramétrique*, **13** (1977/78) 1–5.
16. 16. I. E. Shparlinski, On the distribution of values of recurring sequences and the Bell numbers in finite fields, *Europ. J. Combinatorics*, **12** (1991), 81–87.
17. 17. R. P. Stanley, Differentiably finite power series, *Europ. J. Combinatorics*, **1** (1980), 175–188.

CENTRE FOR NUMBER THEORY RESEARCH

SCHOOL OF MATHEMATICS, PHYSICS, COMPUTING AND ELECTRONICS