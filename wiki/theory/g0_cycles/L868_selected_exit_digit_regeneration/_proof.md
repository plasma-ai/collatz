---
name: theory/g0_cycles/L868_selected_exit_digit_regeneration/_proof
desc: A repeated expanding word, an elementary binary-run bound and an exact valuation identity prove unbounded digit regeneration at height-selected exits.
tags: []
sources: []
created: 2026-10-21T09:20:57Z
updated: 2026-10-21T09:20:57Z
---

# theory/g0_cycles/L868_selected_exit_digit_regeneration/_proof

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_index|L868]]

***

## The repeated word and its integer anchors

Let $W$ have raw types $(4,1),(1,1),(2,1),(3,1)$. Its parity string is
$11110101101110$, of length $14$ with $10$ odd steps. Direct affine
composition gives

$$
F_W(z)=\frac{Pz+C}{Q},\qquad
(P,Q,C)=(59049,16384,91897),\qquad D=P-Q=42665.
$$

For $t\geq0$ set $r=74+858t$, $h=14r$ and

$$
x_t=\frac{81\,2^{h+9}-C}{D},\qquad
y_t=\frac{81\,2^9P^r-C}{D}. \tag{1}
$$

The exact finite congruences

$$
2^{1716}\equiv1\pmod D,\qquad
81\,2^{1045}\equiv C\pmod D
$$

make $x_t$ integral: $h+9=1045+12012t$ and $12012=7\cdot1716$.
Also $P\equiv Q\pmod D$, so $y_t$ is integral. Both numerators and
$D$ are odd. Since

$$
\frac D2<41472=81\,2^9<D,
$$

we have $x_t<2^h$. The lower bound follows from

$$
(2\cdot41472-D)2^{h-1}>C
$$

for $h\geq1036$. Thus $2^{h-1}<x_t<2^h$, and $x_t$ has height $h$.

Write $N_W(z)=Dz+C$. Then

$$
N_W(x_t)=81\,2^{h+9},\qquad
N_W(y_t)=81\,2^9P^r. \tag{2}
$$

The exact repetition criterion of
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]] gives

$$
\left\lfloor\frac{\nu_2(N_W(x_t))-1}{14}\right\rfloor
=\left\lfloor\frac{14r+8}{14}\right\rfloor=r.
$$

These are actual copies with odd endpoints, not merely an affine
interpolation. Their endpoint is (1), by iterating
$N_W(F_W(z))=(P/Q)N_W(z)$.

## Height selection, climb cap and the fixed floor

At the four complete raw-run boundaries of $W$, the affine slopes are

$$
\frac{81}{32},\quad\frac{243}{128},\quad
\frac{2187}{1024},\quad\frac{59049}{16384}.
$$

Each exceeds one and each affine offset is positive. Odd shortcut steps
increase positive inputs. Each even descent here has length one, and
its endpoint is still above the start of that copy of $W$. Consequently
every positive-time value of $W^r$ is greater than $x_t$. All its odd
climbs have length at most four, with a climb of length four present.

The total length of $W^r$ is exactly $h$ and its preceding raw-run
boundary is $h-4$. Hence the first complete raw-run word reaching the
initial height is precisely $w=W^r$. Its coordinate is

$$
N_w(z)=S_rN_W(z),\qquad
S_r=\frac{P^r-Q^r}{P-Q}
=P^{r-1}+P^{r-2}Q+\cdots+Q^{r-1}.
$$

The integer $S_r$ is odd. Therefore $\nu_2(N_w(x_t))=h+9$, and
L865 gives exactly $\lfloor(h+8)/h\rfloor=1$ complete copy of the
selected word. Finally, $P>3Q$ and $C>0$ give

$$
y_t=\left(\frac P Q\right)^r\left(x_t+\frac C D\right)-\frac C D
>3^r x_t. \tag{3}
$$

No unproved general termination or zero-coordinate assertion is used.

## Endpoint labels

Since $D\cdot47+C=2^{21}$ and $D$ is odd, (2) implies
$x_t\equiv y_t\equiv47\pmod{512}$. The next raw type at each endpoint
is therefore $\sigma=(4,1)$. Its coordinate is $N_\sigma(z)=49z+65$,
and the exact identity

$$
D N_\sigma(z)=49N_W(z)-27\cdot64\cdot1001 \tag{4}
$$

determines both required valuations. At $x_t$ the first term has
2-valuation $h+9$ and 3-valuation $4$. At $y_t$ it has 2-valuation $9$
and 3-valuation $10r+4$. The second term has 2-valuation $6$ and
3-valuation $3$. Since $D$ is prime to six, subtraction gives

$$
\nu_2(N_\sigma(x_t))=\nu_2(N_\sigma(y_t))=6,\qquad
\nu_3(N_\sigma(x_t))=\nu_3(N_\sigma(y_t))=3.
$$

Both endpoints are also congruent to one modulo three. These labels and
the largest observed climb four cannot pay for a rank increase on this
family by changing their values.

## A uniform bound on all input digit runs

Suppose a constant run of length $L\geq18$ starts at binary position
$j\geq0$ in the $h$-bit expansion of $x_t$. Let $B$ be the integer
formed by the $j$ lower bits, so $0\leq B<2^j$ and $j+L\leq h$.
Equation (2) implies $Dx_t+C\equiv0\pmod{2^{j+L}}$.

For a zero-run, $x_t\equiv B\pmod{2^{j+L}}$. Thus the positive integer
$DB+C$ is divisible by $2^{j+L}$, whereas

$$
0<DB+C<(D+C)2^j<2^{j+18}\leq2^{j+L}.
$$

This is impossible. For a one-run,
$x_t\equiv2^{j+L}-2^j+B\pmod{2^{j+L}}$, so
$D(B-2^j)+C$ is divisible by the same modulus. Its absolute value is
less than $(D+C)2^j<2^{j+L}$. It cannot be zero, since $D$ does not
divide $C$. This is again impossible. We used only the explicit facts
$D+C=134562<2^{18}$ and $C\not\equiv0\pmod D$.

Every maximal zero-run and one-run of $x_t$ therefore has length at most
seventeen, independently of $t$.

## Every higher exit residue occurs

Set

$$
A=81\,2^9P^{74},\qquad G=P^{858}=3^{8580},\qquad
y_t=\frac{AG^t-C}{D}.
$$

We have $\nu_2(A)=9$ and $\nu_2(G-1)=4$. The latter follows by repeated
squaring from $\nu_2(3^{2m}-1)=3+\nu_2(m)$; here $m=4290$.
For any odd $G\equiv1\pmod{16}$ with $\nu_2(G-1)=4$,

$$
\nu_2(G^d-1)=4+\nu_2(d)\qquad(d\geq1). \tag{5}
$$

For odd $d$ the geometric sum has odd length and odd summands, so it is
odd. Each doubling then adds exactly one to the valuation, since
$G^d+1\equiv2\pmod{16}$. This proves (5) without an external estimate.

For $t>s\geq0$, subtraction in (1) and (5) yield

$$
\nu_2(y_t-y_s)
=\nu_2\left(\frac{AG^s(G^{t-s}-1)}D\right)
=13+\nu_2(t-s). \tag{6}
$$

The same formula holds with absolute difference when $s>t$. Since $r$
is even, $P^r\equiv1\pmod{16}$. Thus $Dy_t+C\equiv512\pmod{8192}$,
which gives $y_t\equiv4655\pmod{8192}$ by direct inversion of $D$.

Fix an integer $B\geq1$. Formula (6) shows that $t$ modulo $2^B$ determines
$y_t$ modulo $2^{13+B}$ and that distinct parameter classes give
distinct exit classes. There are exactly $2^B$ classes congruent to
$4655$ modulo $8192$, so every such class is attained. In particular,
take $B=L$ and prescribe

$$
y_t\equiv4655+(2^L-1)2^{13}\pmod{2^{13+L}}. \tag{7}
$$

The bits in positions $13$ through $12+L$ are all one. Every
nonnegative parameter in the resulting class modulo $2^L$ gives that
one-run. There are infinitely many such parameters, their starts tend
to infinity, and the input-run bound remains seventeen. This proves
the statement.

## Exact witnesses and the limitation

The finite parameter $t=1$ gives input height $13048$, exit height
$14772$, maximum input one-run length $10$ and maximum exit one-run
length $15$. Literal replay checks every intervening parity, the original
floor and the exact selected copy count. For the uniform bound of
seventeen, (7) with $L=18$ is met by $t=206324$; its starting height is
$2478364924$. This larger witness is retained by its exact formula and
modular parameter check, without materializing its binary expansion.
Neither sample supplies the all-length inference; equations (1)--(7) do.

The result disproves a specified class of ranks at actual selected
exits. It leaves open ranks with nonmonotone dependence on the complete
integer or with additional history, amortized inequalities across
different exits, and cycle-specific constraints that use integer closure.
