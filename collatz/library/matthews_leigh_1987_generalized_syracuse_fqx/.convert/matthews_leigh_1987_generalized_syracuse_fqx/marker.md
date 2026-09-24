# A Generalization of the Syracuse Algorithm in F,[x]

#### K. R. MATTHEWS AND G. M. LEIGH

Department qf Mathematics, University ef Queensland, Sr. Lucia, Brisbane, Queensland 4067, Australia

Communicated hy E. Bomhieri

Received February 1, 1985

In this note we remark that while much of the theory of a recent paper of Matthews and Watts on mappings T: Z + Z generalizing the Syracuse algorithm also goes over to mappings Tz F,[.Y] \*F&t-], the conjecturaf picture is not as clear for polynomials. We exhibit two divergent trajectories which possess an unexpected regularity, and which do not obey a certain expected uniformity of distribution. ' 1987 Academic Press, Inc

## 1. INTRODUCTION

Let F,[x] be the ring of polynomials over F,, a field with q elements. Let d E F,,[x], t = deg d > 0 and let R, be a complete set of residues mod d. Then R,= {x ,,..., xNCd,), where N(d) = qdegd. For i= l,..., N(d), let miE FJx], gcd(mj, d) = 1. Also let Y, E Rd be defined by T, =mixj(mod d). Then we can define a mapping T: F,[.u] + F,[x] by

$$T(f) = \frac{m_i f - r_i}{d} \quad \text{if } f \equiv x_i \pmod{d}. \tag{1.1}$$

This mapping is the analogue for E;[x] of a mapping T: Z -+ Z studied by Matthews and Watts [ 11. As in [ 1 ] we are interested in the distribution mod d" of sequences of iterates TK( f ), K 2 0, f E F,[x], where the sequence is not eventually periodic. (We call these sequences divergent trajectories.) As in [ 11, T extends to a continuous mapping, T: G -+ G, where G is the

d-adic completion of FJx]; also T is measure-preserving and strongly mixing with respect to the Haar measure p on G which satisfies p(B(j, da)) = l/N(d"), where B(j, d") = {f E F,[x] 1 f =j(mod S)}. It is natural to suggest that analogs of Conjectures (i-iv) of [ 1 ] exist.

However the situation appears to be more complicated and harder to predict here. It is the purpose of this note to give examples of the failure of 274

Conjecture (iv); i.e., we will produce divergent trajectories { TK(f)} Ka 0 for which

$$\lim_{N \to \infty} \frac{1}{N} \operatorname{card} \{ K \leq N | T^{K}(f) \equiv j \pmod{d} \}$$
 (1.2)

does not exist.

In the second example it seems fairly certain that most trajectories are eventually periodic. We show only that there are infinitely many periods.

### 2. THE EXAMPLES

We need the following result about certain in G. d-adically convergent series

LEMMA 2.1. Let f E G and suppose that

$$f = \sum_{K=0}^{\infty} \frac{r_{i_K} d^K}{m_{i_0} \cdots m_{i_K}},$$
 (2.1)

where i,, K 2 0, is a sequence of integers satkjjing 1 5 i, 5 N(d). Then for s 2 0,

$$T^{s}(f) = \sum_{K=s}^{\infty} \frac{r_{i_{K}} d^{K-s}}{m_{i_{k}} \cdots m_{i_{K}}}$$
 (2.2)

and hence

$$T^s(f) \equiv x_{i_s} \pmod{d}$$
 if  $s \ge 0$ . (2.3)

Proof: (2.2) follows from induction. Then (2.3) follows from the congruence

$$T^s(f) \equiv r_i/m_i \equiv x_i \pmod{d}$$
.

$$T(f) = \begin{cases} \frac{f}{x} & \text{if } f \equiv 0 \text{ (mod } x), \\ \frac{(x+1)^3 f + 1}{x} & \text{if } f \equiv 1 \text{ (mod } x). \end{cases}$$
 (2.4)

r,=O, r7= 1.)

We prove that the trajectory { rK( l)}, L 0 is divergent by showing that if K,, = 6(2" - 1 ), n 2 0, then

$$T^{K_n}(1) = (1 + x^2 + x^3)^{2^n - 1}. (2.5)$$

We also prove that if i, is defined for K 2 0 by

$$i_{K} = \begin{cases} 2 & \text{if } K_{n} \leq K < K_{n} + 2^{n+1}, \\ 1 & \text{if } K_{n} + 2^{n+1} \leq K < K_{n} + 3 \cdot 2^{n}, \\ 2 & \text{if } K_{n} + 3 \cdot 2^{n} \leq K < K_{n} + 2^{n+2}, \\ 1 & \text{if } K_{n} + 2^{n+2} \leq K < K_{n+1}, \end{cases}$$

$$(2.6)$$

then

$$T^{s}(1) \equiv x_{is} \pmod{x}$$
 for  $s \ge 0$ . (2.7)

Remarks. 1. It is then easy to verify that

$$\operatorname{card}\{K < K_n | T^K(1) \equiv 0 \pmod{x}\}\$$

$$= \operatorname{card}\{K < K_n | T^K(1) \equiv 1 \pmod{x}\} = K_n/2 \tag{2.8}$$

and that

$$\operatorname{card}\left\{K < 2^{n+3} - 6 \mid T^{K}(1) \equiv 0 \; (\text{mod } x)\right\} = 3 \cdot 2^{n} - 3 \tag{2.9}$$

and

$$\operatorname{card}\left\{K < 2^{n+3} - 6 \mid T^{K}(1) \equiv 1 \pmod{x}\right\} = 5 \cdot 2^{n} - 3. \tag{2.10}$$

Consequently the limit ( 1.2) does not exist for j = 0 or 1.

2. Most trajectories seem to be divergent, though not necessarily possessing the above regularity exhibited by (2.7).

Proof. Let fe G be defined by (2.1), where i,, K 2 0, is defined by (2.6). Also let

$$f_n = (1 + x^2 + x^3)^{2^n - 1}$$
 for  $n \ge 0$ . (2.11)

Then if S,, E G is defined by

$$S_n = \sum_{K=K_n}^{K_{n+1}-1} \frac{r_{i_K} x^{K-K_n}}{m_{i_{K_n}} \cdots m_{i_K}},$$
 (2.12)

we easily verify that

$$S_n = \left(1 + \left(\frac{x}{p}\right)^{2^{n+1}} + \frac{x^{3 \cdot 2^n}}{p^{2^{n+1}}} + \frac{x^{2^{n+2}}}{p^{3 \cdot 2^n}}\right) / (1 + x^2 + x^3), \tag{2.13}$$

where p = (1 + x)~.

We then verify that thef, satisfy

$$f_n = S_n + \frac{x^{3 \cdot 2^{n+1}}}{p^{3 \cdot 2^n}} f_{n+1}. \tag{2.14}$$

(The proof is straightforward and is omitted.) Repeated use of (2.14) gives

$$f_n = \sum_{i=0}^{\infty} \frac{x^{2^n K_i}}{p^{2^{n-1} K_i}} S_{n+i} = \sum_{K=K_n}^{\infty} \frac{r_{i_K} x^{K-K_n}}{m_{i_{K_n}} \cdots m_{i_K}}$$

$$= T^{K_n}(f) \quad \text{by (2.2)},$$
(2.15)

thereby proving (2.5), since it now follows that & =f, and from (2.11) we also have f. = 1. Then (2.7) follows from (2.3).

EXAMPLE 2. Let 7'1 F, [x] \* Fz [x] be defined by

$$T(f) = \begin{cases} \frac{f}{x} & \text{if } f \equiv 0 \text{ (mod } x), \\ \frac{(x+1)^2 f + 1}{x} & \text{if } f \equiv 1 \text{ (mod } x). \end{cases}$$
 (2.16)

We can similarly prove that the trajectory { TK( 1 +x + x3)}Kt0 is divergent by showing that if L,, = 5(2" - I), n 2 0, then

$$T^{L_n}(1+x+x^3) = \frac{1+x^{3\cdot 2^n+1}+x^{3\cdot 2^n+2}}{1+x+x^2}.$$
 (2.17)

Also

$$T^{K}(1+x+x^{3}) \equiv 1 \pmod{x}$$
 if  $L_{n} \le K < L_{n} + 3 \cdot 2^{n}$ , (2.18)

while if L,, + 3 .2" 5 K < L, + , then

$$T^{K}(1+x+x^{3}) \equiv 1 \pmod{x} \Leftrightarrow K \equiv 1 \pmod{2}.$$
 (2.19)

Again the limits ( 1.2) do not exist when j = 0 or 1. Finally let

$$g_n = 1 + x + \dots + x^{2^n - 2} = \frac{1 + x^{2^n - 1}}{1 + x}$$
 for  $n \ge 1$ . (2.20)

$$T^{2^n}(g_n) = g_n. (2.21)$$

We also prove that

$$T^{s}(g_{n}) \equiv \begin{cases} 1 \pmod{x} & \text{if } 0 < s < 2^{n} - 1, s \text{ odd, or } s = 0; \\ 0 \pmod{x} & \text{if } 0 < s < 2^{n}, s \text{ even, or } s = 2^{n} - 1. \end{cases}$$
 (2.22)

Proof: Using the notation of Lemma 2.1, let yI =O, r2 = 1, x, =O, x2 = 1. Also let

$$i_j = \begin{cases} 2 & \text{if } 0 < j < 2^n - 1, j \text{ odd, or } j = 0; \\ 1 & \text{if } 0 < j < 2^n, j \text{ even, or } j = 2^n - 1, \end{cases}$$
 (2.23)

$$i_{j+2^n} = i_j$$
 for  $j \ge 0$ . (2.24)

Then if feG is defined by (2.1), it follows from (2.2) and (2.24) that T"'(f) =f: Also (2.22) follows from (2.3) and (2.23). It remains to prove that ,f= g,,. If n 3 2, we have from (2.1) that

$$f = T_n + \frac{x^{2^n}}{q^{2^{n-1}}} T_n + \left(\frac{x^{2^n}}{q^{2^{n-1}}}\right)^2 T_n + \cdots,$$
 (2.25)

where

$$q = x^2 + 1$$
 and  $T_n = \frac{1}{q} + \frac{x}{q^2} + \frac{x^3}{q^3} + \dots + \frac{x^{2^n - 3}}{q^{2^{n-1}}}$ .

Hence

$$f_n = T_n / \left( 1 + \frac{x^{2^n}}{q^{2^{n-1}}} \right) = q^{2^{n-1}} T_n$$

which easily reduces to g,,.

In conclusion we wish to express our gratitude to John Zornig for programming assistance, and to the Department of Mathematics, University of Rochester, for its hospitality, where part of this work was done while the first author was on study leave.

Syracuse algorithm, Acta AC/h. 43 (1984), 75-83.