---
name: research/spine_potential/g1_tower_kill_l527/complete_row_spatial_moments
title: "Complete-row spatial moments and reset boundary budgets"
desc: |
  Exact generating-polynomial and spatial-moment balances for rational-base
  orbit rows, including moving support and every reset boundary. The tested
  exponential budget has summable forced strip costs on an irregular H1 word;
  its full boundary flux recovers the run congruence without excluding a seed.
tags: []
sources: []
created: 2026-10-26T06:39:34Z
updated: 2026-10-26T06:39:34Z
---

# Complete-row spatial moments and reset boundary budgets

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/complete_row_spatial_moments/evidence/_index|evidence/]]: Exact author checks of complete normalization rows, spatial moments,
moving support, ordered reset flux, integer congruences and controls;
includes a certified bound on the irregular word's full low-strip cost.

***

The complete-row moment construction does not supply the arithmetic step
needed for [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. Its
strongest tested scalar repair retains the whole generating polynomial,
the initial finite word, and the ordered odd injections and even resets.
It gives an exact positive-current budget. However, the current forced by
the irregular H1 word, through **all** its reset rows and their low-strip
boundaries, is summable. Increasing depth does not exhaust this budget.

These are author-recorded identities and a scoped failure of a proposed
lower-cost implication. They neither exclude an H1 class nor construct
an infinite integer H1 orbit. A theorem controlling the high-digit tails
by additional arithmetic remains possible, but no tested such theorem
is supplied here. The full finite-seed H1 exclusion remains equivalent
to L527, not a smaller keystone.

The calculation uses the exact rational-base recurrence retained in the
[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/_index|nonautonomous
height and trace audit]]. No additional outside theorem is imported.
In particular, it does not reuse that audit's failed autonomous or
nonlinear-degree interfaces.

## Complete rows and their boundary terms

For odd $p\geq3$, write the canonical base-$p/2$ expansion of a
nonnegative integer $n$ as

\[
A(u)=\sum_{i=0}^{L-1}a_i u^i,\qquad
n=\frac12 A(p/2),\qquad 0\leq a_i<p.
\]

The digits are obtained by repeated division $2n=pn'+a_0$.
Thus every suffix obtained by removing low digits is again the
canonical expansion of a nonnegative integer. The full integrality
condition for a finite word, with leading zeros permitted, is

\[
P_A=\sum_{i=0}^{L-1}a_i p^i2^{L-1-i}\equiv0\pmod{2^L},
\qquad n=P_A/2^L. \tag{1}
\]

For a halving row, retain its input length $L$, its output digits
$b_i$, and every carry in

\[
2z_i+2b_i=pz_{i+1}+a_i\quad(0\leq i<L).
\]

Set $B(u)=\sum b_i u^i$ and $C(u)=\sum z_{i+1}u^i$, with both
sums over $0\leq i<L$. Multiplying by $u^i$ and summing gives

\[
2B(u)-A(u)=(p-2u)C(u)-2z_0+2z_Lu^L. \tag{2}
\]

This formula also applies to a cropped row with a nonzero right carry.
On a complete canonical integer input, the halving algorithm starts
and ends at zero, and its carries belong to $\{0,1,2\}$.
For the terminal assertion, let $n_i$ be the integer state in the
input's division algorithm, so $2n_i=pn_{i+1}+a_i$ and $n_L=0$.
The digit rule gives $b_i=(n_i-z_i)\bmod p$ and hence
$n_{i+1}-z_{i+1}=2\lfloor(n_i-z_i)/p\rfloor$.
Starting at $n_0-z_0=n\geq0$, this stays nonnegative. Therefore
$0\leq z_L\leq n_L=0$. This remains true when the input integer
is odd; in that case the output is not an integer.
In an orbit row, (1) and the even input parity are also imposed.

Trimming output zeros changes its length, but not (2); summing rows
does not presume one fixed support length. At $u=p/2$, (2) is exactly
the value recurrence with its boundary values. It does not turn
terminal carry zero into an integrality test.

Let $M_j(A)=\sum i^j a_i$ and $C_j=\sum i^jz_{i+1}$, for
$j=0,1,2$. Apply $(u\,d/du)^j$ to (2) at $u=1$. The mass and first
two spatial-moment balances are

\[
\begin{aligned}
2M_0(B)-M_0(A)&=(p-2)C_0-2z_0+2z_L,\\
2M_1(B)-M_1(A)&=(p-2)C_1-2C_0+2Lz_L,\\
2M_2(B)-M_2(A)&=(p-2)C_2-4C_1-2C_0+2L^2z_L.
\end{aligned} \tag{3}
\]

For $3x+1$ and $5x+1$, an odd step appends the low digit $1$:
$A'=1+uA$. Its increments in these three moments are
$1,M_0,2M_1+M_0$. On complete rows, therefore,

\[
\begin{aligned}
M_0(A_N)-M_0(A_0)
 &=O_N+\tfrac12\sum_{t:\,x_t\ \mathrm{even}}((p-2)C_{0,t}-M_{0,t}),\\
M_1(A_N)-M_1(A_0)
 &=\sum_{t:\,x_t\ \mathrm{odd}}M_{0,t}
   +\tfrac12\sum_{t:\,x_t\ \mathrm{even}}((p-2)C_{1,t}-2C_{0,t}-M_{1,t}),\\
M_2(A_N)-M_2(A_0)
 &=\sum_{t:\,x_t\ \mathrm{odd}}(2M_{1,t}+M_{0,t})
   +\tfrac12\sum_{t:\,x_t\ \mathrm{even}}((p-2)C_{2,t}-4C_{1,t}-2C_{0,t}-M_{2,t}).
\end{aligned} \tag{4}
\]

Here “odd” and “even” refer to the input value at time $t$, not the
parity of $t$. All sums have $0\leq t<N$.

## Moving the spatial origin does not remove the funding

To measure from the current right edge, put $h_t=L_t-1$ and
$R_j(A_t)=\sum(h_t-i)^ja_{i,t}$. Write $\Delta L=L_{t+1}-L_t$ and
$\Delta M_j=M_{j,t+1}-M_{j,t}$. Exactly,

\[
\begin{aligned}
\Delta R_1&=h_{t+1}\Delta M_0-\Delta M_1+\Delta L\,M_{0,t},\\
\Delta R_2&=h_{t+1}^2\Delta M_0-2h_{t+1}\Delta M_1+\Delta M_2\\
 &\quad+\Delta L(2h_t+\Delta L)M_{0,t}-2\Delta L\,M_{1,t}.
\end{aligned} \tag{5}
\]

Odd appends now inject $1,L_t,L_t^2$ into $R_0,R_1,R_2$.
Their spatial cost has moved to the boundary, not disappeared.
Even the integer row $2\mapsto1$, with digit words $(1,2)$ and
$(2)$, changes $R_1$ by $-1$. Dropping the $\Delta L M_0$ term
would give $+2$, the wrong sign.

Nor do length and these moments retain (1). The two length-eight
digit words, written low digit first,

\[
(0,1,2,1,1,0,1,2),\qquad(1,0,1,2,0,1,2,1)
\]

both have $(M_0,M_1,M_2)=(8,32,168)$ in base $3/2$. Their values
are respectively $30$ and $7355/256$. This refutes use of those
summaries alone to certify integrality. It is not a counterexample to
an argument that also enforces the entire congruence (1).

## An exact budget that retains reset order

Let $O_t,E_t$ count the odd and even inputs before time $t$.
For $c=1$, the two branch identities are

\[
A_{t+1}=1+uA_t\quad\hbox{or}\quad
2A_{t+1}=A_t+(p-2u)C_t. \tag{6}
\]

For the $3x-1$ control, normalize the signed append $-1+uA_t$.
If $h_i$ are its signed normalization carries, put
$K_t(u)=-\sum h_{i+1}u^i$. The carries are $0$ or $-1$, the complete
row ends at zero, and

\[
A_{t+1}=c+uA_t+(p-2u)K_t,\qquad c=-1,\quad K_t\geq0.
\]

For $c=1$ take $K_t=0$. The moment contribution of this correction
is $(p-2)K_0$, $(p-2)K_1-2K_0$, and
$(p-2)K_2-4K_1-2K_0$, respectively; the mass injection is $c$.
This is the signed control version of (4).

The full ordered telescope is

\[
2^{E_N}A_N(u)=u^{O_N}A_0(u)+cF_N(u)+(p-2u)G_N(u), \tag{7}
\]

where

\[
\begin{aligned}
F_N(u)&=\sum_{t:\,x_t\ \mathrm{odd}}2^{E_t}u^{O_N-O_t-1},\\
G_N(u)&=\sum_{t:\,x_t\ \mathrm{even}}2^{E_t}u^{O_N-O_t}C_t(u)
       +\sum_{t:\,x_t\ \mathrm{odd}}2^{E_t}u^{O_N-O_t-1}K_t(u).
\end{aligned}
\]

All these exponents are nonnegative. In particular, the weights of the
rows depend on the actual order of the resets. Evaluation at $p/2$
is precisely

\[
2^Nx_N=p^{O_N}n+c\sum_{t:\,x_t\ \mathrm{odd}}p^{O_N-O_t-1}2^t. \tag{8}
\]

Thus neither the exact affine recurrence nor its congruence modulo
$2^N$ has been replaced by a density statistic.

The concrete repair is to evaluate (7) at $s>p/2$ and divide by
$s^{O_N}$. Write $f_N=s^{-O_N}F_N(s)$ and
$g_N=s^{-O_N}G_N(s)$. Then

\[
0\leq 2^{E_N}s^{-O_N}A_N(s)
 =A_0(s)+cf_N-(2s-p)g_N,\qquad g_N\geq0. \tag{9}
\]

This is a nonlocal finite-initial-word budget, with all odd sources
paid. At $s=p/2$ its current coefficient vanishes; below that value
the coefficient has the wrong sign for this depletion argument.
The first tests use $s=2$ for $p=3$ and $s=3$ for $p=5$.

## Every reset across a deep strip

Consider $d$ odd appends followed by $e$ even steps, in the $c=1$
family. Let $A$ be the anchor word and $S_d(u)=1+\cdots+u^{d-1}$.
Before the first reset the word is $S_d+u^dA$. Its first $d$ carry
coefficients equal one, for every odd $p\geq3$. The first output is
exactly

\[
\frac{p-1}{2}S_d+1+u^d A_{(x-1)/2}. \tag{10}
\]

Here $A_m$ denotes the canonical integer word of $m$, and $x$ is
the anchor. Thus the full tail is kept, not replaced by a terminal
carry state.

For the $j$th even row, indexed from zero, split its carry polynomial
at position $d$ as $C_j=C_j^{<d}+u^dC_j^{\geq d}$, and retain the
carry $z_{j,d}$ across that cut. Define

\[
H_{d,e}=\sum_{j=0}^{e-1}2^jC_j^{<d},\quad
J_{d,e}=\sum_{j=0}^{e-1}2^jC_j^{\geq d},\quad
Z_{d,e}=\sum_{j=0}^{e-1}2^jz_{j,d}.
\]

If $V$ and $U$ are the output's low-$d$ prefix and remaining suffix,
respectively, summing (2) across **all** $e$ resets gives

\[
\begin{aligned}
2^eV &=S_d+(p-2u)H_{d,e}+2u^dZ_{d,e},\\
2^eU &=A+(p-2u)J_{d,e}-2Z_{d,e}.
\end{aligned} \tag{11}
\]

The two boundary terms cancel only when prefix and suffix are both
retained. Since $U$ is an integer suffix, the second equation also
gives the exact arithmetic statement

\[
\frac{x-Z_{d,e}}{2^e}=\frac12 U(p/2)\in\mathbb Z_{\geq0}. \tag{12}
\]

For $e\leq d$, clearing the dyadic denominator in the first equation
at $p/2$ gives

\[
1+(p-2)Z_{d,e}\equiv0\pmod{2^e}. \tag{13}
\]

For $p=3$, the bound $0\leq Z_{d,e}\leq2(2^e-1)$ makes this
$Z_{d,e}=2^e-1$. Hence the suffix is exactly
$A_{(x+1)/2^e-1}$. This is the original odd-run congruence
$x\equiv-1\pmod{2^d}$ at the smaller modulus, not a new
incompatible residue. In the $5x+1$ control (13) instead recovers
$3x+1\equiv0\pmod{2^e}$, again its transported clock congruence.

For a fully explicit boundary test take $p=3,d=6,e=3$. The three
low carry rows are

\[
(1,1,1,1,1,1),\quad(0,1,1,1,1,1),\quad(1,0,1,1,1,1).
\]

They give $H=(5,3,7,7,7,7)$, $Z=7$, and
$V=(2,0,2,1,1,1)$. At $u=2$, the first equation of (11) is
$528=63-431+896$. The boundary flux is indispensable.
Its integer realization occurs at the first block of each retained
irregular-word prefix.

## Deciding test: the forced cost is summable on H1

Use the explicit word from the
[[research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/_index|irregular-word
audit]]:

\[
d_i=4+\lfloor\log_2(i+1)\rfloor+\tau(i),\qquad
e_i=\lfloor d_i/2\rfloor,\qquad
\omega=1^{d_1}0^{e_1}1^{d_2}0^{e_2}\cdots,
\]

where $\tau(i)$ is binary digit-sum parity. It has $d_i\geq6$,
$-1\leq d_{i+1}-d_i\leq2$, and unbounded logarithmic run lengths.
The decreasing discounted peak scores make each run start
present-dominated. The least pd depth in run $i$ is
$\lceil(3d_{i+1}-2e_i)/5\rceil\to\infty$; zero positions are
not pd. This is the literal H1 tending condition, not a mere
unboundedness claim. General H1 is not assumed to have this grammar.

Let $O_i,E_i$ count the odd and even steps before block $i$, and put
$r_i=2^{E_i}s^{-O_i}$. The block's positive odd injection in (9) is

\[
I_i=r_i\sum_{j=1}^{d_i}s^{-j}
   =r_i s^{-d_i}S_{d_i}(s). \tag{14}
\]

The right side is also exactly the weighted current of the first
carry-one strip. At $s=(p+1)/2$, its price $2s-p$ is one, so that
first strip consumes precisely the odd injection, with no strict
surplus. Subsequent resets must still be counted.

The total low-strip current across those resets is

\[
Q_i=r_i s^{-d_i}H_{d_i,e_i}(s)
 \leq\frac{2r_i(2^{e_i}-1)}{s-1}. \tag{15}
\]

This follows directly from $0\leq z\leq2$, with no discarded
right-boundary term. At $s=2$, set $a_i=r_i2^{e_i}$. Then

\[
\frac{a_{i+1}}{a_i}=2^{e_{i+1}-d_i}\leq\frac14,
\]

using $e_{i+1}\leq e_i+1$ and $d_i\geq6$. Thus the entire
nonnegative sum $\sum Q_i$ converges. The same is true after
weighting each spatial carry by its position or its squared position:
the extra factors are at most $d_i$ and $d_i^2$, and
$d_{i+1}/d_i\leq4/3$. The cut flux in (11) is also bounded by
$2(2^{e_i}-1)$ and is summable under the same weights.

The intrinsic low rows do not depend on the high seed digits.
Computing their first 32 blocks, and bounding the remaining tail by
$(8/3)a_{33}$, gives the exact enclosure

\[
7.695763597586<\sum_{i\geq1}Q_i<7.695763597587. \tag{16}
\]

The tail bound is
$1/127605887595351923798765477786913079296$.
This is an infinite-series bound, not an inference from numerical
stabilization. It refutes the proposed word-level implication
“H1 forces infinite expenditure in the reset-complete low-strip
budget.” It does not settle which infinite words have integer seeds.

The full high-digit current is not silently set to zero. There is a
separate conditional check on the entire budget. Put $q=p/2$ and
$\alpha=\log_qs>1$. For any canonical integer word,

\[
A_n(s)\leq C_{p,s}n^\alpha.
\]

Indeed its leading digit gives $q^{L-1}\leq2n$, and its digits
give $A_n(s)\leq(p-1)s^L/(s-1)$. If one positive integer orbit
realized the prescribed word, (8) would give
$x_t\leq Mq^{O_t}2^{-E_t}$ for a fixed $M$: its positive source
series at $q$ converges since $2^{E_i}q^{-O_i}$ decays geometrically
in the accumulated run length and $q>\sqrt2$.
Since $E_t\to\infty$,

\[
2^{E_t}s^{-O_t}A_{x_t}(s)
 \leq C_{p,s}M^\alpha2^{-(\alpha-1)E_t}\longrightarrow0.
\]

Consequently (9), conditional on such a realization, reads

\[
g_\infty=\frac{A_0(s)+cf_\infty}{2s-p}. \tag{17}
\]

It is a finite full-current balance. An exclusion via (17) would need
new arithmetic restricting the possible finite value or the high-digit
row sequence. Positivity, the first two moments, and the forced strip
costs do not provide that restriction. No full-boundary exclusion
theorem is asserted to survive these tests.

## Integer samples and controls

Every actual orbit sample starts from one fixed positive integer and
checks (1) on every complete row. In contrast, the irregular-word
samples use a different positive realizer for each prefix. For a
length-$N$ prefix, its seed is the least nonnegative solution of (8)
modulo $2^N$. These residues are compatible, but compatibility is
insufficient: a terminating nonnegative binary seed exists exactly
when the residues eventually stabilize: an integer is its own residue
once $2^N$ exceeds it, and stabilization fixes every binary digit.
This is where the single finite seed enters; it is never replaced by
a rational or 2-adic seed.

| Diagnostic | Exact coverage | Role |
| --- | --- | --- |
| $3x+1$, seed $27$ | 180 shortcut steps; digit lengths 1 through 20 | One genuine finite-seed orbit, followed into its known cycle |
| $2^d-1$ | $d=2,4,8,16,32,64,128$; all $d$ odd steps and all $v_2(3^d-1)$ following even steps | Arbitrarily long valid strips, with the whole tail and all reset fluxes |
| Irregular word | 4, 8, 16, 32 blocks; 37, 79, 170, 374 steps | Changing finite realizers; seed bit lengths 36, 78, 169, 371 for $3x+1$ |
| $3x-1$, seed $5$ | 30 steps, including signed-append normalization | Exact transported cycle and its boundary costs |
| $5x+1$, seeds $1,7$ | 50 and 256 steps | Exact cycle and an actual finite orbit prefix; no divergence claim |
| Both controls, irregular word | The same four prefix lengths | Their own compatible integer realizers and transported clocks |
| $5x+1$, seed $(2^d-1)/3$ | Even $d=2,4,8,16,32,64$; full first block | Long-strip boundary test in base $5/2$ |

The control clock is $(p-2)x+c$. Its nonzero valuation counts the
remaining consecutive odd steps. The $3x-1$ cycle $5,7,10$ has depths
$2,1,0$; the $5x+1$ cycle $1,3,8,4,2$ has depths $2,1,0,0,0$.
These cycles do not satisfy H1 and do not refute a divergence-only
claim. They test any proposed intermediate assertion that a positive
charge must exhaust the finite boundary on every infinite row sequence.

For one $3x-1$ cycle, (9) at $s=2$ reads
$21/2=21-3/4-39/4$. Repetition gives the finite full-current sum
$39/2$. For one $5x+1$ cycle at $s=3$, it reads
$16/9=2+4/9-2/3$; repetition gives full-current sum $6$.
The $3x+1$ cycle $1,2$ at $s=2$ has injection and current both
$1/2$ per cycle, and no net depletion. Thus deleting either the
sources or the time discount would produce a false intermediate
claim. The tested budget itself respects all these controls.

## Consequence for the proof sketch

The proposed chain is: one integer H1 orbit gives complete admissible
rows; the ordered identity bounds weighted current by the initial
word plus all odd injections; increasing pd depths force expenditure
to exceed that full allowance; contradiction. The first two
implications are explicit, with every boundary and congruence. The
tested comparison was divergence of the forced expenditure when the
odd-source sum is finite; it fails by (15)–(16). No finite source sum
is asserted for every H1 word.
The moving-edge repair (5) and the full scalar repair (9) do not close
that link. The stronger arithmetic flux (12)–(13) recovers a required
run congruence rather than contradicting it.

The useful outcome is this decision about a concrete mechanism, beyond
the local carry self-loop obstruction. A further full-boundary
H1-exclusion statement would still be the target in this encoding.
No credible tested replacement for its arithmetic step is supplied
here, so these calculations alone do not warrant a larger attack on
the scalar-moment mechanism. This is not an obstruction to nonlinear
functionals or to arithmetic arguments that use additional relations
between the high-digit tails.

## Executable scope

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/complete_row_spatial_moments/evidence/main.py
```

The driver uses exact integer and rational arithmetic and the shared
optimization-safe checker. It independently constructs integer words
by division and checks the row polynomials, moment and moving-support
identities, complete ordered telescope, whole-word congruences, every
cropped reset boundary, exact integer suffixes, the controls, and (16).
Full coverage is the only mode and normally takes under a minute.
Generated JSON is disposable output. The infinite H1 and summability
arguments are the prose proofs above; no finite sample proves L527.
