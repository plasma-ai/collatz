---
name: theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_proof
desc: "A compatible nonpure paired 3N-17 cycle would refute uniform seeded confinement; defects 16 and 32 are excluded."
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_proof

***

## Exact ordinary auxiliary coordinate

For any positive-debt carry state, put

$$N=h_p2^d-17L.$$

At negative carry this is $17M+h_p2^d=U+h_q$.
At a positive crossing seed it is also a positive odd integer.
The table
$17+2^ah_{p'}-3h_p=\kappa(p,a)$ and the native carry law give

$$2^bN'=3N+\kappa(p,a)2^d-17.\tag{1}$$

On a zero-left-kick stretch, (1) is exactly the native ordinary
map $N'=(3N-17)/2^b$. It is not a rational or sign-free approximation.
Its pure phase cycle is

$$73\longrightarrow101\longrightarrow143\longrightarrow103
\longrightarrow73,\qquad b=1122.$$

## Arithmetic of a hypothetical nonpure cycle

For a paired exponent cycle with $b_0$ blocks and $S$ ones, set
$\delta=2b_0-S$. Then

$$K=4b_0-\delta,\qquad A=6b_0-\delta.$$

Modulo 17, the nonzero cycle value gives $3^K=2^A$.
Because $3^4=2^6\pmod{17}$ and $2/3\equiv12$ has exact order 16,

$$\delta\equiv0\pmod{16}.\tag{2}$$

If $\delta=0$, every block is $R_2=1122$. That affine block has
the unique fixed value 73 at phase $B$ (slope $81/64\ne1$);
an iterate has the same unique fixed value. Thus a nonpure cycle
has $\delta\ge16$ and $K$ a multiple of four.

The evidence follows the complete native paths from every odd
$1\le N\le143$ in each of the four phases. There are 288 starts,
at most six accepted rows before a forbidden row or repetition, and
only the pure cycle above. No magnitude or depth truncation is accepted.
Hence every value of any hypothetical nonpure cycle exceeds 143.

## Conditional construction of an ordinary reversing pair

Take any value $N$ of that cycle with its right phase $q$.
Choose a pure left phase $p$ and arbitrarily large $d>0$ satisfying

$$N\equiv h_p2^d\pmod{17}.$$

Such choices exist: powers of two form the eight nonzero squares
modulo 17; $h_T\equiv1$ is a square and $h_B\equiv5$ is a
nonsquare. Thus these two phases cover every nonzero residue.
Set

$$L=(h_p2^d-N)/17>0.$$

Continue the pure left phase cycle and the right auxiliary cycle.
Equation (1) makes the resulting $L$ obey the positive-unit carry
recurrence. Since $K$ is a multiple of four, a full right lap has
left division sum $3K/2$. Its debt change is

$$3K/2-A=-\delta/2\le-8.$$

Individual changes are $-1,0,1$, so the debt eventually first reaches
zero. At that endpoint,
$L=(h_p-N)/17<0$ because $N>143\ge h_p$.
At every earlier positive debt, $L$ is an odd integer. At zero debt
it is even. A row from positive carry at debt one to debt zero has
$a=1,b=2$ and $L'=(3L-1)/4>0$; it cannot make the first sign change.
Therefore a positive-to-negative crossing occurred earlier with
positive debt and $3L+1<2^d$. The parity and positivity force its
initial debt to be at least three. It is a crossing seed.

All finite rows constructed this way have ordinary realizations.
Choose $X$ in the exact dyadic cylinder of the entire left word and
set $Y=2^{d_0}X+L_0$. At positive debt the integer odd next carry
forces an odd right output; at zero debt the carry is even and the
right output is again odd. Thus each prescribed right exponent is
native. Increase the cylinder representative if necessary to keep
all values positive. At the final zero debt, $Y<X$.

The negative-carry segment stays at positive debt until this final
row. If L8625 held, its preceding debt-one state would have $M<4$.
Native descent to zero instead requires $M\equiv5\pmod8$, hence
$M\ge5$. This contradiction proves the conditional implication.
The same construction consequently refutes the sufficient L8636 if
such an auxiliary cycle exists.

This produces an ordinary open pair only. It does not impose either
half-conductor of a closed ordinary source, and it makes no reverse
reduction from the restricted source exclusion to a recognized
external open problem.

## All-length exclusions at the first two possible defects

Follow the complete native path from every odd $N\le6001$ and every
phase: 12004 starts, at most eleven accepted rows before termination
or repetition, and only the pure cycle. This finite calculation is
reconstructed on every run. It implies that every value of a nonpure
cycle would be an odd integer at least 6003.

Positive auxiliary closure requires $3^K>2^A$. At $\delta=16$,
the least possible block count is $b_0=28$, with $(K,A)=(96,152)$;
at $\delta=32$ it is $b_0=56$, with $(K,A)=(192,304)$.
These thresholds are exact integer comparisons.
Multiplication around a cycle whose every value is at least 6003 gives

$$2^A=\prod_i(3-17/N_i)\ge(17992/6003)^K.$$

But the exact inequalities

$$17992^{96}>2^{152}6003^{96},\qquad
17992^4>64\cdot6003^4$$

contradict that relation at the $\delta=16$ base and every larger
$b_0$. The $\delta=32$ base is the square of the first inequality,
and the same four-row comparison handles every larger block count.
Thus both defects are excluded, without a word-length cutoff.

By (2), any remaining defect is at least 48. At fixed $b_0$ the
ratio $3^K/2^A=(81/64)^{b_0}(2/3)^\delta$ decreases with $\delta$.
Since $3^{4\cdot82-48}<2^{6\cdot82-48}$, positive closure also
forces $b_0\ge83$.

## Controls and scope

The finite replay checks (1) on 4878 pure-left rows from every
crossing seed of initial debt $3,\ldots,10$, and reconstructs both
complete auxiliary path domains. Finite path guards fail on
incompletion. The symbolic construction above supplies the
all-cycle implication; the product comparison supplies the
all-length exclusions.

The positive unit in the original map is responsible for the $-17$
in (1). Scaled ordinary $3x-1$ cycles have $17\mid N$ and cannot
satisfy $N\equiv h_p2^d\pmod{17}$; the implication makes no claim
about them. The positive $5x+1$ and negative $3x+1$ controls likewise
are not subject to this positive-unit three-multiplier statement.
The uniform cone must meet this additional auxiliary obligation;
a theorem restricted to actual antipodes of one closed source
could have a smaller burden. No such restricted theorem is proved here.
