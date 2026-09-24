An upp er b ound for the G.C.D. of an and bn 1.

Y. Bugeaud P. Corvaja U. Zannier
It is a known amusing elementary problem to prove that, if an 1 divides bn 1 for every large positive integer n, then b is a power of a. (Here a; b are integers greater than 1.) This is a particular case of the so-called Hadamard Quotient theorem, concerning arbitrary recurrent sequences in place of fan 1g and fbn 1g (see [vdP1]). The general case was proved by A.J. van der Poorten [vdP2] by quite ingenuous arguments of p-adic nature and rather complicated auxiliary constructions. Nev- ertheless, the simple case under consideration (as well as the cases where the recurrences admit a dominant root), is capable of an elementary solution, obtained after expansion of the fraction (bn 1)=(an 1) by geometric series. Still another solution may be obtained using ideas from Algebraic Number Theory (e.g., if b is not of the form aj c2, we may nd primes p such that 1 = a p = p b and then it suces to take n = (p 1)=2 to obtain a contradiction). Anyway, none of these arguments leads to the stronger assertion which results by assuming only that an 1 divides bn 1 just for an innite set of integers n. Such a theorem was achieved in [CZ, Thm. 1], actually in greater generality, by using deep tools from Diophantine Approximation. These assertions may be considered as \exponential function" analogues of the well-known fact that if innitely many values f (n) divide g (n), for polynomials f; g, then g=f is a polynomial.

It is the object of the present note to remark that the same techniques enable one to obtain a more explicit result, bounding the cancellation in the fraction ( bn 1)=(an 1), which is represented by the G.C.D. of an 1 and bn 1. In fact, we shall prove the following

Theorem. Let a; b be multiplicatively independent integers 2, and let > 0. Then, provided n is suciently large, we have G:C:D: (an 1; bn 1) < exp ( n):

The proof will proceed by producing the lower bound a(1 )n for the denominator of (bn 1)=(an 1), which is equivalent to the theorem. n Remarks. (1) As an immediate corollary, one obtains that G :C:D: (an 1; bn 1) a 2 for large n, provided b is not a power of a. In fact, if a and b are multiplicative independent, then the theorem gives a sharper bound; otherwise one can write a = cr; b = cs for an integer c 2 and relatively prime integers r; s, where r 2 if b is not a power of a. In this case write an 1 = (cn 1)(c(r

1)n + : : : + cn +1); bn 1 = (cn 1)(c(s
1)n + : : :+ cn +1). X r 1
The G.C.D. of the second factors can be bounded by a constant independent of n since the polynomials X 1 X s 1 and X 1 are relatively prime. Therefore G.C.D.(an 1; bn 1) cn 1, and the claim follows since r 2. The number 1=2 in the exponent is best-possible, in view of the examples a = c2, b = cs, for odd s.

(2) As to lower bounds, by taking n = p 1, where p is a prime congruent to 1 modulo several ` 1,
for ` a prime, we see that our G.C.D. is not O (n). (By quantifying this argument, one actually nds that the G.C.D. is not even O (nc), no matter c, provided standard conjectures on prime numbers are true.)

(3) It seems to us that hardly one can obtain nontrivial estimates of the form G :C:D: (an 1; bn 1) < an
with < 1 (valid for all large integers), by purely arithmetical methods.

(4) As in [CZ], we may work with more general power sums an; bn, in place of an 1; bn 1, provided
an admits a dominant root. The conclusion will be that, unless an divides bn in the ring of power sums, for large n we have G.C.D.(an; bn) < jan jc, for a c < 1 (depending on the data). Also, one can obtain the same estimate of the Theorem for G.C.D.(an l; bn), by imposing certain natural necessary conditions on the data a; l; bn.

(5) Due to the ineectivity of the auxiliary results
from Diophantine Approximation needed in the proof below, our method does not allow to compute an integer n0 = n0 (a; b;) such that our inequality holds for n > n0.

Proof of Theorem. We write, for a positive integer j,

bj n cj;n zj (n) = n =; a dn

where cj;n; dn are positive integers. Since bn 1 divides bj n 1 for all positive integers j; n, we may choose dn to be the denominator of z1 (n). We now assume that > 0 is given and that dn a(1 )n for all n in an innite set N of natural numbers. We shall eventually derive a contradiction which, as we have observed, will prove the theorem. Fix an integer h > 0 and observe the approximation

X 1 X h 1 1 1 1 1 (h+1)n = n = = + O (a): an 1 an (1 a) an r =0 ar n r =1 ar n

For a given positive integer j we thus obtain, on multiplying by bj n 1,

X h 1 X h b j zj (n) sn + ( r )n = O (bj n a (h+1)n

): (1)
s=1 a r =1 a

As in [CZ], we shall apply the Schmidt Subspace Theorem, viewing the left side of (1) as a \small" linear form in the variables zj (n), bj n=ar n, 1=asn. We shall consider several such linear forms, corresponding to various values of j. In detail, we shall apply the following particular case of the Subspace Theorem, which we recall as a lemma. (For a proof see [S1,2].) Lemma. Let S be a nite set of absolute values of Q, including 1 (normalized so that jpjp = p 1 ) and let N 2 N. For v 2 S, let L1;v; : : :; LN ;v be linearly independent linear forms in N variables, with rational coecients, and let > 0. Then the solutions x = (x1; : : :; xN) 2 ZN to the inequality

Y Y N jLi;v (x)jv < (max jxi j) v 2S i=1

are contained in nitely many proper subspaces of QN. Let us x a second integer k > 0, which will represent the number of small linear forms arising from (1). We shall apply the lemma with the following data: rst, we let S consist of 1 and the prime divisors of ab. Second, we put N = hk + h + k. For convenience we shall denote vectors in ZN by writing

x = ( x1; : : :; xN) = (z1; : : :; zk; y01; : : :; y0h; : : :; yk 1; : : :; yk h):

In this notation, we choose linear forms with rational coecients as follows. For i = 1; : : :; k, we put

Li;1 (x) = zi + y01 + : : : + y0h yi1 : : : yih;

while, for (i; v) 62 f(1; 1); : : :; (k; 1)g we put

Li;v (x) = xi :

Observe that for each v 2 S, the linear forms L1;v; : : :; Ln;v are indeed linearly independent. For a given integer n 2 N, we also set

x = dn ahn z1 (n); : : :; zk (n); a n; : : :; a hn; (ba 1 )n; : : :; (ba h )n; : : :; (bk a 1 )n; : : :; (bk a h )n : Q QN Note that x 2 ZN. In order to apply the lemma, we shall estimate the double product v 2S i=1 jLi;v (x)jv.

Q We observe at once that for i > k we have v 2S jLi;v (x)jv dn : in fact, for each i > k, we have that Li;v (x) equals the coordinate xi, which is of the form dn wi, where wi is an Q S-unit (actually a product Q of powers of a and b). The assertion thus follows from the product formula v 2S jwi jv = and from v 2S jdn jv jdnj1 = dn. Therefore we nd that

N k k ! k Y Y Y Y Y Y Y jLi;v (x)jv dN n k jLi;v (x)jv = dN n k jLi;1 (x)j jxi jp : (2) v 2S i=1 v 2S i=1 i=1 pjab i=1 Q hn Further, for i k we have xi = dn ahn zi (n) = ci;n ahn, whence pjab jxi jp a. Also, in view of (1), we have, again for i k, jLi;1 (x)j = O (dn bin a n ). Plugging these estimates into (2), we nally obtain

Y Y N 2 2 jLi;v (x)jv = O (dN n k a hk n dk n bk n a k n ) = O (dN n bk n a hk n

): (3)
v 2S i=1

Recall that we are assuming n 2 N, i.e. dn a(1 )n. Hence equation (3) gives, after a few calculations

Y Y N 2 n jLi;v (x)jv = O bk ah+k a N : v 2S i=1

(Note that the implied constants depend only on a; b; h; k, not on n.) We now choose, once and for all, the integer k so that k > 2. With this choice we have N > 2h, whence aN h k > ah k. This gives

Y Y N 2 jLi;v (x)jv = O (bk n ak n a hn ): v 2S i=1 2 We nally choose the integer h so that ah > 2bk ak, thus nding the estimate

Y Y N jLi;v (x)jv = O (2 n

): (4)
v 2S i=1

On the other hand, since in any case dn < an, we easily see that max jxi j < An, where A depends on a; b; h; k, but not on n. By taking to be any positive number < log 2 = log A, we deduce from (4) that, provided n 2 N is suciently large, we have

Y Y N jLi;v (x)jv < (max jxi j) : v 2S i=1

By the lemma we thus see that the vectors x in question lie in nitely many proper subspaces of QN. Therefore, we may assume that P for innitely many n 2 N, the corresponding x lies in the hyperplane of equation 1 Z1 + : : : + k Zk + i;j i;j Yi;j = 0, where the pair (i; j) runs through f0; : : :; k g f1; : : :; hg and where the coecients are rational numbers, not all zero. Substituting from the denition of x, we get the equation

bn 1 bk n 1 X bi n 1 n + : : : + k n + i;j ( j) = 0; (5) a 1 a 1 a i;j

valid for all integers n in an innite set A Z. Now, we note that the functions P n 7! an, n 7! bn, for n 2 A, are algebraically independent over C: in fact, take a nontrivial equation D i;j =0 i;j ain bj n = 0, valid for all n 2 A. Since a; b are multiplicatively

independent, the terms ai bj are pairwise distinct, whence there exists a unique largest term ai bj with nonzero coecient. Letting n! through the set A, we obtain a contradiction. In view of this fact, equation (5) gives an identity in Q(X; Y), namely

Y 1 Y k 1 X Y i 1 + : : : + k + i;j j = 0 : X 1 X 1 X i;j

We may write this as f X (Y 1 ) + g ( X X;Y h ) = 0, where f; g are polynomials. Therefore X 1 divides f (Y) in Q[X; Y], whence f = 0, and so g = 0. This means that all the involved coecient vanish, a contradiction.

Remark. A similar proof gives the same bound of the Theorem for the quantity

Gn := max G:C:D: (an 1; bm 1); m T n

where T is any xed positive number and n is large enough. We very briey outline the necessary modica- tions. As above we arrive at some equation

bm 1 bk m 1 X bim 1 n + : : : + k n + i;j j n = 0 a 1 a 1 a i;j

valid for innitely many pairs (m; n). Unlike the above proof, the nal step (i.e. to derive a contradiction from the displayed equation) needs nontrivial results from the theory of S-unit equations (results which are themselves usually derived as consequences of the Subspace Theorem). See [S2] for a relevant statement.

References [CZ] P. Corvaja, U. Zannier-Diophantine equations with power sums and universal Hilbert sets, Indagationes Math., 9 (1998), 317-332. [vdP1] A.J. van der Poorten-Some facts that should be better known, especially about rational functions, in Number Theory and Applications (Ban, AB, 1988), 497-528, Kluwer Acad. Publ., Dordrecht, 1989. [vdP2] A.J. van der Poorten-Solution de la conjecture de Pisot sur le quotient de Hadamard de deux fractions rationnelles, C. R. Acad. Sci. Paris, t. 306, Serie I (1988), 97-102. [S1] W.M. Schmidt-Diophantine Approximation, Springer-Verlag LNM 785, 1980. [S2] W.M. Schmidt -Diophantine Approximations and Diophantine Equations, Springer-Verlag LNM 1467,

1991. Yann Bugeaud Pietro Corvaja Univ. L. Pasteur, Mathematiques Dipartimento di Mat. e Inf. 7, rue Rene Descartes via delle Scienze, 206 67084 STRASBOURG CEDEX (FRANCE) 33100 UDINE (ITALY) bugeaud@math.u-strasbg.fr corvaja@dimi.uniud.it
Umberto Zannier

I.U.A.V.-DCA
S. Croce, 191
30135 VENEZIA (ITALY) zannier@iuav.it
