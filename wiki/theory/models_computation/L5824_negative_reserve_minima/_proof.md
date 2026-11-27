---
name: theory/models_computation/L5824_negative_reserve_minima/_proof
desc: "A bounded-final-charge argument, a uniform affine-offset bound, and exact minima in both phases of the negative two-cycle."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5824_negative_reserve_minima/_proof

***

## Conventions

The literal section map on nonnegative integers is

$$S(n)=\begin{cases}(3n+1)/2&n\text{ odd},\\3n/4&n=0\pmod4,\\(n-2)/4&n=2\pmod4.\end{cases}$$

Its inverses are P,U,V as stated. Words act from left to right. Their
multiplier is $\alpha=2^b/3^a$. The same formulas and guards make sense
on dyadic rationals and on the integers of either sign.

If $y-c$ has ternary valuation at least K, guards agree between the actual
integer y and its dyadic shadow c through any word with at most K divisions.
Before the j-th division their difference still has valuation at least
$K-j+1\geq1$. This establishes transfer without dropping an affine offset.

## Negative potential and finiteness

For $c\leq-3$, put $v=-(c+1)\geq2$. In inverse coordinates,

$$P:v\mapsto4v+1,\quad U:v\mapsto(4v+1)/3,\quad V:v\mapsto2v/3.$$

The respective charges are 4,1,-1. The U guard is $v=2\pmod3$ and
the V guard is $v=0\pmod3$. For $W=v(2/3)^s$, the one-step ratios are

$$\frac{16(4v+1)}{81v}\leq\frac89,\qquad
\frac{8v+2}{9v}\leq1,\qquad1.$$

Equality in U holds only at v=2; every other legal U has v>=5 and ratio
at most 14/15. If a word ends with s<=S, and h counts P and U away from
v=2, then

$$2(2/3)^S\leq W_{\rm end}\leq v_0(14/15)^h.$$

Thus h is bounded by the final charge, even when intermediate charge is
unbounded a priori. The exceptional U is 2->3; its only uncharged return is
V:3->2. In c coordinates these are -3,-4. An integer inverse path can reach
this cycle only from that cycle: reversing the path gives its deterministic
forward orbit. It cannot return after leaving.

Off the cycle every U is counted, and monotonicity also gives
$s\geq\log_{3/2}(2/v_0)$. Hence

$$\#V\leq4\#P+\#U-\log_{3/2}(2/v_0),$$

which bounds the entire word length. Starting at -2, the only first inverse
is P to -6, so the same conclusion follows. Starting on -4, remove the
initial VU loops instead of UV. The fixed point -1 is excluded: V loops
there have negative charge. This proves the finiteness assertion.

## A guard-free affine-offset bound

In coordinates w=y+1, the inverse maps are $4w-1$, $(4w-1)/3$, and
$2w/3$. Write a word as $\alpha w-D$. For a divisions,

$$0\leq D/\alpha\leq E_a:=\frac13(3/2)^a.$$

Induct by prepending the first letter. The normalized upper bounds become
$(1+E_a)/4$ for P, $1/4+3E_{a-1}/4$ for U, and $3E_{a-1}/2$ for V.
Each is at most E_a, since E_a>=1/3 and E_a=3E_{a-1}/2. The empty
word has zero offset. This bound includes arbitrarily long P runs.

## Exact minimum in the -3 phase

Let $\delta=Y+3\geq3^K$ and $\alpha_0=(8/9)^{\lfloor K/2\rfloor}$.
The word $(UV)^{\lfloor K/2\rfloor}$ is legal and gives
$\alpha_0\delta-3$. Every allowed word transfers to the integer shadow -3.
There s>=0. An even-trit noncycle word has s>=2; an odd-trit word has
s>=1. Indeed s=0 forces the endpoint v=2 and no strict potential loss,
so the word is a pure cycle. Using
$\alpha=2^{s/2}(8/9)^{a/2}$ shows that every noncycle word with a<=K
has multiplier at least $4\alpha_0/3$.

For K>=3,

$$\frac{2+E_K}{\delta}\leq\frac2{3^K}+\frac1{3\,2^K}
\leq\frac{25}{216}<\frac14.$$

Its actual endpoint plus one is at least
$\alpha(\delta-2-E_K)>\alpha_0\delta$, exceeding the proposed minimum
plus one $\alpha_0\delta-2$. A shorter pure cycle also gives a larger
endpoint. For K=2, a noncycle with a=1 has alpha>=4/3, E_1=1/2;
with a=2 it has alpha>=16/9, E_2=3/4. Substitution at delta>=9 gives
the same strict comparison. A zero-trit word only increases Y.
For K=1, U and P increase Y; the only V must be preceded by P, whose
shortest possibility gives $PV(Y)=(8Y+3)/3>Y$. K=0 is immediate.

## Exact minimum in the -4 phase

Now start at v=3, so s>=-1. An odd-trit word with s=-1 must be
$V(UV)^j$; an even-trit word with s=0 must be $(VU)^j$. In both cases
the endpoint is on the cycle, which cannot be revisited after departure.
Every other odd-trit word has s>=1 and every other even-trit word has
s>=2. For K>=1 the proposed multiplier is

$$\alpha_0=\frac23(8/9)^{\lfloor(K-1)/2\rfloor}.$$

Every noncycle multiplier is at least $2\alpha_0$. Put delta=Y+4.
For K>=2,

$$\frac{3+E_K}{\delta}\leq\frac3{3^K}+\frac1{3\,2^K}\leq\frac5{12}<\frac12.$$

Thus noncycle endpoints are larger. A pure even cycle has multiplier
at least $4\alpha_0/3$ and endpoint alpha*delta-4, versus
alpha_0*delta-3. Since alpha_0*delta>=6 for K>=2, it too is larger.
At K=1, V is legal and minimal; U can occur only after a P and cannot
compete. K=0 permits only P and the empty word. All compared actual states
are nonnegative integers, completing the proof.

## Consequence for a fixed packet prefix

Fix q=4 mod8, q>0, and a post-packet forward word f with its actual
cylinder. Consider originals n=q*8^r-3 and meeting states f(q*9^r-3),
with inverse words using at most 2r+v3(q)+a_f divisions. If such words
capture n for unbounded r, some first integer shadow of f(-3) must be
-1 or lie on the cycle -3,-4.

Indeed every nonintegral dyadic inverse move reduces its binary denominator
exponent. There are finitely many first-integer heads and finitely many words
that stop before that first integer. The latter have fixed positive
multipliers, so their endpoints grow as a positive constant times 9^r and
cannot stay below q*8^r-3 for unbounded r.

At a fixed first integer head c the actual input has form c+lambda*9^r,
lambda>0 fixed. A remaining inverse tail is w -> alpha*w-D. Its trit
count a is at most 2r+C, with C fixed by the head and f. The normalized
offset bound above gives D/alpha=O((9/4)^r), which is negligible against
lambda*9^r. A capture therefore requires

$$\alpha\leq C_1(8/9)^r.$$

Since $\alpha=2^{s/2}(\sqrt8/3)^a$ and a<=2r+C, its final charge s
is bounded above independently of r. At a nonnegative integer shadow c,
the shadow endpoint H(c) is nonnegative and
$H(c)+1\leq\alpha(c+1)$, so alpha>=1/(c+1), a contradiction for large r.
At a negative integer head outside -1,-3,-4, the bounded-final-charge
theorem leaves only finitely many tails, again incompatible with
alpha tending to zero. This proves the stated necessity, including
arbitrarily long possible P runs before applying the offset estimate.

At a -3 cycle head, the exact minimum above gives the maximal legal pure
cycle as the best endpoint within the remaining reserve. The transfer
ratio in
[[theory/models_computation/L5825_cycle_shadow_capture/_proof|the cycle-head construction]]
is independent of r. It gives a capture precisely when it is below one;
at ratio one the complete cycle is cancellation. A -4 head first uses V
when a division remains. These are statements about a fixed prefix and
head. They place no uniform bound on a prefix allowed to grow with r,
and do not cover words reading actual ternary digits beyond the reserve.
