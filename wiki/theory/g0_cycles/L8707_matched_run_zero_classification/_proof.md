---
name: theory/g0_cycles/L8707_matched_run_zero_classification/_proof
desc: "Literal one-run identities and coprimality classify the surviving zeros."
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8707_matched_run_zero_classification/_proof

Use the actual two-sheet word defined in the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|canonical return conventions]].
For a subrun of $L\geq2$ ones with forward matching, put

$$
g=3^L-2^L,\quad b=3^L-2^{L+1},\quad c=3^L-2^{L-1}.
$$

Both direct contents are exactly $g$, because a literal one-run has
constant $g$ and determinant $-g$. The cross paths have the same
length $k-L$ and exponent sums $e-1-L$ and $e+1-L$. This follows
from the half-word sums $e-1,e+1$ at each forward-matched padding
run; moving a cut within the run changes both sums equally.
The two cross determinants have gcd dividing $3^{k-L+1}$, since
four times the first minus the second is $-3^{k-L+1}$.
Every segment determinant, and therefore every content, is prime to
three. Thus $\gcd(u,v)=1$.

The literal run gives $Y+1=(3/2)^L(X+1)$. The four endpoint
differences, divided by their respective contents, now give

$$
H=\frac{X+1}{2^L}\left(3-\frac b u-\frac{2c}v\right).
$$

Since $X>0$, vanishing is equivalent to $3uv=bv+2cu$.
Coprimality implies $u\mid b$ and $v\mid2c$; contents are odd,
so $v\mid c$. The positive integers $b/u$ and $c/v$ satisfy
$b/u+2c/v=3$, forcing both to be one. The converse follows from
the displayed formula. Inverting the matching amounts to starting
the cyclic sum at the opposite run, which swaps the cross contents.
The zero is an identity on the path, independent of the closed height.

The integers $b,c$ are positive and coprime: their difference is
$3\cdot2^{L-1}$, while neither has a factor two or three. When
$u=b$, the first cross determinant is zero modulo $b$. Multiplying
by $3^L\equiv2^{L+1}\pmod b$ gives $2^e-3^k\equiv0\pmod b$.
When $v=c$, multiplication of the other determinant by
$3^L\equiv2^{L-1}\pmod c$ gives the same conclusion modulo $c$.
Hence $bc\mid D$.

Finally $(3/2)^{21}\equiv1\pmod{43}$, whereas
$2^{21}\equiv-1\pmod{43}$. Thus no power of $3/2$ can be
$2$ or $1/2$ modulo 43. Neither $b$ nor $c$ has a factor 43.
Zeros at multiple eligible lengths force the least common multiple
of their products $bc$ to divide $D$; no contradiction follows
without a further bound on that least common multiple.

For $L=2$ the contents are $(5,1,5,7)$ and

$$
H=\frac6{35}(9X-4Y+5)=0
$$

on the literal path $4Y=9X+5$. There are positive odd local
integer realizations: $23\to35\to53$ and $47\to71\to107$,
with matching $47=2\cdot23+1$ and $107=2\cdot53+1$.
These local rows are not a claimed integer cycle. At forcing $c_0$,
the corresponding one-run identity replaces $X+1$ by $X+c_0$;
the vanishing mechanism alone cannot distinguish forcing one.
