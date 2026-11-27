---
name: theory/models_computation/L9541_exact_guarded_composition_certificates/_proof
desc: "Author-recorded proof of L9541, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9541_exact_guarded_composition_certificates/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Signed cylinder

Let $k=|w|$, $s_i=i+\#B$ in its first $i$ letters, $P=2^{s_k}$ and
$Q=3^k$. A surviving trajectory satisfies

$$Qd_{\rm out}=Pd+E,\qquad
E=\sum_{i:w_i=B}\delta_i3^{i-1}2^{s_k-s_i},
\quad\delta_i\in\{-1,0,1\}.$$

Conversely terminal divisibility enforces every guard. Modulo three, the
first $A$ requires $3\mid d$, or the first $B$ fixes the unique permitted
digit. Divide by three and repeat. With positive source the resulting
native gap maps remain positive. Equivalently, put
$a_i=3^{i-1}2^{-s_i}\pmod Q$. Then

$$d+\sum_{i:w_i=B}a_i\delta_i\equiv0\pmod Q$$

is an exact survivor condition, with integral signed digits. Its solution
lattice has basis rows $(Q,0,\ldots,0)$ and $(-a_i,e_i)$. A reduced lattice
basis or real interval envelope is not an exclusion certificate; the full
box $1\le d\le X$, $|\delta_i|\le1$ must still be excluded.
For ordered concatenation $E_{UV}=P_VE_U+Q_UE_V$. The corresponding
absolute envelope has the same identity but must not replace the signed set.

## Cyclic successor formula

Write the complete source/image rows of $U$ as $(r,v)$ with
$0\le r<Q$, $0\le v<P$ and
$G_U(r+Qt)=v+Pt$. There are $3^{\#B(U)}$ rows: at each letter, exactly
one of the three ternary extensions passes $A$, and all three pass $B$.
The image bounds follow from strict monotonicity and $G_U(0)=0$,
$G_U(Q)=P$.

Let $Q'=3^{|V|}$ and $R_V$ be the allowed source residues of $V$. Form
$S=\{P^{-1}r'\pmod{Q'}:r'\in R_V\}$. In a row of $U$, put
$b=P^{-1}v\pmod{Q'}$ and $\ell=0$ for $r>0$, $\ell=1$ for $r=0$.
Then $r+Qt$ survives $UV$ exactly when $b+t\pmod{Q'}\in S$.
If $\operatorname{dist}$ is the forward cyclic distance from $b+\ell$
to $S$, the least positive source in that row is

$$r+Q(\ell+\operatorname{dist}).$$

The minimum over rows is $\mu(UV)$. Equivalently, exclusion through $X$
requires every row's inclusive cyclic interval
$[b+\ell,b+\lfloor(X-r)/Q\rfloor]$ to avoid $S$; empty intervals impose
no condition. Intervals of length at least a whole residue period meet
every nonempty $S$. The source $r$ and its image $v$ must remain paired.

The [local evidence](evidence/_index.md) checks all splits of words through
length six against direct replay and retains the complete 2187-row
certificate for $S_4S_4$. The exact minima are $79$ for $S_4$, $45322$
for $S_4^2$, $59$ for the separate $BS_4$, and $90842733$ for $S_5$.
Full row sets still cost $3^{\#B}$; a formula that queries them is not a
uniform inductive proof of a hard floor.

## Rounding fixed point and its cost

The total upward completions and inverse threshold maps are

$$f_A(x)=2\lceil x/3\rceil,\quad f_B(x)=\lfloor(4x+1)/3\rfloor,
\qquad h_A(y)=3\lceil y/2\rceil,\quad h_B(y)=\lfloor(3y+2)/4\rfloor.$$

For $w=c_1\cdots c_k$, put $F=f_{c_k}\circ\cdots\circ f_{c_1}$,
$H=h_{c_1}\circ\cdots\circ h_{c_k}$ and $R=H\circ F$. These maps are
nondecreasing. At one letter $h_cf_c(x)$ is the least allowed source at
least $x$. Peeling the inner pairs shows $R(x)\ge x$. If equality holds,
the first source must be allowed; strict increase of the partial native
map forces equality in the remaining word. Induction gives
$R(x)=x$ if and only if $x$ survives. Thus iteration from one reaches the
least positive survivor without overshooting it.

For a critical word every contiguous pure multiplier and inverse is less
than two. The upward errors of $f_A,f_B$ are at most $4/3,1/3$ and of
$h_A,h_B$ at most $3/2,1/2$. With pure multiplier $\lambda$ this yields
$F(x)\le\lambda x+8k/3$, $H(y)\le\lambda^{-1}y+3k$, and hence
$0\le R(x)-x\le25k/3$. Exceeding a proposed bound $X$ by literal iteration
needs at least $3(X-1)/(25k)$ sweeps. At exponential $X$ this procedure
is exponential; symbolic acceleration needs an additional theorem.

## Source-preservation obstruction

Directly, $\operatorname{Dom}(AB)\pmod9=\{0,3,6\}$ and
$\operatorname{Dom}(BA)\pmod9=\{0,2,7\}$. Both orders survive the same
input exactly when it is divisible by nine, and then both output $8x/9$.
But survival of a standard-word power does not imply survival of both
commutator orders at that source: $90842733$ survives the critical
$S_4^4$ and $S_4S_3$, while $S_3S_4$ fails its final $A$ at
$141621764\equiv2\pmod3$. Therefore commuting words cannot silently
replace the actual original-source cylinder.
