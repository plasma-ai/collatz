---

A Note on the  $3x + 1$  Problem

Author(s): I. Korec and Š. Znám

Source: *The American Mathematical Monthly*, Vol. 94, No. 8 (Oct., 1987), pp. 771-772

Published by: Taylor & Francis on behalf of the Mathematical Association of America

Stable URL: <https://www.jstor.org/stable/2323419>

Accessed: 22-09-2026 21:18 UTC

---

JSTOR is a not-for-profit service that helps scholars, researchers, and students discover, use, and build upon a wide range of content in a trusted digital archive. We use information technology and tools to increase productivity and facilitate new forms of scholarship. For more information about JSTOR, please contact [support@jstor.org](mailto:support@jstor.org).

Your use of the JSTOR archive indicates your acceptance of the Terms & Conditions of Use, available at <https://about.jstor.org/terms>

*Taylor & Francis, Mathematical Association of America* are collaborating with JSTOR to digitize, preserve and extend access to *The American Mathematical Monthly*

**COROLLARY.** Let  $m \geq 2$  and  $(k, m) = 1$ . Then every sufficiently large integer is the sum of a bounded number of primes  $p \equiv k \pmod{m}$ .

*Proof.* Let  $Q = \{p \equiv k \pmod{m}\}$ . By the prime number theorem for arithmetic progressions,  $Q(x) \sim \pi(x)/\varphi(m)$ , and so  $Q$  contains a positive proportion of the primes. The result now follows immediately from the Theorem.

Using probability methods, Wirsing [6] proved that there exists a sequence  $Q$  of primes such that  $\lim_{x \rightarrow \infty} Q(x)/\pi(x) = 0$  and every sufficiently large odd number is a sum of three primes belonging to  $Q$ . It is an open problem to construct an explicit example of a set  $Q$  of primes such that  $\lim_{x \rightarrow \infty} Q(x)/\pi(x) = 0$  and every  $n \geq 2$  is a sum of at most  $h$  elements of  $Q$ .

#### REFERENCES

1. 1. J.-M. Deshouillers, Sur la Constante de Šnirel'man, *Séminaire Delange-Pisot-Poitou* 1975/76, pp. G16-01–G16-06, Paris, 1976.
2. 2. L.-K. Hua, Introduction to Number Theory, Springer-Verlag, Berlin, 1982.
3. 3. G. J. Rieger, Über eine Verallgemeinerung des Waringschen Problems, *Math. Zeit.*, 58 (1953) 281–283.
4. 4. L. G. Shnirel'man, Ob Additivikh Svoistvakh Chisel (On Additive Properties of Numbers), *Izv. Donskovo Politekh Inst.*, 14 (1930), 3–27.
5. 5. R. C. Vaughan, On the Estimation of Schnirelman's Constant, *J. Reine Angew. Math.*, 290 (1977), 93–108.
6. 6. E. Wirsing, Thin Subbases, preprint.

---

## A Note on the $3x + 1$ Problem

I. KOREC and Š. ZNÁM

*MFF University of Komensky, Bratislava, Czechoslovakia*

Let  $N^+$  be the set of all positive integers. For an  $x$  from  $N^+$  put

$$f(x) = \begin{cases} 3x + 1 & \text{if } x \text{ is odd} \\ x/2 & \text{if } x \text{ is even} \end{cases}$$

The following conjecture, usually called the “ $3x + 1$  conjecture,” is well known: For every natural  $x$  there exists such  $i$  that  $f^i(x) = 1$ , where  $f^i$  means the  $i$ th iterate of the function  $f$ . Many results concerning this conjecture are known: see [1].

Let  $X, Y$  be sets of positive integers. We write  $X < Y$  if for every  $x \in X$ , there exists  $y \in Y$  and  $i, j$  such that  $f^i(y) = f^j(x)$ . Using this symbol, the  $3x + 1$  conjecture can be formulated as follows:  $N^+ < \{1\}$ .

For  $a, m \in N^+$  denote  $a \pmod{m} = \{z \in N^+; z \equiv a \pmod{m}\}$ . The aim of our note is to prove the following.

**THEOREM.** *Let  $p$  be an odd prime such that 2 is a primitive root modulo  $p^2$ . Then for all positive integers  $a$  and  $n$  with  $p + a$  we have  $N^+ < a(\text{mod } p^n)$ .*

Obviously, if  $N^+ < Y$  and the  $3x + 1$  conjecture holds for all members of  $Y$ , then it is true for all natural numbers. The theorem reduces checking the problem to a set that is of arbitrarily small asymptotical density. Primes which satisfy the assumption of the theorem are, for example,  $p = 3, 5, 11, 13, 19, 29, \dots$ .

*Proof of Theorem.* Let  $x$  be a fixed number from  $N^+$ . We have to find nonnegative integers  $i$ ,  $j$ , and  $z$  such that

$$f^i(a + zp^n) = f^j(x). \quad (1)$$

We shall try to choose  $j$  so that  $u = f^j(x)$  is not divisible by  $p$ . If  $p + x$ , then we can put  $j = 0$ ; thus  $u = x$ . If  $p|x$ , then  $x$  can be written in the form

$$x = (2b - 1) \cdot p \cdot 2^{n-1}$$

for some  $b, n \in P$ . In this case we put  $j = n$  and get

$$u = f^n((2b - 1) \cdot p \cdot 2^{n-1}) = f((2b - 1) \cdot p) = 6bp - 3p + 1,$$

which is not divisible by  $p$ .

Hence, obviously, it will be sufficient to find  $i$  and  $z$  in such a way that

$$a + z \cdot p^n = 2^i \cdot u. \quad (2)$$

If we take a fixed  $i$ , then by (2) is  $z$  uniquely determined. Because  $z$  should be an integer, we have to have

$$a \equiv 2^i \cdot u \pmod{p^n}, \quad (3)$$

and in order to have a nonnegative  $z$ , the inequality

$$a \leq 2^i \cdot u \quad (4)$$

must hold. Since 2 is a primitive root modulo  $p^2$ , it is a primitive root modulo  $p^n$  as well (see, for example [2], Chapter 6, § 2.e). Therefore, since  $p + a, p + u$ , the congruence (3) is solvable and some of its solutions also satisfy (4). Thus for  $z$  determined by (2), (1) also holds and the proof of Theorem is finished.

*Remark.* We have constructed a larger set of residue classes with the same property as those above. For example, we have proved  $N^+ < 1(\text{mod } 4)$ ; moreover, in this case for every  $x \in N^+$ , there is an  $i$  such that  $f^i(x) \in 1(\text{mod } 4)$ . Furthermore, we have also constructed a set  $X$  of asymptotical density 0 with the property

$$N^+ < X.$$

**REFERENCES**

1. 1. J. C. Lagarias, The  $3x + 1$  Problem and its Generalizations, Amer. Math. Monthly, 92, (1985) 3–23.
2. 2. I. M. Vinogradov, Elements of Number Theory (in Russian), Nauka, Moscow 1965 (English translation: Elements of Number Theory, Dover Publications, New York, 1956).