---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/arithmetic_boundary
desc: "Exact unpaid-region balance, original-source interfaces and pole-clock repairs retain an open signed arithmetic supplier."
tags: []
sources: []
created: 2026-10-29T01:50:00Z
updated: 2026-10-29T01:50:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/arithmetic_boundary

The target remains L529. The
[[theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence/_index|fixed-cut consumer]]
uses the full current $d(O-E)-aX$. The
[[theory/models_computation/pair_trace/L10709_least_finite_center_ties/_index|least-center reduction]]
leaves finitely many hypothetical divergent ties outside every finite window
bank. It does not prove that the tie set is a singleton, nor exclude a
corrector depending on its members' histories or relations.

## Exact bank balance

Fix a depth cap $K$. At each surviving source choose the least
$k\le K$ with $\phi_k(x_n)>y_n=\lambda_nz-x_n$, if it exists. Give that
paid source the weight

$$
Q_n^4=\frac{2^k\lambda_n}{\phi_k(x_n)-y_n},
$$

and give an unpaid source its original $w_n=\lambda_n^{1/4}$. Let $\Psi_n$
be the sum. This is a particular joint source/window construction; it is not
a representation of all possible arithmetic correctors.

At a fixed cut, a paid source cannot become unpaid before exit. At an odd
input, both the gap numerator $\phi_k-y$ and $\lambda$ multiply by $3/2$;
the least depth and $Q^4$ are unchanged. At an even input with least depth
$k>0$, the relation $\phi_k(x)=2\phi_{k-1}(x/2)$ and $y'=y/2$ makes the
least depth drop to $k-1$, with $Q'^4=Q^4/2$. If the least depth is zero,
then $Q'^4=\lambda/(2-y)<\lambda/(1-y)=Q^4$ on the surviving paid strip.
These signs include changes of least activating depth.

Partition the surviving transitions into unpaid-to-unpaid ($UU$),
unpaid-to-paid ($UP$) and paid-to-paid ($PP$), assigning each its new minus
old weight. Subtract old weights on exits, and add new weights on entries.
Their sum is exactly $\Psi_{n+1}-\Psi_n$. At a fixed cut there are no
entries and $PP\le0$; activation deposits and unpaid growth still require
payment. On a permanently unpaid population,

$$
d(O_n-E_n)=UU_n+(1-\kappa)A_n.                               \tag{1}
$$

The discounted consumer cannot be replaced by discounted $UU$ alone without
a separate argument. At a moving cut, paid-to-unpaid transitions can occur;
they must also be retained. Moreover
$\Delta g=\Delta\rho-\Delta z$ includes the query debit.

## Complete original sources and terminal queries

For a positive odd original source $p$, let $j=(3p+1)/2$. The exact interface is

$$
\lambda_H(p)=\tfrac32\lambda_{H-1}(j),\qquad
\theta_H(p)=\tfrac23\theta_{H-1}(j).                         \tag{2}
$$

Thus an original cutoff $z$ at time $H$ corresponds to canonical cutoff
$3z/2$ at time $H-1$. Every weight has the factor $(3/2)^{1/4}$.
Slacks and least activating depths agree, while bank fourth powers acquire
the factor $3/2$. Summing canonical sources at the unshifted cutoff and time
does not give this original-source comparison.

The complete positive odd terminal masks are:

| Original query | $H=22$ | $H=55$ |
| --- | --- | --- |
| $\theta_H(27)$ | $\{1,27\}$ | $\{27\}$ |
| $\theta_H(31)$ | $\{1,27,31\}$ | $\{27,31\}$ |

For the fixed interval $I_{16}=\{17,\ldots,32\}$ each original $p$ has its
own shift $t=v_2(p)+1$, canonical output $j=T^t(p)$ and multiplier
$\lambda_t(p)$. In particular
$\theta_H(p)=\theta_{H-t}(j)/\lambda_t(p)$. At each of
$H=22,55,400,2000$, its terminal masks are $\{27\}$ for query 27 and
$\{27,31\}$ for query 31. The longer tests verify all sixteen original
interfaces; they are not complete enumerations at a large canonical cut.

The moving canonical query at source 2 has terminal mask $\{2,41\}$ at
$H=22$, with

$$
A_{22}=\Psi_{22}
=\left(\frac{3^{11}}{2^{22}}\right)^{1/4}
+\left(\frac{3^{16}}{2^{22}}\right)^{1/4}>2.                  \tag{3}
$$

Here the cap is zero. The second term, $81\,2^{-11/2}$, is the entering
weight. A maximum through time $H$ must include the terminal value at $H$;
a summary over pre-transition values omits this contribution.

## Local features and their arithmetic repair

[[theory/models_computation/pair_trace/L10711_local_slack_feature_obstruction/_index|L10711 refutes the following precise finite-feature extension]]:
a finite positive homogeneous potential of
$v_2(x+1)$, $x\bmod3^R$, and exact slack, with fixed $R$, cannot decrease on
all positive-source unpaid transitions. The same source
$m=2^{3L+3}3^R-5$ at cut $m+5$ repeats all these features across a $110$
block while its coefficient gains $9/8$. Any fixed window-depth cap stays
unpaid if enough such blocks are supplied. Source-dependent constants do not
remove that gain cycle. This says nothing against a true-boundary-only
construction or one using growing arithmetic data.

The natural repair retains the positive pole $s=p/q=C/(P-Q)$ of an
expanding literal word, whose affine map is $(Px+C)/Q$ with
$P=3^u>Q=2^\ell$. The denominator $q$ is prime to 2 and 3. At an actual copy,

$$
qT^\ell(x)+p=(P/Q)(qx+p).
$$

The ordinary positive integer $qx+p$ has finite valuations
$D=v_2(qx+p)$ and $V=v_3(qx+p)$. A copy changes them to
$D-\ell,V+u$ and preserves $U=(qx+p)/(2^D3^V)$.
Consequently $r$ consecutive copies require $\ell r\le D$ at their
actual starting source. The potential with fourth power
$\lambda(P/Q)^{D/\ell}$ is constant on each copy and dominates $\lambda$.
Its reset when the active word changes is the unpaid term.

For example the actual orbit of 27 switches $110$ to $101$ at state 121,
changing $v_2(x+5)=1$ to $v_2(x+7)=7$. The reset is unbounded even with
the old ternary valuation fixed. For $d=18k+1$, $k\ge1$, $3\nmid k$, put

$$
x=2^d-7,\qquad j=(8x-5)/9.
$$

The positive integer $j$ follows $110$ to $x$, which begins $101$.
At $x$ the old and new dyadic depths are $1,d$, while the ternary depths
are $3,0$. Indeed $2^{18}=1+27\cdot9709$, and the binomial expansion
gives $v_3((2^{18})^k-1)=3$. Thus the old ternary reserve alone cannot pay
all switches; source height and unit-dependent payments remain possible.

For a concatenation of words, let $\Delta_i$ be new minus old dyadic pole
depth at a switch. The full ledger is

$$
H=D_{\rm initial}+\sum_i\Delta_i-D_{\rm terminal}.            \tag{4}
$$

The three required pairs give the following exact finite tests for sixteen
alternating blocks. Each row uses its own fixed positive source throughout.

| Pair | $H$ | Initial depth | Sum of resets | Terminal depth |
| --- | ---: | ---: | ---: | ---: |
| $110/101$ | 48 | 4 | 45 | 1 |
| $1101110/1110110$ | 112 | 9 | 103 | 0 |
| $11110111000/11110110100$ | 176 | 18 | 158 | 0 |

Keeping the remaining integer factor $U$ repairs every switch identity but
does not supply an upper bound. For common multiplier $A=P/Q$, after $b$
blocks the corresponding real identity is

$$
\frac{x_H+s_{\rm last}}{m+s_{\rm first}}
=A^b\prod_{\rm switches}\frac{x+s_{\rm new}}{x+s_{\rm old}}. \tag{5}
$$

Under a hypothetical divergent source, L6000 makes the logarithm of the
product absolutely summable for a fixed finite pole set: each summand is
bounded by a constant times $1/x$. The unbounded terminal height on the
left remains. Deleting it would turn an identity into an unjustified payment.

Even the seven poles $1,251/115,287/115,5,7,17,2491/139$ do not suffice
as local features. The ordinary source 41218283 follows $110101$ to
52166891 with gain $81/64$. All seven dyadic pole depths are unchanged,
as is the residue 56 modulo 81. The depths in the listed order are
$(2,2,4,4,1,2,2)$. At cut $m+101/17$, the exact slack is $101/17$ at both
endpoints. This is a concrete finite-feature failure, not a ban on a
growing pole family.

## Growing repetitions and the remaining supplier

[[theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/_index|L10710 supplies a source-priced growing-word repair]].
In $Qx_{i+1}=Px_i+C_i$, put $S=C_{\max}/(P-Q)$. A length-$s$ word
repeated $r$ times at position $k$ satisfies

$$
Q^{k+rs}\le P^{k+s}(m+S).                                   \tag{6}
$$

Because $Q^3>P^2$ in all three native pairs, (6) excludes their Thue–Morse
switching tapes and their complements, including such a tail after a finite
history. Arbitrary switching remains open. A rational approximant to the
Thue product gives the same primitive source form and payment; it does not
provide an independent universal estimate.

The first near-repetition test explains a limitation. If two length-$s$
words first differ at position $j$ and
$\nu=v_2(C_1-C_0)<\ell$, their total carries differ with valuation
$\nu+\ell j$. For the primitive pole $a/b$ of the first word, the actual
source obeys

$$
v_2(bm+a)=\ell(s+j)+\nu.
$$

One early mismatch can therefore lose almost half the two-copy precision.
A small Hamming distance does not by itself pay that loss.

A next precise arithmetic input is a useful signed carry relation. Let an
integer polynomial $f(X)=\sum_{j=0}^h a_jX^j$ annihilate the actual carries
on $B-h$ consecutive shifts. Then the ordinary integers
$V_k=\sum a_jx_{k+j}$ satisfy $QV_{k+1}=PV_k$, so
$Q^{B-h}\mid V_0$. To obtain a contradiction one still needs

$$
\text{[GAP 2]}\qquad V_0\ne0,\qquad |V_0|<Q^{B-h}.          \tag{7}
$$

For example $(m+S)\sum|a_j|(P/Q)^j<Q^{B-h}$ is a sufficient full-source
height bound; a bound on the actual signed sum may improve it. Neither a
kernel dimension nor a product of several row heights guarantees a useful
individual row. A theorem supplying (7) for arbitrary source histories,
and the variable-product analogue required for L529, is unproved here.

## Controls and standing

For $3x-1$, the cycle through 5 has shifted pole form $x-5=0$, so the
positive finite valuation argument fails exactly where it must. The cycle
has homogeneous multiplier $9/8$. The $5x+1$ fair factor exceeds one,
since its two branch factors have geometric mean $(5/4)^{1/8}>1$.
No divergent quinary orbit is assumed. Finite changing realizers in (4)
test interfaces, never an infinite ordinary orbit.

All conclusions here are author-recorded. The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/_index|exact finite evidence]]
retains source shifts, terminal masks, bank signs and switch prices.
No arbitrary native block exclusion, universal fixed-cut bound, or implication
to an additional recognized external open problem is established.
