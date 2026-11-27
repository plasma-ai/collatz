---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images
desc: Exact integral Padé images, primitive residue guards and source-bit recursion isolate the remaining same-window H1 supplier.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images

***

The target is L527: no divergent positive shortcut-T orbit has checkpoint
depths tending to infinity along pd times. The route retains one original
positive integer $M$, and uses complete reset tails rather than independent
finite words. Its first unproved link is an actual-source selection theorem
that pays image orientation, odd index, coefficient lift and original prefix
at the same favorable cuts. The target is neither proved nor refuted.

## The argument and its exact open link

The complete prefix is $M_s=(3^{S_s}M+E_s)/2^{T_s}$. Its tail has
$\Phi_2(2/3)=-3^{d_s}M_s$, with coefficients
$(2^{g_j}-1)2^{G_j}$ at the actual reset support. This identity is supplied
by [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444]].
[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 proves cofinal full evaluation rank two from formal nonrationality]], but gives neither spacing nor
shortness at those degrees.

For a window $(D,L,J)$, take the full integer kernel of the high contact
equations with $q_1=\cdots=q_J=0$, and project its actual integral
$(P,Q)$ pairs to $(A,B)=(3^DP(2/3),3^DQ(2/3))$.
[[theory/g1_tower/L3450_integral_pade_image_escape/_index|L3450 gives the exact mod-three minimum and a positive-quadrant construction]] in this image. Formal contact gives
precision $e\geq L$, and a stronger uniform precision may be verified on
an integral image basis.

The original-bank polynomial and its complete sufficient norm are

$$
 W(M)=2^TA+3^dEB+3^{S+d}BM,\quad
 N_s=2^T|A|+3^d(E+3^S)|B|.
$$

If $A$ is a unit modulo three, or $A,B>0$, then $W(M)\ne0$
for positive integers. Hence $M\geq2^{e+T}/N_s$. Complete primitive
division improves this by exactly its odd content, with every lost dyadic bit
deducted. The more flexible guard $v_3(A)<d+v_3(B)$ can survive when
the raw unit class is empty.

**Open supplier.** Obtain cofinal actual windows with unbounded
$2^{e+T}/N_s$, using integral polynomial lifts and a proved nonzero
guard. For the exact character minimum $\lambda_{\rm esc}$ in the norm
$2^{2T}A^2+3^{2d}(E+3^S)^2B^2$, it suffices that
$2^{e+T}/\lambda_{\rm esc}$ is unbounded along selected windows.
The positive construction instead suffices if
$\lambda2^{e-\nu}/(3^d(E+3^S)m)$ is unbounded, where the actual image
index is $2^\nu m$, $m$ odd. These are sufficient suppliers; no
claim that either is strictly weaker than L527 has been reviewed.

The image norm is an actual output norm with actual integral lifts. It does
not furnish a cheap coefficient preimage by itself. A useful comparison is
[[theory/g1_tower/L3451_periodic_reset_image_index/_index|L3451's complete two-block calculation]]: the exact index, unique least lift, primitive content and bank bound all
refer to the same cut. The general step needs such simultaneous accounting.

## Exact finite images

The binary tape uses $d_j=4j+5+b_j$, $g_j=1$, $b_0=0$, with
the determinant-defined bits specified in L3452. The literal burst has deep
depth $15i+3$, followed by $7i$ depth-two runs; the irregular burst
uses $7i+\epsilon_i$ such runs, where
$\epsilon_i=\operatorname{popcount}(i)\bmod2$. All gaps are one.
The nonword control is the positive-coefficient sparse rational series in
[[theory/g1_tower/L3452_nonbank_shortest_dual/_proof|L3452's explicit construction]].

Every row below is reconstructed by L3450's evidence. The precision is the
exact minimum error valuation on the complete image, and the odd index is
exact. The last column encloses
$L-\log_2(|A|+c|B|)$ for the certified Euclidean shortest escaping
vector, with $c=243$ for binary/control and $c=27$ for bursts.
The integer intervals avoid assigning proof weight to rounded logarithms.

| Source | D | L | J | Common precision | Odd index | Escaping row | Margin interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| binary | 80 | 157 | 0 | 164 | 1 | first | (70,71) |
| binary | 160 | 317 | 0 | 328 | 1 | first | (149,150) |
| binary | 160 | 289 | 16 | 299 | 1 | first | (135,136) |
| binary | 320 | 577 | 32 | 591 | 1 | second | (276,277) |
| literal burst | 80 | 153 | 0 | 177 | 1 | first | (62,63) |
| literal burst | 160 | 309 | 0 | 369 | 1 | first | (123,124) |
| irregular burst | 80 | 153 | 0 | 179 | 1 | second | (60,61) |
| irregular burst | 160 | 309 | 0 | 369 | 1 | first | (122,123) |
| nonword control | 80 | 145 | 8 | 152 | 15 | second | (-10,-9) |

The control still has negative margin when its stronger precision 152 is used.
In the eight other cases, index $2^\nu$ and containment in the source
congruence modulo $2^\nu$ prove equality with that whole congruence
lattice. Eight equalities are not a universal odd-unit theorem.

The independently constructed positive pair at binary $(160,317,0)$
has margin in $(148,149)$ using $e=L$, and in $(161,162)$
using its exact error 330. Its integral preimage has 1579-bit maximum
coefficients. The binary degree-320 positive preimage has 5778-bit maximum
coefficients; the literal-burst degree-160 preimage has 140462-bit maximum
coefficients. Their huge coefficients do not affect formal contact. Their
small evaluations do not prove a cheap coefficient lift. The evidence rebuilds
these preimages instead of storing redundant large coordinate dumps.

## The irregular shallow tape is positional H1

Let $N_i=7i+\epsilon_i$, deep depth $D_i=15i+3$, and
$R_i=\sum_{k<i}\epsilon_k$. Direct summation gives the deep support and
toll indices

$$
 a_i=29\binom i2+18i+2R_i,\qquad
 G_i=7\binom i2+i+R_i.
$$

The entire uncompressed block is
$2^{G_i}X^{a_i}\sum_{r=0}^{N_i}(2X^2)^r$.
No coefficient-growth envelope is inferred from its large support gaps.

The anchor score of depth $d$ at exit time $\tau$ is
$B=5d-2\tau$. The clearance at the exit of deep block $i$ is

$$
 Q_i=3D_{i+1}-2(1+3N_i)
     =3i+52-6\epsilon_i\geq3i+46.
$$

For $i\geq1$, the deep-score increment is
$Q_i-5D_i=37-72i-6\epsilon_i<0$. Every intermediate depth-two
anchor score is at most $4-2\tau_i$, where $\tau_i$ is the deep
exit. The next deep score is $Q_i-2\tau_i$, which exceeds this bound.
Thus the next deep score exceeds every intervening shallow score, while
successive deep scores decrease. Their decreasing sequence tends to minus
infinity, so every future score maximum is attained and the positional pd
criterion applies directly to this formal word.

Accordingly the eventual pd anchors are the deep anchors. By
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's positional clearance criterion]], their minimum pd depths tend to infinity with $Q_i$.
The deep-run multiplier is at least $27/16$, each shallow-run multiplier
is $9/8$, and any within-run terminal fall is at most two. Hence the
word's multiplier tends to infinity. This proves a divergent formal H1 tape,
not the existence of a positive integer realizing it forever.

## Odd image factors and complete content

The actual finite source

$$
 \Phi=1+2X^2+4X^6+8X^8+16X^{10}+32X^{14}+O(X^{16})
$$

at $(D,L,J)=(8,15,0)$ has full image Hermite basis
$(1,1611641),(0,7340032)$, so index $7\cdot2^{20}$.
Modulo seven it agrees through order fifteen with

$$
 \frac{1+3X^2+3X^4}{1+X^2+X^4+X^6}.
$$

For a degree-eight Padé pair, cross multiplication has degree at most fourteen,
so the formal congruence is a polynomial identity modulo seven. At
$2/3\equiv3\pmod7$ it forces $A\equiv5B\pmod7$.

All six specified tolls have a single positive integer finite realizer:
depths $(3,2,4,2,2,4,2)$, gaps one, and banks

$$
 1720597,\ 5807015,\ 1633223,\ 16536383,\ 18603431,\
 5232215,\ 52976177.
$$

Each satisfies $M_{j+1}=(3^{d_j}M_j+1)/2^{1+d_{j+1}}$, with every
bank odd. The last transition certifies the last toll coefficient. A shorter
five-transition witness would not certify this whole prefix.

L3451 extends the obstruction to every $r\geq3$: full index
$2^{4r+1}(2^r-1)$, with arbitrary continuation after two complete blocks.
For even $r$ the raw mod-three class is empty; complete bank content nine
repairs the root guard and gives
$M\geq2^{4r+1}/(7\cdot4^r-10\cdot3^r)$. Its unique coefficient
lift has height $2^r$, and even a separate extra charge of $2^r-1$
leaves gain greater than $(4/3)^r/126$. This is a tested complete-block
repair, with no claim that H1 supplies those blocks cofinally.

## Exact source-bit recursion and its limit

For $f\in\mathbb Z_2$, write
$\Gamma_H(f)=\{(A,B):A-fB\equiv0\pmod{2^H}\}$.
Given a basis $v,w$ and the next source bit, compute

$$
 \alpha=(v_A-f_{H+1}v_B)/2^H\pmod2,\qquad
 \beta=(w_A-f_{H+1}w_B)/2^H\pmod2.
$$

They are not both zero: $\Gamma_{H+1}$ has index two in
$\Gamma_H$. Bases for the next kernel are respectively
$(2v,w)$, $(v,2w)$, or $(v+w,v-w)$ for parities
$(1,0),(0,1),(1,1)$. Subsequent exact Gauss reduction retains the
whole lattice. L3450's evidence reproduces the four binary and two irregular
image minima from this recursion, including their prescribed residue minima.

The finite shortest primitive direction changes 186 times through binary
precision 591 and 105 times through irregular precision 369. The control has
two changes and then retains $(-243,1)$ from precision nine through 591.
These are diagnostics, not estimates on all orders.

For a fixed source and fixed norm, $\lambda_1(\Gamma_H(f))$ is
nondecreasing. It stays bounded exactly when $f$ is rational: boundedness
leaves finitely many possible nonzero integer vectors, one of which belongs to
arbitrarily deep nested kernels and hence satisfies $A=fB$. Its $B$
cannot be zero. Conversely a rational dyadic integer has a fixed integral
bank vector. Every transverse integer vector then has a nonzero determinant
divisible by $2^H$, and eventually is longer than that vector. Thus an
eventually stable shortest primitive direction follows from rationality.
Conversely, if a fixed primitive direction $(p,q)$ does not satisfy
$p=fq$, its shortest multiples in $\Gamma_H$ have size proportional
to $2^{H-v_2(p-fq)}$. But a grid of $(N+1)^2>2^H$ integer points
with $0\leq A,B\leq N$, $N=\lceil2^{H/2}\rceil$, contains two
points with the same source residue. Their nonzero difference lies in
$\Gamma_H$ and has fixed weighted norm $O(2^{H/2})$. The proposed
stable direction therefore cannot remain shortest. Eventual stability is
equivalent to rationality.
Qualitative nonstabilization would restate an irrationality target, not prove it
from formal nonrationality of $\Phi$.

## Controls and next test

The three cyclic pairs are $(3,-1)$ for 3x+1, $(9,1)$ for 3x-1,
and $(175,-7)$, primitively $(25,-1)$, for 5x+1. They vanish at
their actual bank polynomials. Their first coordinates fail the corresponding
residue guard. Their rational source images are rank one at sufficiently high
contact. The separate diagnostic remains $\Delta(s)=9(s-7)/4096$.

The live next test is a complete-block or window update for the actual reset
source, combining the source-bit recursion with image index and least-lift
information at the same cut. The two-block family shows how to charge both
costs. The eight source-image equalities show that full congruence access can
occur. Neither supplies the arbitrary-H1 selector or bounds its prefix cost.
One fixed positive integer supplies source coupling, exact divisibility,
ordinary nonzero integrality and the fixed bank line; a formal H1 tape alone
does not supply any of these realizability statements.
