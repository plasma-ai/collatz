---
name: theory/models_computation/L5825_cycle_shadow_capture/_proof
desc: "Exact shadow transfer, symbolic guards, and original-threshold comparisons for four uniform productions."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:23:43Z
---

# theory/models_computation/L5825_cycle_shadow_capture/_proof

***

Use the S,P,U,V conventions of
[[theory/models_computation/L5824_negative_reserve_minima/_proof|the negative reserve proof]],
including left-to-right word order. Forward counts give multiplier $3^a/2^b$;
inverse counts give $2^b/3^a$.

## Transfer

For q=4 mod8 the actual packet is

$$S^{2j}(q8^r-3)=q9^j8^{r-j}-3,\qquad0\leq j\leq r.$$

The intermediate branches are ou. After f the discrepancy from the -3
shadow has ternary valuation $2r+v_3(q)+a_f$. Transfer through G is valid
because its division count is at most that valuation. The actual head y obeys

$$y+3=q9^r3^{a_f-a_G}2^{b_G-b_f},\qquad v_3(y+3)=K.$$

Whenever 9 divides y+3, UV is a legal actual inverse pair and
$UV(y)+3=8(y+3)/9$. Thus $k=\lfloor K/2\rfloor=r+d$ repetitions give

$$\frac{m+3}{n+3}=2^{b_G-b_f+3d}3^{a_f-a_G-2d},\qquad
S^{|G|+2k}(m)=S^{2r+|f|}(n).$$

All states are nonnegative integers, and a ratio below one gives m<n.
A head at -4 can first be followed by V, provided one more reserve trit
is available. There is no formal cancellation masquerading as a strict descent.

## Full -1 reset transfer for comparison

The comparison with a full -1 reset uses another exact transfer identity.
For any original n>0, let F be an actual forward prefix and pi=F(0)
its formal dyadic shadow. Put beta=v3(n), and write c_F=b_F-a_F and
c_G=b_G-a_G. If a guarded head G at pi ends at -1 and
a_G<=a_F+beta, then K=a_F+beta-a_G further V letters are legal at the
actual head, and their endpoint satisfies

$$m+1=n(2/3)^\beta 2^{c_G-c_F}.$$

Indeed the forward discrepancy is $3^{a_F}n/2^{b_F}$, of exact ternary
valuation a_F+beta. Guard transfer makes the actual head plus one equal
to $2^{b_G-b_F}3^{a_F-a_G}n$, with valuation K. Applying V^K multiplies
this shifted value by $(2/3)^K$, proving the formula. The condition
$2^{c_G-c_F}(2/3)^\beta\leq1$ suffices for m<n, with no asymptotic size
threshold. The fixed word's forward guards and beta must still hold at
the actual original; the formula does not assert existence of such a head.

For the packet reference -3, the corresponding general -1 transfer is as
follows. Keep the actual post-packet prefix f, suppose G(f(-3))=-1, and
put beta=v3(q), D=(b_G-a_G)-(b_f-a_f). If
K=2r+beta+a_f-a_G>=0, then

$$m=V^K G(f(x)),\qquad m+1=(q/3^\beta)2^{2r+\beta+D},\qquad
S^{K+|G|}(m)=S^{2r+|f|}(n).$$

This follows by the same discrepancy calculation with x+3=q*9^r.
Capture is exactly the inequality
$(q/3^\beta)2^{2r+\beta+D}<q8^r-2$; the sufficient condition r>D+1
follows from the shifted ratio $(2/3)^\beta2^{D-r}\leq1/4$.
For fixed f,G its binary guards describe cylinders, so this is a uniform
production on the matching exponent classes. It does not cover their
complement. The special head in
[[theory/models_computation/L5820_packet_shadow_reset/_proof|the packet shadow reset]]
is one instance. The following cycle heads are separate productions.

## Two short guarded cylinders

### First cycle head

For x=441 mod1024, let f=opoupp and G=VPPVU. Direct affine composition gives

$$f(x)=\frac{27x-643}{1024},\quad G(y)=\frac{256y+100}{27},\quad Gf(x)=\frac{x-9}{4}.$$

At x=441+1024t, the successive forward values are

```text
662+1536t, 165+384t, 248+576t, 186+432t, 46+108t, 11+27t;
```

and the inverse values are

```text
7+18t, 30+72t, 122+288t, 81+192t, 108+256t.
```

Their residues verify every guard. The counts are (a_f,b_f,a_G,b_G)=(3,10,3,8),
and the shadow returns to -3. For q=60,r=4 mod32, the cylinder condition
holds; K=2r+1, and the tail (UV)^r yields $m=15\,8^r-3$.

### Second cycle head

For x=105 mod256, take f=opooop and G=UVVP. Then

$$f(x)=\frac{81x-57}{256},\quad G(y)=\frac{64y-6}{27},\quad Gf(x)=\frac{3x-3}{4}.$$

At x=105+256t the forward states are

```text
158+384t, 39+96t, 59+144t, 89+216t, 134+324t, 33+81t;
```

and the inverse states are

```text
44+108t, 29+72t, 19+48t, 78+192t.
```

The counts are (4,8,3,6), and the head again returns the shadow to -3.
For q=12,r=1 mod8, K=2r+2 and the tail (UV)^(r+1) gives
$m=8^{r+1}-3$. The two shifted ratios are respectively 1/4 and 2/3.
The residue progressions follow from $v_2(9^k-1)=3+v_2(k)$.

## A third cylinder

At x=9+4096t, f=opooupop gives the actual successive values

```text
14+6144t, 3+1536t, 5+2304t, 8+3456t,
6+2592t, 1+648t, 2+972t, 243t.
```

Thus $f(x)=243(x-9)/4096$. The head U^5 is legal at 243t and gives
$1024t=(x-9)/4$. The formal shadow is -729/1024 and returns to -3.
For q=12,r=0 mod128,r>=128, the cylinder holds and the tail (UV)^r
gives $m=3\,8^r-3$, again at shifted ratio 1/4.

## A delayed packet with one unchanged original

Fix q=199740 and r=4 mod288. Then q=60 mod1024 and q*8^r=210 mod243.
Writing R=q*8^r, put $A=(64R-237)/81$. It is a positive integer. The four
forward states along oouu are

$$\frac{32R-105}{27},\quad\frac{16R-48}{9},\quad
\frac{4R-12}{3},\quad R-3.$$

The congruence R=210 mod243 and its binary divisibility verify the branches.
Also $v_2(A+1)=2$, $v_3(A)=0$, and $v_2(A+3)=1$.
After the packet, the first cylinder above applies because q=60 mod1024
and r=4 mod32. Its endpoint is $m=R/4-3$ and

$$A-m=\frac{175R+24}{324}>0.$$

The original is A throughout; q is fixed rather than selected after observing
an unresolved input. This handles arbitrarily long delayed packets within
the stated progression, without claiming coverage of all delayed stems.

## Literal coefficients and controls

The identity UV(6)=5 identifies section values 20 and 17 for the plus map.
Their complete native 3x-1 trajectories instead have cycle minima 5 and 17;
their native 5x+1 trajectories have minima 13 and 17. The evidence finishes
those trajectories before assigning the labels. The generic shadow argument
does not merge these native basins; the productive identity uses the literal
plus-map coefficients and section.
