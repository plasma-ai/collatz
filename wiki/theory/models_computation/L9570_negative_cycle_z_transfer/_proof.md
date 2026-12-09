---
name: theory/models_computation/L9570_negative_cycle_z_transfer/_proof
desc: "Moving the last odd input of a negative cycle pays an integral affine change of variables and retains every native parity guard."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L9570_negative_cycle_z_transfer/_proof

***

Let $T(x)=x/2$ for even integers and $T(x)=(3x+1)/2$ for odd integers,
including negative integers. A native word $w$ of length $b$ and $a$ odd
inputs has affine map $(3^a x+B_w)/2^b$ on its parity cylinder. The
congruence $2^b\mid3^a x+B_w$ is equivalent to that whole cylinder.
For completeness, its reduction modulo two forces the first specified bit:
the offset is odd exactly when that bit is one. Apply that first native step,
divide the congruence by two, and repeat for the remaining suffix. This
proves the equivalence inductively, also for negative $x$. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The fixed word has an odd input, since division by $2^b$ fixes no negative
integer. Thus its offset is positive. For the negative fixed point,
$B_0=c(p-q)>0$, so $p>q$. Locally the
words $10$ and $01$ have maps $(3x+1)/4$ and $(3x+2)/4$. The common
prefix of length $i$ multiplies their offset difference by $H=2^i$;
there are no subsequent odd inputs to multiply it by three. Thus

$$B_1=B_0+H. \tag{1}$$

Substitute $x=Hg-c$. For each $\epsilon\in\{0,1\}$,

$$q x'=p x+B_0+H\epsilon
\quad\Longleftrightarrow\quad
qg'=pg+\epsilon. \tag{2}$$

If $g,g'$ are integers, the forward implication to native dynamics uses
the full parity-cylinder equivalence just proved. Conversely both words
have the same first $i$ bits as $-c$. Uniqueness of that length-$i$
cylinder gives $x\equiv-c\pmod H$ at every continuing anchor, including
the first one of an infinite chain. Thus $(x+c)/H$ is an integer at
every anchor and (2) holds. For a finite word, the final anchor need not
lie in this lattice; a finite dictionary must impose that extra condition.

The allowed residues of $g$ are $0$ and $-p^{-1}$ modulo $q$.
At these residues the required ceiling correction is respectively zero
and one. Hence (2) is exactly the stopped ceiling map in the statement.
A positive native chain gives positive $g$. An infinite positive $g$
chain satisfies $g_n\ge(p/q)^n g_0$, so $Hg_n-c$ has a positive
tail tending to infinity. Choosing its first positive anchor gives one
ordinary positive Collatz source. All later native values stay positive.
This proves the claimed equivalence; no varying CRT lift is selected.

## Two exact instances

The negative cycles are checked by literal iteration or the cylinder test.
Their data are

| $c$ | $w_0,w_1$ | $p,q$ | $H$ | $B_0,B_1$ | native source residues | stopped residues |
| --- | --- | --- | --- | --- | --- | --- |
| $5$ | $110,101$ | $9,8$ | $2$ | $5,7$ | $3,1\pmod8$ | $0,7\pmod8$ |
| $17$ | $11110111000,11110110100$ | $2187,2048$ | $128$ | $2363,2491$ | $2031,1647\pmod{2048}$ | $0,221\pmod{2048}$ |

For example $-5\mapsto-7\mapsto-10\mapsto-5$. The second fixed
word has seven odd inputs in eleven steps and offset $17(2187-2048)$.
Both bases satisfy $q<p<2q$.

## From a Z-number to one ordinary integer

Suppose $\lambda>0$ and $0\le f_n=\{\lambda(p/q)^n\}<1/q$
for every $n\ge0$. Set $g_n=\lfloor\lambda(p/q)^n\rfloor$. Then

$$e_n=qg_{n+1}-pg_n=pf_n-qf_{n+1}\in(-1,2).$$

It is an integer, hence zero or one. Since $p/q>1$, a fixed finite shift
makes $g_n$ positive. Equation (2) then gives a positive divergent native
orbit. Consequently boundedness rules out Z-numbers at each displayed base.
This elementary argument is the specialized digit mechanism associated with
Lemma 3.1 of the published source; no general proposition about arbitrary
residue sets, normality conjecture or distribution theorem is consumed.

## Exact weighted subproblem

For any one positive integer chain $qg_{n+1}=pg_n+\epsilon_n$, define

$$C=g_0+\frac1p\sum_{j\ge0}\epsilon_j(q/p)^j>0.$$

Telescoping gives

$$C(p/q)^n-g_n=\frac1p\sum_{j\ge0}\epsilon_{n+j}(q/p)^j. \tag{3}$$

If every tail sum is below $p/q$, the right side is in $[0,1/q)$,
so $C$ is a Z-number and $g_n$ its integer parts. Conversely the
preceding Z-number construction has bounded $f_n$; taking the limit in
the telescoping identity gives (3) with $C=\lambda$ after the same
finite shift. This proves existence equivalence for the weighted integer
subproblem, not for all formal binary tapes.

The infinite native grammar has exact rate $\log_2(p/q)/b$: at anchors,
$g_0(p/q)^n\le g_n\le(p/q)^n(g_0+1/(p-q))$, and finitely many
within-block positive affine maps preserve the limit. It is therefore a
literal divergent instance that any complete boundedness argument must
exclude. Neither real tails nor finite congruences alone choose its source.

## Controls and scope

The positive $3x-1$ cycles at $5$ and $17$ are the signed counterparts
of the negative anchors used here. They are retained, not excluded. The
$5x+1$ words $110,101$ instead act as $(25x+7)/8$ and $(25x+9)/8$
on sources $x\equiv1,7\pmod8$, respectively; they do not obey the
displayed ternary identity. No boundedness
assertion for either control map is inferred. Ordinary integrality enters
at the shared-prefix lattice, at each native guard and at the single
fixed source produced after the finite shift.
