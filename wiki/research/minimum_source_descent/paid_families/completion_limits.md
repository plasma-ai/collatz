---
name: research/minimum_source_descent/paid_families/completion_limits
desc: "Fixed gain donors, a near-periodic gain counterexample, reciprocal bounds and the precise missing completion input."
tags: []
sources: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# research/minimum_source_descent/paid_families/completion_limits

***

These arguments concern the same positive ordinary shortcut-Collatz
source throughout. The target's global minimum is never replaced by a
minimum within a symbolic chart. All consequences have author standing.

## The gain decoder uses a fixed finite pool

Let A=110, B=101 and let the actual source begin A^D B. In z=x+5,
A sends z to9z/8 and B sends z to9z/8+1/4. The B input has z=6
modulo8, so

```text
v=v2(n+5)=3D+1,  (n+5)/2^v=3 modulo4.
```

Each b_m=(n+5)/2^m-1, 1<=m<=v, is positive integral and begins
with exactly v-m odd steps. For a hypothetical minimum D>=3.
After the first fractional step of the formal -5 path, its denominator
at source time t is2^e, e=t-v: a wrong even branch introduces the first
factor2 and every subsequent branch increases its exponent.

Suppose an e-bit, j-odd tail U sends -1 to that formal endpoint.
Prepending O_t-j odd letters gives m=v+j-O_t and price2^-m.
Consequently such a gain is exactly a meeting

```text
T^(t-m)(b_m)=T^t(n),  O_(t-m)(b_m)=O_t(n),
```

with original price2^-m. The common future transfers divergence.
Equal odd counts and the specified length difference make the meeting
an affine identity on its cylinder. Testing later targets reuses this
same finite donor pool; it does not supply independent initial sources.

## A proposed near-periodic never-gain condition is false

The source prefix

```text
A^3 B^2 (B A^6)^3 (B A^4)^5
```

has153 bits. Let W be its first145 bits and take the complete144-bit
head

```text
H=111111111001011011111111111111111111011001100100100000011011111111111111111111011001100100100111011100011110011101110001111100011110111000011100.
```

Both have97 odd letters and

```text
C(W)=3^98+2*C(H),
T_H((n+3)/2)=T_W(n),  original price1/2.
```

The source is odd and at least1019, so the donor is positive integral
and smaller. Integral endpoints force all head parities. This prefix
can be continued aperiodically as products (B A^k_i)^L_i, with
strictly increasing repetition counts L_i and k_i=0 infinitely often.
The gain survives every continuation, including BB recurrence. Thus
putting every such concatenation into a never-certified set is false.
No positive ordinary infinite realization of these symbolic extensions
is asserted; the counterexample is to the word-level never-gain premise.
It does not rule out some other explicitly proved aperiodic avoidance set.

## Reciprocal control and attainment of the minimum

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite nonrepeating reciprocal bound]]. Its proof
uses the parity/residue bijection and distinct actual endpoints: among
length-k words, those with more than3k/5 odd letters number at most
2^(39k/40); the other starts at most2^k inject into k-step endpoints
below2*3^(3k/5). The terminal k indices give

```text
#{i:x_i<=2^k} <= 4*2^(39k/40),
sum_i 1/x_i <= K M^(-1/40), K=8/(1-2^(-1/40)),
```

on a distinct positive segment with minimum at least M. The exact
inequalities5^40<2^55*3^24 and3^24<2^39 give the exponents; dyadic
shell summation gives K. A divergent positive orbit has no repeated
state, so monotone passage to all prefixes is legitimate. The product
identity then gives

```text
L(b)/b=product_(odd t)(1+1/(3x_t))
       <=exp((K/3)M^(-1/40))<=exp(K/3).
```

Thus every divergent source has finite positive completion. If the
divergent set is nonempty, choose one b and consider sources with
L(n)<=L(b). Since L(n)>=n, they lie in the finite set n<=L(b).
The least pair in that nonempty finite set is the global least pair.
This derives attainment conditional on nonemptiness; it gives no
divergence or convergence assertion for any individual source.

At a global minimum with a Z9 word, the ordinary odd predecessor rules
out n=2 modulo3. A Z9 A-parent (8n-5)/9 when integral and a B-parent
(8n-7)/9 when integral are positive at n>=1019 and have price8/9.
They rule out n+5=0 or7 modulo9. These conditions do not force an
admitted member of a paid head family.

## What the completion bound does and does not force

If b_m from the fixed pool diverges, global minimality and the strict
Z9 interval give

```text
L(b_m)>=L(n)>n+5=2^m(b_m+1).
```

Combining with the product bound yields the necessary eventual visit

```text
min_t T^t(b_m)<(K/(3m log2))^40.
```

There is no deadline for that visit. In particular the known first v-m
odd steps cannot be discarded. The bound proves neither a visit in
O(m) steps nor the divergence of one of these donors. Since
2*59^40>60^40 implies K<480, and log2>2/3 by strict convexity
of1/x on[1,2], a donor with m>=240
cannot diverge. It is then bounded and eventually periodic: for a
deterministic positive integer orbit, unboundedness would force
divergence, since repeated visits to a finite set force a cycle.
Convergence to the trivial cycle is not implied. Boundedness of all
tested smaller donors does not contradict minimality of n.

The exact gap is a divergent donor with sufficiently small completion,
or a theorem transferring bounded behavior of this finite pool back to
the source. The uniform product bound alone supplies neither. Likewise,
if n_0 is the least divergent integer, it gives only

```text
n<L(n)<=L(n_0)<=n_0 exp((K/3)n_0^(-1/40)),
```

which localizes a minimum without constructing another divergent source.

## Anchors and controls

A global-minimum word has every prefix clock at least one. A shift
beginning at B has prefix10 of clock3/4, so an anchored avoidance set
containing such a shifted point is not shift invariant. A residue
coordinate alone does not pay that original clock. Finite forbidden
prefix tests establish neither a subshift description nor eventual
finite-type behavior of the minimum's word.

The reciprocal proof needs distinct positive integer states. It does not
apply to repeated traversal of any control cycle. For multiplier5 the
binomial decay threshold above1/2 conflicts with the required compression
threshold below log_5(2). The sign and multiplier therefore cannot be
silently transported. The paid-family evidence replays the native3x-1
and5x+1 cycles using their own carries and clocks, and checks the exact
gain witness above.
