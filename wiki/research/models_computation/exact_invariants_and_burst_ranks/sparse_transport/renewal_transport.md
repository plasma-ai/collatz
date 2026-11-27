---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport
title: "Renewal forests with original positive weights"
desc: "Exact short-chain transport, primitive grouping loss, a renewal diagonal and the unresolved least-source and complement estimates."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# Renewal forests with original positive weights

***

The target remains convergence of every positive integer. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|fixed-progression reduction]]
supplies a full-source comparison, but its positive boundary occupation is
unestimated. The construction here keeps the same positive original
$n$, rank $R=n+1$, companion $m=(3n+11)/4$ and weight $\alpha_n=4/R^2$.
All results have author standing. No full-target proof or extinction
assertion is included.

## Complete short chains and the failed grouping supplier

[[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_index|L5198 constructs actual unpaid chains]]
on the fixed $p=q=1,K=4$ original progression. At literal clock 86,
quotient clock 23, they have

$$ x_0=9\cdot8^rt-5,\qquad r\ge2,\quad t\equiv7\pmod8. $$

The ternary condition on $t$ is retained in L5198. The exact word
$(OOE)^{r-1}OOEE$ ends at canonical rank $F_r=3\cdot9^rt-1>R$.
The whole original prefix and completed chain are unpaid, including the
changed last even tail. With $h=r-1$ and $V=18\cdot8^ht-1$,

$$ 9^hV+(9^h-8^h)=8^h(2\cdot9^rt-1). $$

Combining all bounded-gap offsets costs the factor $C_h=9^h-8^h$.
Compatible primitive choices have $\log t=o(r)$ and
$\log C_h/\log R\to\log9/\log8>1$. Thus a subpower bound for this
displayed grouping is false even after full gcd cancellation. The initial
odd count $2r$ is below $\log_2R\sim3r$, so this asymptotic family does
not refute a grouping supplier restricted to windows with odd excess.
The actual 4186-bit two-block witness tests that restriction: its primitive
grouped form product lies between $2^{95}$ and $2^{97}$, although the
ungrouped product is below $2^{-5221}$. This finite failure does not rule
out an arbitrary prefactor in an asymptotic bound.

The exit weight cannot be restarted either:
$\alpha_n/a(\pi(y_r))>(81/4)(81/64)^r$. A positive pushforward bounded
by a uniform multiple of the fresh natural weight is false. These failures
leave the original-source transport intact and require carrying its
positive mass into the next phase.

## Exact renewal and its remaining diagonal

After the exit, two literal letters reach the next chain precisely when

$$ 9^rt+1=8^{s+1}w,\qquad s\ge2,\quad w\equiv5\pmod8. $$

Its parameter is $t'=3w\equiv7\pmod8$, with $v_3(t')=1$.
Compatible sources can have both $s>r$ and $t'>t$; the exact $r=32,s=33$
source is retained in the evidence. Componentwise decrease is false.
For $t=3u$, define

$$ D=\{8^ru:r\ge2,\ u>0,\ u\equiv5\pmod8,\ 3\nmid u\},\qquad
F_A(8^ru)=\frac{3^{2r+1}u+1}{8}. $$

[[theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal/_index|L5199 proves the two-sided decoding and complete source sum]].
The image is exactly $E_A=\{y>0:v_3(8y-1)\text{ odd and }\ge5\}$.
The initial entry has even $v_3(8z-1)$ and cannot have a predecessor.
Ternary and binary valuations also decode every internal quotient state,
so complete stopped paths from distinct originals are disjoint, at equal
or unequal times. With $\tau_n$ their possibly infinite lengths,

$$ \|U_N\|_2^2=\sum_n\alpha_n^2\min(N,\tau_n),\qquad
\lim_N\frac{\|U_N\|_2^2}{N}
=\sum_{\tau_n=\infty}\alpha_n^2. $$

Every finite reserve word $w=(r_0,\ldots,r_k)$ has one complete source
progression $n_w+\Delta_w\ell$, $\ell\ge0$, where

$$ \Delta_w=3\cdot2^{89+3\sum r_i+3k},\qquad0<n_w<\Delta_w. $$

All $r_i\ge9$ make the entire word unpaid. This disproves a uniform
bound on the number of unpaid renewals, while leaving source-dependent
time bounds and extinction open. Write $R_w=n_w+1$. For $p=1,2$,

$$ S_k^{(p)}=4^p\sum_w\sum_{\ell\ge0}(R_w+\Delta_w\ell)^{-2p},
\qquad H_k^{(p)}=4^p\sum_wR_w^{-2p}. $$

L5199 gives explicit constants with
$0\le S_k^{(p)}-H_k^{(p)}\le C_ps_p\theta_p^k$,
$\theta_1=1/258048$, $\theta_2=1/68702699520$.
Even the sum over all $k$ weighted by $r_k+1$ is finite for the nonleast
terms. Thus every positive lift beyond the least source is controlled,
uniformly over changing words. The exact residual is

$$ \lim_N\frac{\|U_N\|_2^2}{N}=\lim_kH_k^{(2)}. $$

**Open:** prove this limit is zero. A fixed original that keeps renewing
eventually becomes the least representative of every later progression.
At most one child of each word retains the same least representative;
bounding such paths is unresolved. The nested progressions
$5+2^k\ell$ show why a geometrically small nonleast tail alone cannot
eliminate a persistent least atom.

## The full norm comparison retains three positive terms

Set $b=L^{23}a_P$. Split $b=b_F+b_{\rm rest}$ by the original sources:
$b_F$ comes from the family above, and $b_{\rm rest}$ contains every
other original. It may put mass on the same physical states. For every
finite $\tau_n$ let $e_n$ be the actual quotient state after the stopped
phase, and put $c_{\rm exit}=\sum_{\tau_n<\infty}\alpha_n\delta_{e_n}$.
Then $\|c_{\rm exit}\|_1\le\|b_F\|_1$, and exact time splitting gives

$$ \|w_N(b)\|_2\le\|w_N(b_{\rm rest})\|_2
 +\Bigl(\sum_n\alpha_n^2\min(N,\tau_n)\Bigr)^{1/2}
 +\|w_N(c_{\rm exit})\|_2. $$

Indeed, the actual exit vector is
$\sum_{\tau_n<N}\alpha_nw_{N-\tau_n}(\delta_{e_n})$, which is
coordinatewise at most $w_N(c_{\rm exit})$. This inequality keeps all
exit mergers and their different arrival times; it assumes no finite
expected phase length. For this broad source P all three terms require bounds. [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 reapplies the source comparison to the fixed reserve-nine progression P*]], on which every source enters the grammar and the separate other-original term is absent. The least-source estimate controls only the middle term, and is not asserted equivalent to the whole convergence problem.

Automatic original payment on guard failure is false. Write
$9^rt+1=2^dw$, $w$ odd. After the connector the state is
$x'=27\cdot2^{d-3}w-5$. For $d\ge4$ it is odd, is canonically represented,
and has rank

$$ x'+1=\frac{27\cdot9^rt-5}{8}=\frac98F_r+\frac12. $$

The cases $r=32$ and
$(d,w\bmod8)=(4,5),(5,5),(7,5),(8,5),(9,1),(9,3),(9,7),(12,1)$
all have complete positive originals that are unpaid at guard failure.
Their later finite payment times prove no uniform complementary estimate.
The $d=3$ case may require additional even normalization and is also retained
in the unresolved complement.

## A complementary return with a distinct image code

One concrete extension can be tested before seeking a whole complement
bound. If $9^rt+1=16w$ and $w\equiv13\pmod{16}$, then $x'=54w-5$.
The literal word $OEOOE$ sends it to

$$ x''=\frac{729w-53}{16}=\frac{27x'+29}{32},\qquad
\frac{x''+5}{27}=\frac{27\cdot9^rt+43}{256}. $$

For a later phase $t=3u$, this gives

$$ F_B(8^ru)=\frac{3^{2r+4}u+43}{256} $$

on the subset $D_B\subset D$ where the displayed numerator is divisible
by 256. Its image is exactly
$E_B=\{y>0:v_3(256y-43)\text{ even and }\ge8\}$.
To recover the predecessor, set $d=v_3(256y-43)$,
$r=(d-4)/2$, $u=(256y-43)/3^d$ and $z=8^ru$.
Here $u\equiv5\pmod8$, $3\nmid u$, and direct substitution verifies
the formula. Conversely the valuation of a forward image is exactly
$2r+4$. Divisibility by 256 is equivalent to
$3^{2r+1}u+1=16w$, $w\equiv13\pmod{16}$, so it enforces the literal
word rather than merely an affine rational identity.

The images are disjoint: $E_A$ is $2\bmod3$ and $E_B$ is $1\bmod3$.
For $z\in D_B$, $v_2(F_A(z))=1$, so that direct endpoint lies outside
$D$. The map taking $A$ when $F_A(z)\in D$, and taking $B$ on $D_B$
when $F_B(z)\in D$, is therefore deterministic and injective on its
domain. An original $B$ entry has
$v_3(256y-43)=2r_0+3$ odd, hence has no predecessor of either type;
the original $A$ entry also retains its distinct marker. This gives disjoint section paths. [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 extends the valuation decoding to both internal states of each added word]], proving disjoint complete stopped Q paths for mixed A/B returns.

The first test reconstructs a full 293-bit original with $r_0=32$ and
next reserve 33. It retains the prescribed companion, reaches the new
section at original literal clock 190, and remains above the original
rank throughout. The inverse is also checked on all admissible units
below 4000 for reserves 2 through 15 and all images below 250000.
The exact source and parameter are retained with the evidence.

The mixed extension has exact complete source progressions and summable nonleast lifts, as L8060 proves. The factor 27/32 contracts only the current complement state; the full 293-bit example is still unpaid relative to R. Least-source extinction and the full positive exit occupation remain separate open inputs. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The arithmetic continuation constructs restricted occupation suppliers and retains every unpaid exit]].

## Integrality, controls and evidence

The coefficients $9,8,5,27,43$ and all source congruences come from
literal positive $3x+1$ paths. No density or independent word replaces
one original. The native $3x-1$ cycles through 5 and 17, and $5x+1$
cycles through 13 and 17, retain quadratic occupation for positive
sources. Even the injective renewal forest retains linear energy on an
infinite ray. Local injectivity alone cannot be a universal contraction.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/_index|renewal evidence]]
reconstructs every finite witness and the whole-class prefix certificate.
The infinite families and all-tail bounds use the written proofs of
L5198 and L5199. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/occupation_suppliers|supplier scope analysis]]
records the distinct missing inputs for power descent, inverse trees and
two-place series. None is a substitute for the positive residual estimate.
