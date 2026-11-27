---
name: research/g0_cycles/nonone_returns/coupled_returns
desc: "Source-conditioned Z, Q, B, R and C returns, with exact debts, native domains and failed repayments."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# research/g0_cycles/nonone_returns/coupled_returns

***

The target is still a strict complete return on one ordinary paired
source. The construction below retains both clocks and the affine
intercept beyond the source-divisible state from
[[theory/g0_cycles/L8611_dual_zero_run_return/_index|the dual zero-run transport]].
It is author-recorded mathematics. The local identities do not prove
arbitrary cyclic selection.

Use $2^{s+4}w'=3^{s+2}w+d_s$, $d=(0,1,5)$, and define

$$
Z_1=\frac{17w}{9},\quad Q=\frac{17w+1058}{2187},\quad
B=\frac{17(w+630)}{2187},\quad
R=\frac{17w+13556}{2187},\quad U=34w+3.
$$

The
[[theory/g0_cycles/L8616_translated_zero_returns/_index|all-length Z1-to-Q-to-B entry]]
follows source $11\,0^d2(20)^m$, $d\ge3$, $m\ge2$, with a
nonzero next label. Both count differences and the intercept are
explicit. It leaves five fewer target odd steps than source odd steps,
and equal division counts. Its new translated Z chart B therefore
still owes the ternary clock.

## Immediate events and homogeneous shadows from Q

At source1 the immediate target event is3, ending after the first
source exponent1 at the internal cut

$$
2w'=3w+1/9,\qquad
Y'=\frac{17w'}{8748}+\frac{6029}{19683}.
$$

At source2 it is113, ending after the source prefix112:

$$
16w'=27w+5/3,\qquad
Y'=\frac{17w'}{4374}+\frac{6571}{6561}.
$$

Their phases are respectively $(-2,-7)$ and $(-1,-7)$ when the
slope is written $17\,2^h3^j$. Neither pays the ternary debt.
These equations follow by substitution in the literal target word;
the same source that supplies Q supplies the actual valuations.

The virtual values have exact native paths

$$
Q(1/5)=1769/3645\xrightarrow{3124115}1/5,
\qquad Q(-5/17)=13/27\xrightarrow{113}1.
$$

The endpoints have fixed exponents3 and2. Thus a pure one-run
cannot reach $U(1/5)=49/5$, and a pure two-run cannot reach
$U(-5/17)=-7$ from its positive virtual input. This is an exact
all-length failure of those pure-run repairs.

### Maximal two-run

For $r\ge1$ the affine identity is

$$
Q\xrightarrow{2^r/(113)2^{3r-3}}
N_r(w)=1+\frac{2(17w+5)}{3^{r+7}}.
$$

Source counts are $(4r,6r)$ and target counts $(3r,6r-1)$.
The endpoint phases are $(1,-r-7)$. Q integrality gives
$v_3(17w+5)=4$ at entry, and source2 multiplies $17w+5$ by81/64.
Hence at the actual endpoint

$$
u=(17w+5)/3^{r+7}\in\mathbb Z_{>0},\qquad
v_3(u)=3r-3,\qquad N_r=1+2u.
$$

At an exit to source0 or1, the same source gives
$v_2(17w+5)=0$ or1. The endpoint is odd, so the odd-endpoint
criterion proves the native shadow. It also proves that the trailing
twos are maximal: the next valuation differs from two.
At exit1 the next target exponent is4 for odd $r$,3 for even $r$.
At exit0 the next event starts with $\ell-1$ ones, where
$\ell=1+v_2(u+1)$. Since $16\mid w$ on that exit,
$u\equiv5\cdot3^{-(r+7)}\pmod{16}$, giving
$\ell=2$ for odd $r$, $\ell=4$ for $r=2\pmod4$, and
$\ell\ge5$ for $r=0\pmod4$. The last case retains the actual
source unit. The following non-one exponent is determined by the
[[research/g0_cycles/nonone_returns/return_calculus|complete induced-event formula]],
not a virtual continuation past available precision.

### Maximal one-run

For $r\ge4$, let the exit be source0 or2 and put $t=0$ or1
respectively. Define

$$
m=\left\lfloor\frac{5r-18+t}{3}\right\rfloor,\quad
h=5r-17-3m,\quad j=m-3r,\quad p=17\,2^h3^j.
$$

Then the target word $(3124115)3^m$ has endpoint

$$
Y=\frac15+p\left(w-\frac15\right),\qquad
1\le h+t\le3,\quad h\ge0,\quad j<0.
$$

This follows from the displayed virtual path and the slope equation.
At Q, $v_3(5w-1)=1$; source1 multiplies $5w-1$ by27/32.
Thus the endpoint has $v_3(5w-1)=3r+1$, paying every ternary
denominator. Also $p=1\pmod5$ in $\mathbb Z[1/6]$, since
$h+3j=-4r-17$. The endpoint is an odd integer. It is at least3:
$Y=1$ would give $p(5w-1)=4$, impossible because its reduced
numerator contains17. The next exponent is $h+t$ when this is
below3 and at least4 otherwise. The actual exit congruence, not the
virtual fixed point, proves this claim.

Both homogeneous shadows contract the slope from Q, but the mixed row

$$
Q\xrightarrow{20/11312}\frac{68w}{6561}+\frac{1277}{729}
$$

expands it by4/3. A monotone-slope proof is therefore false even on
this ordinary domain. Grouping one further20 gives the exact B entry
of L8616, rather than a global contraction theorem.

## B to R: clocks close while the offset changes

Put $H_m=1+68w/3^m$ and $V=(17w+20067)/2048$. The words

$$
a_1=(2,1,3,1,1,1,2,2,1,5),\quad
a_2=(1,3,1,1,1,4,2,2,1,5,1)
$$

give the affine identities

$$
B\xrightarrow{1\,0^c/a_1 2^{2c-8}}H_8\quad(c\ge4),
\qquad
B\xrightarrow{2\,0^c/a_2 2^{2c-9}}H_9\quad(c\ge5).
$$

For example the source-label preimages of zero give virtual inputs
$289153/59049$ and $867425/177147$, which the stated words send
to1. Their exact counts and the slope equations establish both affine
coefficients. The actual zero run gives $v_3(w)=2c$, so the H
endpoints are odd integers and the words are native.

The words

$$
\begin{aligned}
u_8&=(5,1,1,1,2,1,2,1,1,1,1,1,2,1,2,5,2,1,1,1),\\
u_9&=(3,1,1,1,1,1,3,2,1,1,1,1,1,2,1,2,5,2,1,1,1)
\end{aligned}
$$

give formal $H_8\xrightarrow{1^4/u_8}V$ and
$H_9\xrightarrow{1^4/u_9}V$. Their counts are $(20,33)$ and
$(21,33)$. Three further source ones give $V\to R$ by target31,
or $V\to R/4$ by target33 if a source zero follows. Using these
formal partial rows alone at an arbitrary exit would be invalid.
The complete compound rows are native:

$$
B\xrightarrow{1\,0^c1^7}R\ (c\ge4),\qquad
B\xrightarrow{2\,0^c1^7}R\ (c\ge5),
$$

when a nonzero label follows. Their target words are respectively
$a_1 2^{2c-8}u_8(31)$ and $a_2 2^{2c-9}u_9(31)$.
Both complete counts match. To see endpoint integrality symbolically,
the zero run supplies at least $3^8\mid w$; seven source ones
then give $w'=1/5\pmod{3^7}$. Since
$17/5+13556=31\cdot2187/5$, R is integral. Its parity is odd
when the next label is nonzero. The odd-endpoint criterion proves
every intermediate target valuation. With a zero next label,
$16\mid w'$ and $v_2(R)=2$, giving precisely the R/4 branch.

The clocks and slope have returned to B's values, but the intercept
has increased by $2846/2187$. That offset is unpaid.

The pure-one route to U is false for both H states: their virtual
orbits visit49/5 with the stated counts, whereas an H-to-U row
through $r$ ones requires $k=3r+m$ and $a=5r+1$. The displayed
visit gives $r=4$ and misses12 divisions. Every later or earlier
visit differs by a period $(3,5)$ of the same49/5 cycle, so the
same twelve-division discrepancy persists. Pure ones from B also
fail: its virtual orbit reaches49/5 at $(12,22)$ and subsequent
visits $(12+3t,22+5t)$, incompatible with $k=3r+7$.
Pure twos fail by the positive virtual input versus $U(-5/17)=-7$.

## R and C successors

R has the exact loop $1/131$. Its zero exit has $1/133$ and
endpoint R/4. The intercept $3389/2187$ reaches1 under
$z=(1,1,4,3,1,1,3)$, giving

$$
R\xrightarrow{1\,0^c/(133)z2^{2c-9}}H_9\quad(c\ge5).
$$

The H9-to-R completion supplies a closed R generator $1\,0^c1^7$.
Its ordinary integrality follows as above. These zero/one source
languages already have an earlier descent construction; here they
describe an actual component reached from the unpaid Z return.

At the source20 fixed point $w=9/59$, R begins at799957/129033.
The native word

$$
v=(3,2,1,1,2,1,1,2,2,2,1,2,8,1,1,1,1,1,2,3)
$$

has counts $(20,38)$ and enters133/59, with period $1^5,5$.
This cycle differs from B's cycle through289/59, so pure20 cannot
return R to B. Instead the exact rows are

$$
R\xrightarrow{(20)^4/v}C,
\quad C=\frac{68w}{3^{11}}+\frac{44369}{3^9},
\quad C\xrightarrow{20/(1^5,5)}C.
$$

Four20 blocks give $w=9/59\pmod{3^{11}}$, which makes C integral;
its numerator is odd. Six source zeros then give

$$
C\xrightarrow{0^6/(1,2,1,5,4,3,1,1,1,1,4)}H_{12}.
$$

The actual zero divisor makes the endpoint integral and odd. These
rows are complete, but no return from this branch to B, R or U is
forced on an arbitrary source. In particular local integrality does
not close the outstanding phases.

## Whole-suffix tests and the remaining gap

For a source suffix with complete data $(K,A,D)$, a B-to-U affine
row would require target counts and numerator

$$
k=K+7,\quad a=A-1,\quad
\rho=3\cdot2^{A-1}+17D-10710\cdot3^K.
$$

A B-to-Z1 row would require

$$
k=K+5,\quad a=A,\quad
\rho=\frac{17}{9}(D-630\cdot3^K).
$$

Exact complete-word decoding finds no B-to-U target among7168
suffixes: $s^a0^b1$ for $s=1,2$, $1\le a\le10$,
$1\le b\le128$, and $1^a2^c0^b1$, $1^a0^b2^c1$ for
$1\le a,c\le6$, $1\le b\le64$. It finds no B-to-Z1
target among13824 suffixes $s^a0^bt^c0$, $s,t=1,2$,
$1\le a,c\le6$, $1\le b\le96$. These are finite negative
tests, not all-length impossibilities. Their exact parameter domains
and decoding functions are retained with the evidence.

The translated family $Z_{k,L}=17(w+L)/3^k$ has an exact
same-division row criterion:

$$
\ell=K+k-k',\qquad
3^{k'}\rho(v)=17(2^A L'-3^K L+D).
$$

Here $L$ is an unbounded integer and the actual source supplies
$3^k\mid w+L$. Z1 is $Z_{2,0}$ and B is $Z_{7,630}$.
The Z1-to-B entry and B loop are first constructions in this family,
not a claim that every useful target has this form.

The next open link is to couple these returns at residual short-one
seams, such as two-runs followed by10 or112, until a whole ordinary
source returns both clocks and its intercept with strict primitive
rank. The
[[theory/g0_cycles/L8618_rational_r_entry_returns/_index|three complete R-entry calibrations]]
show that the same slope class can repair the U five-lap example.
They do not provide an all-length or ordinary-only return theorem.
