---
name: theory/g2_divergence/L4520_finite_affine_transport_rigidity/_proof
title: "Finite positive affine transport on one word-complete orbit — proof"
desc: "State-dependent prefix removal eliminates variable clocks; recurrent actual affine identities then force a literal shared endpoint."
tags: []
sources: []
created: 2026-10-27T01:20:00Z
updated: 2026-10-27T01:20:00Z
---

# Finite positive affine transport on one word-complete orbit — proof

***

This proves [[theory/g2_divergence/L4520_finite_affine_transport_rigidity/_index|L4520's finite-palette statement]]
at author standing. All affine coefficients below are rational.

## Normalize a complete affine machine

Let finitely many states carry maps $\Phi_q(x)=a_qx+b_q$ with
$a_q>0$ and $\Phi_q(\mathbb Z_2)\subseteq\mathbb Z_2$. Suppose that
for every state and every input parity $e$ some successor $q'$ and
integer $k\ge0$ satisfy

$$
T^k\Phi_q(x)=\Phi_{q'}(T(x))
\quad\hbox{for every }x\equiv e\pmod2. \tag{1}
$$

There may be multiple choices. Both $a_q,b_q$ are 2-adic integers.
Put $h_q=v_2(a_q)\ge0$. All values of $\Phi_q$ have the same
residue modulo $2^{h_q}$, hence the same first $h_q$ parity bits.
Thus

$$
\Psi_q=T^{h_q}\Phi_q=A_qx+B_q
$$

is affine, with positive 2-adic unit $A_q$ and $B_q\in\mathbb Z_2$.
On a smaller input cylinder fixing all $k$ output bits in (1),
comparison of slope valuations gives

$$
h_{q'}=h_q+1-k.
$$

Applying $T^{h_{q'}}$ to (1) now gives
$T\Psi_q=\Psi_{q'}T$ on the entire input parity class. If
$\delta\equiv e+B_q\pmod2$, with $\delta\in\{0,1\}$, comparison
of the affine expressions gives the unique normalized successor

$$
A_{q'}=3^{\delta-e}A_q,\qquad
B_{q'}=\frac{3^\delta B_q+\delta-A_{q'}e}{2}. \tag{2}
$$

After equal normalized maps are merged, the graph is deterministic.

Choose a state of greatest real slope $A_{\max}$. Its $B$ is even,
since otherwise input zero in (2) gives slope $3A_{\max}$.
Both successors therefore have slope $A_{\max}$. Repeated input
zero halves $B$ within a finite set, forcing $B=0$. This applies
to every state of maximal slope. Its input-one successor then has
$B'=(1-A_{\max})/2=0$, so $A_{\max}=1$.

At a least-slope state, odd $B$ and input one would give
$A_{\min}/3$, a contradiction. The same finite halving argument
gives $B=0$ and then $A_{\min}=1$. Every normalized slope is one.
Every intercept is even, and finite halving again makes it zero.
Consequently every $\Psi_q$ is the identity. If $u_q$ is the fixed
initial word of $\Phi_q$, then $\Phi_q=R_{u_q}$, the corresponding
inverse branch of $T$. No positivity of its intercept was assumed.

## A partial machine on one word-complete tape

The same normalization applies to every available edge of a partial
machine. Formula (2) makes the normalized graph deterministic even
when the original choices depend on the entire future.

Here is the needed finite graph argument. Every finite word occurs
infinitely often on a word-complete tape, since arbitrarily high powers
of it occur. A surviving path eventually stays in a strongly connected
component. If its internal graph with $S$ vertices has a missing label,
start with all possible vertices. Append a path of length at most
$S-1$ from one surviving endpoint to a missing internal edge and then
its label. This eliminates that possible start; determinism never
restores eliminated starts. At most $S$ repetitions give a word of
length at most $S^2$ unreadable internally from any vertex. Its late
occurrences contradict survival. Thus both labels occur internally
at every vertex, and the component is complete and closed.

The complete-machine argument makes every normalized map in this
component the identity. At a reached state, therefore,
$T^{h_q}(y_s)=x_t$, a shared endpoint for ordinary integer orbits.

## Obtain the machine from the actual orbit

Assume the hypotheses of L4520, with finite palette $\mathcal P$.
Choose an integer

$$
L\ge\max\{0,K-\min_{(a,b)\in\mathcal P}v_2(a)\}.
$$

Store the next $L$ input bits $u_t$, and change coordinates to
$X_t=x_{t+L}$. The actual anchor becomes

$$
y_{s_t}=\Phi_q(X_t),\qquad \Phi_q(X)=a_tR_{u_t}(X)+b_t.
$$

Only finitely many maps occur. Their slope has valuation
$L+v_2(a_t)\ge K$. One actual integer evaluation proves that their
intercept lies in $\mathbb Z_2$. Each map therefore takes
$\mathbb Z_2$ to itself and has its first $K$ output bits fixed.
The read input bit is the new bit at time $t+L$.

There are finitely many augmented transition tuples
$(q_t,q_{t+1},s_{t+1}-s_t,e_{t+L})$. Delete an initial segment
after which none of the finitely occurring tuples is used. Every
remaining tuple occurs at infinitely many distinct $X_t$, because
the one ordinary input diverges. On its input parity class both
sides of

$$
T^k\Phi_q(X)=\Phi_{q'}(T(X))
$$

are fixed rational affine functions: $k\le K$ and the output prefix
is fixed on the left. Equality at those actual $X_t$ makes this an
identity on the whole parity class. These identities supply a finite
partial machine traversed by the shifted word-complete input.
Normalization and the preceding component argument give

$$
y_{s_t+h}=X_t=x_{t+L}
$$

for some $t,h\ge0$. This is the required literal endpoint equality.
In particular the output then diverges, although that was not a premise.

## Controls, integrality and limits of the conclusion

For the odd map $(Mx+c)/2$ with odd $M>1$ and $c=\pm1$, formula
(2) becomes

$$
A'=M^{\delta-e}A,\qquad
B'=(M^\delta B+c\delta-cA'e)/2.
$$

The greatest and least slope arguments use $M$ and $1/M$; the
last intercept at $B=0$ is $c(1-A)/2$. The same shared-endpoint
rigidity holds for $3x-1$ and $5x+1$. It excludes neither their
cycles nor their divergent orbits.

The integer hypotheses supply integral intercepts and the one divergent
orbit supplies distinct recurrent evaluations. Formal tape compatibility
or changing finite positive lifts would not supply that last step.
The finite tests check all inverse prefixes through length four for
the three maps and a variable-clock machine with advances zero, one
and two. An additional finite rational grid has closed kernels exactly
equal to the inverse-prefix maps at delays zero through three.

At a minimum-completion divergent H2 input, a joined H2 source cannot
have a smaller completion. The theorem therefore blocks strict descent
in this finite-affine model at a word-complete input. It proves no
exclusion of that input. Unbounded palettes, unbounded output advances
and non-affine operations remain outside its hypotheses.
