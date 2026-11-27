---
name: theory/spine_potential/L1564_negative_five_exit_companion/_proof
desc: Proof of the original-paid exit companion, its no-prefix-saving subfamily and the unbounded adjacent joining horizon.
tags: []
sources: []
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:25:00Z
---

# theory/spine_potential/L1564_negative_five_exit_companion/_proof

[[theory/spine_potential/L1564_negative_five_exit_companion/_index|..]]

***

Put

\[
 T(a)=\begin{cases}(3a+1)/2,&a\text{ odd},\\a/2,&a\text{ even},\end{cases}
 \qquad a+1=2^{d(a)}q(a),\quad q(a)\text{ odd},\quad
 J(a)=2^{d(a)}q(a)^9.
\]

An odd step multiplies \(J\) by \(3^9/2\), since
\(T(a)+1=3(a+1)/2\). An even step strictly decreases it: if
\(a=2b\), then \(J(b)\le(b+1)^9<(2b+1)^9=J(a)\).

## A paid family beyond the original negative-five endpoint

For an odd positive integer \(r\), define

\[
 n_r=8^r-5,\quad Q_r=(8^r-4)/4,\quad
 y_r=9^r-5,\quad z_r=(9^r-5)/4,\quad M_r=4^r-1.
\]

The original word \((110)^r00\) is literal at \(n_r\) and ends at
\(z_r\). The word \(1^{2r}00\) is literal at \(M_r\) and ends at
\(z_r+1\): the all-odd part ends at \(9^r-1\). Both final divisions
by four are literal since \(9^r\equiv1\pmod8\). Also

\[
 J(M_r)=4^r<J(n_r)=4Q_r^9\qquad(r\ge2).
\]

Indeed \(Q_r=2\,8^{r-1}-1\ge8^{r-1}\), so
\(J(n_r)\ge4\,8^{9(r-1)}>4^r\) for \(r>1\). At \(r=1\),
the sources coincide; strict payment is not claimed there.

The two affine words

\[
 A=10001,\qquad B=01100
\]

satisfy

\[
 F_A(z)=\frac{9z+19}{32}
       =\frac{9(z+1)+10}{32}=F_B(z+1).                 \tag{1}
\]

Both words are literal whenever \(z\equiv5\pmod{32}\). This can be
checked on the representative pair \(5,6\), since length-five parity
words depend only on the input modulo \(32\). The powers of 9 modulo
128 have order 16, and \(9^{11}\equiv25\pmod{128}\). Therefore every

\[
                         r\equiv11\pmod{16}          \tag{2}
\]

has \(z_r\equiv5\pmod{32}\). For all such \(r\), the literal words

\[
 (110)^r00\,10001\quad\text{at }n_r,
 \qquad 1^{2r}00\,01100\quad\text{at }M_r             \tag{3}
\]

have the same endpoint. Their lengths are \(3r+7\) and \(2r+7\),
and both have \(2r+2\) odd letters. The common endpoint is

\[
                     \frac{9^{r+1}+31}{128}.          \tag{4}
\]

Thus \(M_r\) is an ordinary positive, original-\(J\)-paid donor for
every exponent in (2). This joins after the original endpoint \(y_r\);
it does not contradict the bounded odd-excess exclusions at \(y_r\).

For every odd \(r\), \(Q_r\bmod27\) lies in \(\{1,19,10\}\).
Consequently (2) misses the three specified cells
\(Q=22,5,25\pmod{27}\), as well as \(9\mid s\), since here \(s=1\).

## No original prefix saving, and separation from the five specified cells

A particularly clean subfamily is

\[
                            r=75+96h,\qquad h\ge0.    \tag{5}
\]

It has \(r\equiv11\pmod{32}\), hence \(9^r\equiv25\pmod{256}\).
Write \(P=9^r\). The original tail after \(y_r\), including its
starting point and the common endpoint, is

\[
 P-5,\ \frac{P-5}{2},\ \frac{P-5}{4},\
 \frac{3P-11}{8},\ \frac{3P-11}{16},\
 \frac{3P-11}{32},\ \frac{3P-11}{64},\
 \frac{9P+31}{128}.                                  \tag{6}
\]

All even entries have shifted depth zero. The two odd entries, at
positions two and six, have shifted depth exactly one. The least
\(J\) in (6) is at

\[
 a_r=(3P-11)/64,\qquad
 J(a_r)=2\left(\frac{3P+53}{128}\right)^9.             \tag{7}
\]

To verify the minimum, the consecutive even steps leading to \(a_r\)
strictly decrease \(J\); the subsequent odd step multiplies it by
\(3^9/2\). The earlier odd state has cofactor \((P-1)/8\), which
exceeds \((3P+53)/128\), since \(13P>69\). Its preceding even states
have still larger height.

Since \(9^8>2\,8^8\), for \(r\ge32\) we have
\((9/8)^r>16\). Thus

\[
 \frac{(3P+53)/128}{Q_r}>
 \frac3{32}\left(\frac98\right)^r>\frac32,
 \qquad
 \frac{J(a_r)}{J(n_r)}>\frac12\left(\frac32\right)^9>1. \tag{8}
\]

The original \((110)^r\) prefix also never lowers \(J\). Its boundary
after \(j<r\) copies is \(9^j8^{r-j}-5\), of shifted depth two and
cofactor at least \(Q_r\); the next two steps are odd and increase
\(J\). Its terminal state \(9^r-5\) is even and has cofactor
\(9^r-4>8^r-4=4Q_r\). Therefore every
state of the original word in (3), including the common endpoint, has
height at least \(J(n_r)\) for (5). The paid donor is a different
prefix with the unchanged original budget.

For (5), \(r\equiv3\pmod6\), so \(8^r\equiv26\pmod{27}\).
Together with \(n_r\equiv3\pmod8\), this gives
\(n_r\equiv75\pmod{216}\). Its shifted depth is two. It therefore
misses the five specified
[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_index|L1559 families]]: four have shifted depth at
least three, and the remaining one is contained in residue three modulo
216. This comparison is only with those specified cells.

## No uniform bounded clock for the adjacent exponential row

For every integer \(L\ge2\), there exists an ordinary positive odd
exponent \(r\) for which

\[
 T^i(z_r)\ne T^j(z_r+1)\quad\text{for all }0\le i,j\le L. \tag{9}
\]

The needed congruence has a four-bit safety margin:

\[
              9^r\equiv-23\pmod{2^{L+6}}.             \tag{10}
\]

The order of 9 modulo \(2^N\), \(N\ge3\), is \(2^{N-3}\). One
self-contained proof is
\(v_2(9^{2^k}-1)=k+3\): the base case is 8, and each squaring adds
one valuation because \(9^{2^k}+1\equiv2\pmod8\). An odd multiple
of \(2^k\) gives the same valuation by the geometric sum. Hence 9
generates all residues congruent to one modulo eight. This proves a
unique exponent residue solving (10) modulo \(2^{L+3}\). It is odd,
because \(-23\equiv9\pmod{16}\), and its least positive
representative is an ordinary positive integer.

Equation (10) gives
\(z_r\equiv-7\pmod{2^{L+4}}\) and
\(z_r+1\equiv-6\pmod{2^{L+4}}\). Under the same shortcut plus map,

\[
 -7\to-10\to-5\to-7,
 \qquad -6\to-3\to-4\to-2\to-1\to-1.
\]

The two finite sets of values are disjoint even modulo 16. Inputs
congruent modulo \(2^K\) have iterates at time \(t\le K\)
congruent modulo \(2^{K-t}\). Thus through time \(L\), each positive
orbit remains congruent modulo 16 to its indicated negative template.
No cross-time equality is possible, proving (9). The same witness at \(L=2\) also covers \(L=0,1\).

The least positive exponent representatives are coherent as the modulus
grows and are unbounded. A bounded coherent sequence would eventually
equal a fixed positive integer \(r\), forcing \(9^r=-23\). This
does not create a single infinite ordinary negative-shadow orbit: the
positive source changes with the requested finite clock.

Using only \(z_r\equiv-7\pmod{2^L}\) would not justify all cross-time
claims through time \(L\), because no residual congruence remains at
the last clock. The four spare bits are part of the statement.

## Controls, integrality, and exact remaining gap

The paid merger is specific to the plus-three affine words. For an odd
multiplier \(a\) and sign \(b\in\{-1,1\}\), the two carries in (1)
are \(b(a+16)\) and \(b(2a+4)\). Merger of adjacent inputs would
require \(a^2=b(12-a)\). It holds for \((a,b)=(3,1)\), fails for
\((3,-1)\), and fails for \((5,1)\). Thus the claimed paid family
does not prove a corresponding control-map convergence result. The
negative-shadow obstruction is a finite-clock obstruction only and
does not claim convergence for any map.

All source exponents, words, divisibilities and heights above refer to
one ordinary positive source and its explicitly constructed ordinary
donor. Residues are used to certify literal words, not as a substitute
for integrality or for a fixed source.

The family proves original payment on (2), and the stronger
no-prefix-saving statement on (5). The unclosed repair is a
variable-time common-future rule for the adjacent pair
\((z_r,z_r+1)\) for every odd positive \(r\), or another original-paid
construction on its missing exponents. Uniform bounded clocks are
false by (9). This restricted bridge is sufficient for the fixed
\(s=1\) negative-five family, not asserted equivalent to the full
conjecture, and not certified strictly weaker by a referee. The global
JOIN supplier remains C-equivalent.
