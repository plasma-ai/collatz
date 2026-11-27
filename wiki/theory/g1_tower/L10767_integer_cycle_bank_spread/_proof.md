---
name: theory/g1_tower/L10767_integer_cycle_bank_spread/_proof
desc: |
  Author proof of L10767, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10767_integer_cycle_bank_spread/_proof

***

Replace the cycle by its primitive cycle. Its $t$ banks are distinct
positive integers; the depth, minimum $M$, maximum $RM$, and valuation
floor are unchanged. Write $Q=3^d$ and $N=\sum K_i$.

## Height from the clock separation

For toll $+1$, multiplying the edges gives

$$\varepsilon=N-dt\log_2 3
=\sum_i\log_2\left(1+\frac1{Qm_i}\right)
\le\frac{t}{QM\ln2}.$$

The precise external input, L328, is
$|\log_2 3-p/q|>1/(360q^{143/10})$ for integers $p$ and $q\ge1$.
Apply it at $(p,q)=(N,dt)$, without needing that fraction reduced.
Thus $\varepsilon>1/[360(dt)^{133/10}]$ and

$$M<\frac{360d^{133/10}t^{143/10}}{Q\ln2}
 <\frac{720d^{14}t^{15}}Q,\qquad Q<720d^{14}t^{15}. \tag{1}$$

The last inequality uses $M\ge1$. L328 consumes Rhin's published
Proposition through its own normalization; no new proof or verification
of that published premise is claimed here.

## Integer prefix injection

A prescribed $r$-letter word $w$ can start only in the residue class

$$m\equiv-\sigma Q^{-r}S_w\pmod{2^{\sum w}}. \tag{2}$$

This follows by composing the first $r$ edges, since $Q$ is odd. If
the modulus is at least $RM$, at most one integer in $[M,RM]$ occupies
that class: the interval length is $(R-1)M<RM$. Consequently the number
of distinct banks is at most the number of their possible $r$-prefixes.
This is a statement about one integer cycle. Rational periodic points,
word densities, or different starting sources cannot supply this injection.

## The first spread bound

If $R\ge Q$ the first bound is immediate. Otherwise put

$$H=\lfloor\log_2(Q/R)\rfloor+1,\quad
U=\lfloor\log_2((Q+1)R)\rfloor,\quad J=U-H+1.$$

Every letter is in $[H,U]$, because
$Q/R<2^{K_i}\le(Q+1)R$. With
$r=\lceil\ln(RM)/(H\ln2)\rceil$, all prefix moduli are at least
$RM$, so

$$t\le J^r\le J(RM)^{\ln J/(H\ln2)}.$$

For $J\ge2$ set $a=H\ln2/\ln J$. Raising the bound to $a$ and
using (1), together with $2^H\le2Q/R$, gives

$$t^{a-15}<1440d^{14}. \tag{3}$$

For every integer $d\ge2048$,

$$3^d>720\cdot1440^{15}d^{224}. \tag{4}$$

At $d=2048$, its left side exceeds $2^{3072}$ and its right side is
less than $2^{2639}$. The ratio $3^d/d^{224}$ increases thereafter,
since $(1+1/d)^{224}\le(1-224/d)^{-1}\le64/57<3$.
If $a\ge16$, (3) gives $t<1440d^{14}$, contradicting (1) and (4).
Thus $a<16$. Since $J\le U<4d$,

$$Q/R<2^H=J^a<J^{16}<(4d)^{16}.$$

If $J=1$, prefix counting gives $t\le1$, also contradicting (1) and
(4). This establishes $R>Q/(4d)^{16}$.

## Counting by the whole prefix clock

Any $r$ successive edges have total clock satisfying

$$2^{\sum K}=Q^r\frac{m_i}{m_{i+r}}
 \prod_{j=i}^{i+r-1}\left(1+\frac1{Qm_j}\right)>Q^r/R. \tag{5}$$

Set $J=\lfloor\log_2((Q+1)R)\rfloor$ and
$r=\lceil\ln(R^2M)/\ln Q\rceil$. All letters belong to
$\{1,\ldots,J\}$ and every prefix modulus is at least $RM$.
Thus $t\le J^r$. For $J\ge2$ let $a=\ln Q/\ln J$; (1) yields

$$t^a\le QR^2M<720R^2d^{14}t^{15},\qquad
t^{a-15}<720R^2d^{14}. \tag{6}$$

For the possible zero-length prefix, $R=M=1$ and $t=1$ already follows;
this is impossible at these depths by (1). Thus (5) is used only with
$r\ge1$. The case $J=1$ likewise forces $t\le1$.

Suppose $W=\ln R\le d^2/(720\ln d)$. For $d\ge2048$,
$\ln d\le d/256$, $\ln720<7$, and $\ln Q>d$. The first inequality
follows from $\ln2048<8$ and monotonicity of $\ln x/x$ for $x>e$;
the elementary bound $e>8/3$ suffices for both numerical logarithm
anchors. Equation (1) then gives

$$\ln t>\frac{d-14\ln d-7}{15}>d/30,$$

because $14\ln d+7\le119d/2048<d/2$. Moreover

$$J<\frac{2d+W}{\ln2}<4d+2d^2<4d^2,\quad
\ln J<3\ln d,\quad a-15>\frac{d}{6\ln d}.$$

The last step uses $d/\ln d\ge256>90$. Taking logarithms in (6)
forces

$$\frac{d^2}{180\ln d}<7+14\ln d+2W
 \le7+14\ln d+\frac{d^2}{360\ln d}.$$

This is impossible, since
$d^2/(360\ln d)\ge32d/45>119d/2048\ge7+14\ln d$.
Therefore $\ln R>d^2/(720\ln d)$.

## Negative-three and natural-five controls

For toll $-1$, put $\eta=dt\log_2 3-N$. The product identity gives

$$0<\eta\le\frac{t}{(Q-1)M\ln2},\qquad
M<1440d^{14}t^{15}/Q,\qquad Q<1440d^{14}t^{15}. \tag{7}$$

If $R\ge(Q-1)/2$, then $R\ge Q/3$ and the first control bound
follows. Otherwise set $H=\lfloor\log_2((Q-1)/R)\rfloor\ge1$,
$U=\lfloor\log_2(QR)\rfloor$, and $J=U-H+1\le4d$.
The edge bounds give
$Q/(3R)<2^H\le(Q-1)/R$ and the same prefix count now gives
$t^{H\ln2/\ln J-15}<1440d^{14}$. The comparison needed is
$3^d>1440^{16}d^{224}$; at $d=2048$ its right side is less than
$2^{2640}$ and the same monotonicity applies. Thus
$R>Q/[3(4d)^{16}]$.

For the stronger bound replace $Q^r/R$ in (5) by $(Q-1)^r/R$, with
a weak inequality sufficient for (2). Take
$J=\lfloor\log_2(QR)\rfloor$ and
$r=\lceil\ln(R^2M)/\ln(Q-1)\rceil$. From (7) one gets

$$t^{a-15}<1440R^2d^{14},\qquad a=\ln(Q-1)/\ln J.$$

Assuming $\ln R\le d^2/(1440\ln d)$ gives $\ln t>d/30$,
$\ln J<3\ln d$ and $a-15>d/(12\ln d)$, using
$\ln(Q-1)>d/2$. The resulting contradiction is

$$\frac{d^2}{360\ln d}<8+14\ln d+\frac{d^2}{720\ln d},$$

since $8+14\ln d\le120d/2048$ and
$d^2/(720\ln d)\ge16d/45$.

The exact prefix injection and product identities also hold for $Q=5^d$.
No numerical measure for $\log_2 5$ is used here, so no explicit five-map
depth threshold is asserted. The three-map bounds allow cycles with very
large spread and prove neither existence nor nonexistence at unbounded depth.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
