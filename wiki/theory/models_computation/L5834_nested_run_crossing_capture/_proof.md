---
name: theory/models_computation/L5834_nested_run_crossing_capture/_proof
desc: "An exact crossing through a depleted ternary reserve and its intersections with nested binary long-run conditions."
tags: []
sources: []
created: 2026-10-27T17:05:00Z
updated: 2026-10-27T17:05:00Z
---

# theory/models_computation/L5834_nested_run_crossing_capture/_proof

[[theory/models_computation/L5834_nested_run_crossing_capture/_index|..]]

***

## A direct eleven-edge capture

Let W=PVPVVUVVVVV. It has nine divisions and fourteen binary factors.
All guards hold at the representative N=10110, and W(N)=8415.
Composing its affine maps gives

$$W(n)=\frac{16384n-9795}{19683}. \tag{A}$$

Put r_1=249 and R_1=1458. The exact modular identities are

$$4\,8^{249}=3371\pmod{3^8},\qquad 8^{1458}=1\pmod{3^8}.$$

If r=r_1 modulo R_1, then n=12*8^r-3 is N modulo 3^9.
Every guard of W therefore transfers from N to n, one factor of 3
per division. All actual edges are inverse edges of S. Equation (A)
is positive and strictly below n for every n>=1, so it gives
$S^{11}(W(n))=n$ with a real smaller endpoint.

This word crosses the initial reserve. Its first PV sends the shadow
-3 to -7 and consumes one division. The next P sends that shadow to
-26, where the following V is illegal. That V is legal on the actual
integer by the residue calculation above. A tail restricted to V letters
alone would omit this certificate.

For the nested parameter set r=2^h-1, the identities

$$2^{70}=250\pmod{3^6},\qquad 2^{486}=1\pmod{3^6}$$

show that every h=70 modulo 486, h>=70, gives r=249 modulo 1458.
The parity condition is automatic because r and 249 are both odd.

## A second literal crossing

Put H=PVPPUVVVPPVPUVVVU. Its counts are a=11 divisions and b=26
binary factors. Its guarded action on the negative integer -3 is

$$\begin{aligned}
-3&\to-10\to-7\to-26\to-102\to-136\to-91\to-61\to-41\\
&\to-162\to-646\to-431\to-1722\to-2296\to-1531\to-1021\to-681\to-908.
\end{aligned}$$

For n=12*8^r-3, r>=5, the first five ou packets are literal and give

$$X=S^{10}(n)=3^{11}u-3,\qquad u=4\,8^{r-5}.$$

Every guard of H transfers from -3 to X, since each inverse division
uses one of the eleven available factors of 3 in their difference.
The exact affine identity is

$$H(X)+1=2^{26}u-907. \tag{1}$$

Take r_0=2302755 and R=28697814. Direct modular exponentiation gives

$$4\,8^{r_0-5}=2203735\pmod{3^{17}},\qquad
2^{26}\cdot2203735=907\pmod{3^{17}},\qquad
8^R=1\pmod{3^{17}}.$$

Thus every r=r_0 modulo R satisfies $3^{17}\mid H(X)+1$. The next
seventeen V letters are all legal on the actual integer, because
V(y)+1=2(y+1)/3. They are not a transferred negative tail: already
the first V is illegal on the shadow -908, which is 1 modulo 3.
No shadow cancellation is used for these seventeen guards.

Composing (1) with this V run and the five packets gives

$$m+1=\frac{2^{17}}{3^{17}}(2^{26}u-907),$$

or, in terms of the unchanged original n,

$$m=\frac{268435456n+61238967}{387420489}. \tag{2}$$

Every actual inverse edge is an edge of S on nonnegative integers.
Therefore m is nonnegative and $S^{34}(m)=S^{10}(n)$. Also

$$387420489(n-m)=118985033n-61238967>0\qquad(n\geq1).$$

This proves the second family with its strict original threshold.

## Lift to an even long-run parameter

Here R=2*3^15. Put h_0=1257892 and M=9565938=2*3^14. The finite
modular identities

$$2^{h_0}=2302756\pmod{3^{15}},\qquad 2^M=1\pmod{3^{15}}$$

show that $r=2^h-1$ is r_0 modulo 3^15 whenever h=h_0 modulo M.
Both r and r_0 are odd, giving the required residue modulo R.
For h>=h_0 the lower bound on r is automatic. The resulting original
is a finite positive integer for each such h; no bounded-size
representation is needed in the statement.

For either (h_0,M)=(70,486) or (1257892,9565938), h_0 is even
and M is twice an odd number. Therefore for every even c
modulo 2^B the congruences

$$h=c\pmod{2^B},\qquad h=h_0\pmod M$$

are compatible. The elementary Chinese remainder theorem gives an
infinite arithmetic progression of positive solutions. This is density
only in the binary parameter topology, not coverage of all h.

## Two arbitrarily long odd runs

For r=2^h-1, the post-packet state is $Y=12\,9^r-3$. Define

$$A_h=\frac{9^{2^h}-1}{2^{h+3}}.$$

Repeated difference-of-squares factorization shows it is a positive odd
integer and gives

$$A_{h+1}=A_h+2^{h+2}A_h^2. \tag{3}$$

In particular A_h is 5 modulo 8 for h>=1. At each binary precision
B>=3, its residue A_B^* modulo 2^B is independent of h once h>=B-2.

The first post-packet op sends Y to $(9^{2^h}-3)/2$. Its next odd
run has length h+2, and the even state at its end is

$$E_h=3^{h+2}A_h-1.$$

For even h>=2 this is 4 modulo 8, so its next letter is u. The
resulting odd state x has

$$x+1=\frac{3^{h+3}A_h+1}{4}. \tag{4}$$

It consequently has at least s further odd steps if

$$3^{h+3}A_h+1=0\pmod{2^{s+2}}. \tag{5}$$

Fix s>=1 and B=s+2. For h>=s replace A_h in (5) by the stable
odd residue A_B^*. Write h=2k. Since $27A_B^*=7\pmod8$, the unit
$-(27A_B^*)^{-1}$ is 1 modulo 8. The powers of 9 run through every
unit 1 modulo 8 modulo 2^B: repeated squaring gives

$$v_2(9^{2^j}-1)=j+3,$$

so their order is exactly 2^(B-3), the number of such units. There
is therefore a residue of k modulo 2^(B-3), or an even residue of
h modulo 2^s, satisfying (5).

Intersect this residue with h=h_0 modulo M by the preceding CRT.
There are arbitrarily large solutions, which also satisfy h>=s.
Their literal post-packet prefixes are

$$op\,o^{h+2}\,u\,o^s,$$

and they all have the corresponding actual certificate (A) or (2).
This proves the nested
long-run assertion for every s; it does not assume that a limiting
2-adic parameter is a positive original.

## Controls and limits

The proof uses the literal plus-map coefficients in the packet multiplier,
H, and (1). For a direct section check, UV(6)=5 gives $S^2(5)=6$,
relating section representatives 17 and 20. In the native 3x-1 map
their cycle minima are 17 and 5; in 5x+1 they are 17 and 13.
Those distinct native cycles refute extension of this same section
identity to either control.

Each certificate keeps a fixed positive original, integer guards, and
a smaller endpoint. The CRT assertions select some captured members
in every compatible binary class. They do not remove the remaining
ternary classes, force a forward meeting for all originals, or provide
an outer well-founded rank.
