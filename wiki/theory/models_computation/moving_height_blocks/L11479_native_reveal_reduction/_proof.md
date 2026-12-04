---
name: theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_proof
desc: |
  Exact native parity reveals express the phase residual and give a sufficient aggregate odd-imbalance estimate for the two-block core.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:40:00Z
---

# theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_proof

***

## Original population and auxiliary clock

Use the native core and common-interval inventory of
[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|L9782]],
including both first-word families k=t and k=t-1. Put epsilon=2^-44,
rho=29/30, lambda=(1+sqrt(3))/(2sqrt(2)), W_0=2^(h-1), and
K_h=(49/18)W_0 rho^(2h). For each odd original 2^h<x<2^(h+1), run its
raw first block to endpoint y, with counts t,A. Let k be its first-h-bit
odd count, and H=floor(log2(3^t x/2^A)). The set A_h consists exactly of
these native originals satisfying

    100k<99h,
    (1+epsilon)3^(k+1)>2^(h+1),
    (1+epsilon)3^t>=2^A,
    H>=h.

Define dmax(t,A,u)=max{d:2^(A+d)<=(1+epsilon)^2 3^(t+u)}. From the actual
integer y run the raw second word until its valuation D first exceeds H;
let u be its odd count. This auxiliary clock need not equal the actual
height of y on extra inventory paths. The contribution to Qhat_core is
sqrt(3^(t+u)/2^(A+D)) if D<=dmax(t,A,u), and zero otherwise. This is
L9782's upper cover, not a redefinition of B^2.

## The guarded reveal identity

For m known second shortcut bits, 1<=m<=H+1, containing u ones and with
the initial bit forced odd, define the reference value

    V_m(t,A,H,u)=sum_(j=0)^(H+1-m) binom(H+1-m,j)
      sum_(d=H+1)^dmax(t,A,u+j)
        2^(m-d-1) sqrt(3^(t+u+j)/2^(A+d)).           (2)

An empty inner range is zero. This counts the remaining proper parity
bits and the terminal zero run followed by its odd endpoint. At m=1,
summing (2) over A_h is exactly Lhat_core, the first-modulus projection
of L9782. It is a reference calculation, not a random-bit assertion about
native sources.

After the H+1 proper bits, if r further terminal zeros are known, the
conditional value is

    sum_(d=H+1+r)^dmax(t,A,u)
       2^(H+r-d) sqrt(3^(t+u)/2^(A+d)).

Revealing the terminal odd bit gives the actual contribution to Qhat_core.
Once the power guard is impossible, the zero value may be frozen. Reveal
the actual bits of each y and freeze a source after its contribution is
known. Let Delta_r sum the changes at reveal depth r over the entire
original set A_h. Each source has finitely many nonzero changes, so

    Qhat_core-Lhat_core=sum_(r>=1) Delta_r.           (3)

This is ordinary telescoping, with no independence assumption. Therefore
sum_r max(0,Delta_r)<=(6/5)W_0 rho^(2h) would prove HIGH. That estimate
is open. The positive part must follow summation over the entire original
population at the same reveal depth.

## An unguarded reference with fixed reveal multipliers

Keep A_h and the native Qhat unchanged, but drop the second power guard
only from the reference. Put

    a0=sqrt(3)/(2sqrt(2)-1),
    c0=1/[2(1-2^(-3/2))], delta=2-sqrt(3),
    M_0(x)=sqrt(3^t/2^A) a0 lambda^H.

For the actual shortcut map T(n)=(3n+1)/2 on odd n and n/2 on even n,
let b_r(x)=T^r(y) mod 2, 1<=r<=H, and define

    M_r(x)=M_(r-1)(x)[1+delta(2b_r(x)-1)].

Freeze M after r=H. The two reference multipliers are exactly
2/(1+sqrt(3)) and 2sqrt(3)/(1+sqrt(3)); their average in the defined
reference is one. No corresponding native conditional average is used.
If u counts the ones in all H+1 proper bits, then direct multiplication
and the geometric terminal sum give

    M_H(x)=c0 sqrt(3^(t+u)/2^(A+H+1)).

Every native terminal D>=H+1. Its guarded Qhat contribution is therefore
at most M_H(x)/c0, including zero contributions rejected by the guard.

## Pay the initial reference, isolate the native input

Let I_h=sum_(x in A_h) M_0(x). L9782's projection proof already drops the
second power guard in its positive upper sum. Explicitly, H>=h,
t<=k+1 and A>=h+1 give

    sqrt(3^t/2^A)<=sqrt(3/2) sqrt(3^k/2^h),
    sum_first sqrt(3^t/2^A)<=b1 W_0 lambda^h,
    b1=3sqrt(2)/(1+sqrt(3)).

The last inequality uses the exact binomial count of native first words.
Since a0*b1<3/2,

    I_h<(3/2)W_0 lambda^(2h).

Define the native signed increments and their aggregate positive variation
by

    U_r(h)=delta sum_(x in A_h, H(x)>=r) (2b_r(x)-1)M_(r-1)(x),
    P_h=sum_(r>=1) max(0,U_r(h)).

All sums are finite; for example H<(h+1)log2 3. Telescoping now yields

    Qhat_core<=c0^-1[I_h+sum_r U_r(h)]
             <=c0^-1[I_h+P_h].                     (4)

The proposed sufficient native input is

    OH: P_h<=(1/2)W_0 rho^(2h), for every h>=71.    [OPEN]

If OH holds, lambda<rho and c0^-1=2-1/sqrt(2)<4/3 give
Qhat_core<(8/3)W_0 rho^(2h). By L9782, the full actual core weight is
at most the clock-exception payment plus (1+epsilon)Qhat_core. Hence

    W_core<[(8/3)(1+2^-44)+49/2304]W_0 rho^(2h)
          <(49/18)W_0 rho^(2h)=K_h.

The final rational margin is 678604832765/19791209299968. This proves
the conditional implication OH => CORE2. OH is not asserted to imply
HIGH, whose projection uses a smaller guarded reference.

## Integrality, failed stronger claims, and controls

The same original integer determines k,t,A,y,H and every revealed bit.
The full first carry is in y; it is never replaced by a rational lift or
a new independent source. The only averaging law used is the explicitly
defined reference. OH concerns the whole original population, not each
source, count fibre, parity cell, or conditional history.

The stronger all-height sign assertion Delta_r<=0 is false: at h=4 the
only admitted original is 27 and Delta_1>0.3866083135251906. Exact radical
enclosures also give Qhat_cell>7 Lhat_cell for the retained four-source
cells at heights 75 and 90; the reflected plus/minus pair at height 90
still has Qhat_pair>3 Lhat_pair. Their originals and replay are in the
[[research/moving_height_block_potential/source_carry_phase/reveal|native reveal construction]].
These failures do not refute the aggregate allowance in OH.

The algebraic reveal identity and positive terminal domination also hold
for the positive 3x-1 control, so neither alone excludes its cycles.
For 5x+1, the analogous reference parity factor exceeds 1 and cannot
give this decay payment. Native control replays retain sources 5,17 for
3x-1 and 13,17,27 for 5x+1. None descends at the sixteen tested block
boundaries. No control is silently treated as a 3x+1 convergence proof.

Both aggregate inequalities, CORE2 itself, relative weighted contraction
at later boundaries, D16 and convergence remain open.
