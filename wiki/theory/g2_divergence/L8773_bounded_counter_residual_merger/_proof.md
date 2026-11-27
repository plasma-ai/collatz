---
name: theory/g2_divergence/L8773_bounded_counter_residual_merger/_proof
title: "Bounded counter residuals force merger on a word-complete input: argument"
desc: "Author-recorded argument, with exact hypotheses and controls."
tags: []
sources: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:20:09Z
---

# Bounded counter residuals force merger on a word-complete input: argument

***

Put $A_t=3^{k_t}$. Enlarge the residual bound to an integer $M\geq1$.
Actual integer endpoints imply

$$C_t\in 3^{\min(k_t,0)}\mathbb Z.$$

In particular its denominator is odd, so its parity is defined and
$\delta=e+C\pmod2$. The centered identities give the deterministic rules

$$
\begin{array}{c|c}
(e,\delta)&(A',C')\\\hline
(1,1)&(A,3C/2)\\
(0,0)&(A,(C+1-A)/2)\\
(1,0)&(3A,3(C-A)/2)\\
(0,1)&(A/3,(C+1)/2).
\end{array}
$$

Only the third rule increases $A$. Bounds on both adjacent residuals imply
$A\leq5M/3$ before such a step, hence $A'\leq5M$. Thus

$$0<A_t\leq B:=\max(A_0,5M).$$

Choose $L,J$ such that $2^L\geq4(M+1)$ and $(3/2)^J\geq4(M+1)$,
and put $\varepsilon=\min(1/4,(M+1)/3^J)$ and $U=0^L1^J$.
A path starting at $A\leq\varepsilon$ cannot read $U$ while staying in the
residual strip. During its zeros, $A$ does not increase and
$C'\geq(C+1-A_{\rm start})/2$, so

$$C_L\geq1-A_{\rm start}-(M+1)/2^L\geq1/2.$$

During its ones, $A_j\leq3^j\varepsilon$ and $C'\geq3(C-A)/2$.
Summing the recurrence gives

$$C_{L+J}\geq\tfrac12(3/2)^J
 -\varepsilon\bigl(3^J-(3/2)^J\bigr)>M.$$

Indeed the first term is at least $2(M+1)$ and the subtracted term is
strictly less than $M+1$. This contradiction does not require choosing the
output bits; it holds for every possible output choice.

Consequently a surviving occurrence of $U$ starts with
$\varepsilon<A\leq B$. There are finitely many possible powers of three,
and the displayed integer lattice leaves finitely many $C$ at each slope.
Their surviving images after $U$ form a finite set $F$.

Every nonidentity point in $F$ has a finite eliminating input word. Feed zero
if $C=0$, and one otherwise. At $C=0,A\ne1$, zero gives
$C'=(1-A)/2\ne0$ without changing $A$. At $C\ne0$, an odd residual gives
an increase of $A$ by three; an even residual gives $3C/2$ without changing
$A$. A nonzero rational with odd denominator has finite nonnegative
$2$-adic valuation, which the latter rule decreases by one. Thus only
finitely many such steps occur between increases of $A$. Only finitely many
increases fit under $B$. This process must leave the strip or reach
$(A,C)=(1,0)$ in finite time.

Eliminate one surviving nonidentity state at a time, applying its word to
all current survivors. Determinism never increases their number and identity
is absorbing. A finite concatenation $V$ therefore eliminates every
nonidentity state in $F$. The fixed word $UV$, which depends only on the
initial bound and slope, occurs in the input tape. Strip exit is impossible,
so identity is reached. Its actual endpoint relation is $x_t=y_t$.

## The already-paid half-source

If $h=(n-1)/2$ is positive and the synchronous raw relation has slope
$A_t=2\cdot3^{k_t}$, move the input one step forward. With
$X_t=T^{t+1}n$, $Y_t=T^t h$ and input parity $e_t$ the new relation is

$$X_t+1=3^{k_t+e_t}(Y_t+1)+(3^{e_t}C_t+1-e_t)/2.$$

Its counter increment is the difference of the new input and output parities.
Bounded raw residual gives bounded new residual; deleting the first input bit
preserves word completeness. The theorem then supplies a literal join of $h$
to $n$. It supplies neither residual boundedness nor word completeness at an
arbitrary H2 minimum.

## Controls and exact scope

With center $3x+1$ the same argument works for $5x+1$, replacing three by five
and $B$ by $\max(A_0,7M)$. For $3x-1$ use center $x-1$ and reverse the
residual sign. These are structural merger implications and exclude neither
control's cycles. They are checked on actual integer pairs in the evidence.

Word completeness cannot simply be removed from this argument: in the signed
map take $x_t$ cycling through $5,7,10$ and $y_t=1$. Then
$x_t-1=A_t(y_t-1)-C_t$, with $A_t=3^{-\lfloor t/3\rfloor}$ and
$C_t=-4,-6,-9$ periodically. The counter tends to minus infinity, the residual
is bounded, and the shallow input is $(110)^\infty$, but the cycles never
merge. This does not refute an extension specific to positive divergent
$3x+1$ inputs; that extension remains open.
