---
name: theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms/_proof
desc: |
  Isolate single counts by the two gaps. Count the mixed
  rows at each size and recover the shifts with probes
  that change one letter.
tags: []
sources: []
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms/_proof

***

For [[theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms/_index|L15061]]
## Isolating rows

For count $p$ write $D_p$ for the suffix numerators modulo
$2^n$, with size $d_p=\binom np$. In L15060 write $L_i$
for the integer label before reduction, so
$$
 L_0(uw)=3^p L_{-p}(u)+3^p b_{-p}-b_0+2^k N(w)
$$
for prefix $u$ and suffix $w$ of count $p$. Thus each
integer label at $-p$ contributes a translate of $D_p$ to
one row. Distinct prefix residues give distinct rows.
Both quantities in L15059, the number of integer labels and
the number of residues, are asymptotic to $H$, so at this
count only $o(H)$ rows can have multiple lifts.

An occupied prefix residue at phase $-p$ gives a row with
no other count if the backward and forward gaps exceed
$n-p,p$ respectively. With $C=(1+\delta)/\sqrt\epsilon$,
the number of such rows with one lift is at least
$(e^{-C^2}-o(1))H$. Indeed on $r+s=c$, $G$ of L15060
is minimized at the ends. Its derivative in $r$ equals
$2e^{-r^2-s^2}(sF(r)-rF(s))$, nonnegative up to the midpoint
since $F(r)=e^{r^2}\operatorname{erfc}(r)$ is decreasing
by shifting the Gaussian integral. Now use $n/\sqrt k\le C+o(1)$
and continuity of $G$ on every convergent subsequence.

## Excluding spurious counts

Take $0<p\le M=\lfloor m/2\rfloor$ and $q=n-p$.
In any row of total $d_p$ a lift at $p,q$ fills the row
and all intermediate counts are impossible. Of these rows
only $o(H)$ lack both counts. Indeed inspect the nearest
$l$ counts on either side of the excluded interval, with
$l$ fixed. Except for $o(H)$ rows they have at most one
lift together. Two lifts at one count were treated above.
Two counts on one side require a gap at most $l$. For two
on opposite sides the first gap from the lower count toward
the higher is at most $l$ or belongs to $[q-p,q-p+2l]$.
Both cases cost $o(H)$ by the continuous marginal limit,
uniformly by passing to subsequences of $(q-p)/\sqrt k$.

With $\rho=1/(1+2\delta)$ the binomial ratios away from
$[p,q]$ are at most $\rho$. One lift supplies at most
$\rho d_p$ points and more distant counts in total supply
at most $2(1+o(1))H d_p\rho^{l+1}/(1-\rho)$. Divide by
$(1-\rho)d_p$ and let $l$ grow. Thus the two true shapes
are the two most frequent, even after the allowed edits,
as soon as we show they differ.

## Reading the two shapes

At a translate $D_u+c$ the histogram folded modulo $2^j$
for $j\le m$ takes value $\binom{n-j}{u-J_j(t)}$ at
$c-3^ut$. Set a binomial coefficient to zero if the lower
index is outside its range. The argument fixes the prefix by parity inversion.
For $u=p$ the maximum modulo eight is at $c$, for $u=q$
at $c+3^q$. The offsets from that maximum to the second
level are $2^i3^{p-1}$ and $2^i3^{q-i}$ respectively for
$i=0,1,2$. They come from prefixes with one odd or one even
step. The odd parts for $i=0,1$ agree modulo four only at
the lower count. The two levels are distinct since $2p<n-2$.

Given $c$ modulo $2^{j-1}$ put $r=\min(p,j-1)$. Add
$3^p-2^r3^{p-r}$ to each candidate lift for the lower count,
$2^r3^q$ for the higher. At the correct choice the inputs
are $-1+(2/3)^r$ and $-2^r$, giving $r$ odd steps then even
ones, or $r$ even steps then odd ones. The incorrect choice
flips the last letter. Hence the correct choice gives the
larger value since $2(p-r)<n-j+1$. For $p=0$ take the known
singleton sets with numerators $0$ and $3^n-2^n$ directly.

Take $a=n-m$, $b=1+\lfloor a/2\rfloor$. Set $p_0=M\bmod b$.
Use $p=p_0,p_0+b,\ldots,M$ in this order, at most
$1+M/b$ sizes. At $j=m$ the two readings for an input with count
$J$ are $\binom a{p-J}$ and $\binom a{p-(m-J)}$. At the first
pair with at least one positive entry, $p$ exceeds the
lesser of $J,m-J$ by at most $b-1$. Each positive entry there uniquely identifies the
lower index by strict increase, giving $J$ as claimed.
