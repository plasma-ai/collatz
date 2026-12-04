---
name: research/moving_height_block_potential/source_carry_phase/source_norms
desc: |
  The unchanged native core, exact maximum-cell charge failures, and a moment repair that retains every original source and its multiplicity.
tags: []
sources: []
created: 2026-10-29T08:50:00Z
updated: 2026-10-29T09:19:35Z
---

# research/moving_height_block_potential/source_carry_phase/source_norms

***

The [[research/moving_height_block_potential/source_carry_phase/carry_states|carry-state tests]]
require a source-dependent exact recognizer or a paid upper cover, and
an actual initial norm. The construction below groups only actual
originals. It therefore preserves exact membership, but its cheapest
constant-on-cell payoff majorant still overcharges the source population.
Its finite failure motivates a moment norm, whose native global payment
remains open.

## Exact original core and reference

Use the original core of
[[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|L11479's native reveal construction]].
For each odd x in [2^h,2^(h+1)), run its raw first accelerated block
until cumulative valuation A>h, without absorption at 1. Let y be its
endpoint, t its odd count, and k the count in its first h shortcut bits.
Then t-k is either 0 or 1. Put epsilon=2^-44 and
H=floor(log2(3^t x/2^A)). The set A_h consists exactly of those originals
satisfying all four guards

    100k<99h,       (1+epsilon)3^(k+1)>2^(h+1),
    (1+epsilon)3^t>=2^A,       H>=h.

From the same actual y run a raw second block to the auxiliary clock
D>H, with odd count u. Define

    F(x)=sqrt(3^(t+u)/2^(A+D))
         if 2^(A+D)<=(1+epsilon)^2 3^(t+u), and 0 otherwise,
    Qhat=sum_(x in A_h) F(x), W_0=2^(h-1), rho=29/30,
    D_h=(6/5)W_0 rho^(2h).

The conditional reference, summed once for every admitted first original,
is

    Lhat=sum_(x in A_h) sum_(j=0)^H binom(H,j)
          sum_(D=H+1)^dmax(t,A,1+j)
             2^(-D) sqrt(3^(t+1+j)/2^(A+D)),
    dmax(t,A,u)=floor(log2((1+epsilon)^2 3^(t+u)/2^A)).

Empty inner sums are zero. HIGH is Qhat-Lhat<=D_h for h>=71.
This Lhat is the first-modulus projection of L9782, not the residue
reference R of L11478. Replacing one by the other requires a separate
reference-change argument. The auxiliary second clock need not equal
the actual second block's moving height; L9782 supplies the specified
upper-cover and clock-exception interface.

## The least constant-on-cell majorant

For terminal length ell and mesh m, compute both carries from the actual
first h-bit word. Let C_s be the terminal length-ell carry, and C_middle
the carry of the prefix of length h-ell, including its actual first bit.
Define

    state(x)=(k,t,A,H,C_s mod3^ell,
              floor(2^m C_middle/2^(h-ell))),
    N_s=|{x in A_h:state(x)=s}|,
    C_max(h;ell,m)=sum_s N_s max_(state(x)=s) F(x).

Thus Qhat<=C_max, and C_max-Lhat<=D_h would imply HIGH at that height.
The maxima and multiplicities are native, not sampled or assigned a
fresh branch law. This is the smallest payoff majorant constant on
each cell. A uniform way to calculate or bound it remains a separate
construction obligation.

At h=22 the coarse partition ell=2,m=4 fails: there are 207193 originals,
66139 with k=t and 141054 with k=t-1. Its exact excess satisfies
(C_max-Lhat)/D_h>1.2021828681. The finer ell=4,m=8 partition pays that
height, but fails at h=28. There it has 10281171 originals, split as
3353206 and 6927965 between the same two families, and 3828442 cells,
1137854 of them with positive maximum. Exact outward enclosures give

    (C_max(28;4,8)-Lhat)/D_28>1.0106230731107887>101/100,
    (Qhat-Lhat)/D_28<0.000134.

For example C_max has the exact lower bound
559627344037229456645463627/18446744073709551616. The checker reconstructs
the reference upper bound from the same complete census before testing
the strict excess. These heights refute the corresponding all-height
cost proposals. They lie below 71 and do not refute HIGH or a maximum
charge restricted to sufficiently large heights.

The all-height fine-charge assertion is recorded as
[[theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment/_index|L12336, with its exact height-28 refutation]].

## Moment repair

For p>1 define the within-cell and global moment costs

    C_p=sum_s N_s^(1-1/p) [sum_(state(x)=s) F(x)^p]^(1/p),
    G_p=N_h^(1-1/p) [sum_(x in A_h) F(x)^p]^(1/p), N_h=|A_h|.

Holder's inequality gives Qhat<=C_p<=C_max and C_p<=G_p.
This pays a cell's actual moment instead of charging its maximum to
every member. It still needs a native moment theorem. The finite tests
below give outward bounds on each excess over Lhat, divided by D_h.

| h | C_max | C_2 | G_(33/32) | Qhat |
| ---: | ---: | ---: | ---: | ---: |
| 20 | <-0.001491 | not used | <-0.004609 | <-0.018796 |
| 22 | <0.062879 | <0.020432 | <0.013655 | <-0.002573 |
| 24 | <0.228019 | <0.066887 | <0.016507 | <-0.001926 |
| 26 | <0.337527 | <0.089121 | <0.016247 | <-0.000360 |
| 28 | >1.010623 | <0.192233 | <0.019351 | <0.000134 |

The [[research/moving_height_block_potential/source_carry_phase/carry_moments|carry-moment construction]]
proves a correctly normalized conditional implication at all heights
above explicit thresholds, and pays its full-carry initial norm. Its
global signed native transport remains the missing input. A larger
small-height panel alone cannot supply that estimate.

## Finite evidence and scope

The shared evidence compiles a bounded integer census, enumerates every
odd original at h=20,22,24,26,28, and reconstructs both first families,
their actual carries and the reference. The h=22 counts, native radicals,
reference, and fine maximum cost are compared with a separate Python
enumeration. No saved success table supplies any comparison.

Cell maxima compare integer powers exactly. Square roots have rational
outward bounds on the 2^-64 mesh. The quadratic cost uses interval
sums of rational F^2, and the small-exponent cost uses integer 64th and
33rd roots. The bounded census simplifies the epsilon guard only after
the Python checker proves that its power thresholds agree for every
tested exponent 0<=P<=80. Overflow guards limit the implementation to
h<=28; it is not an all-height algorithm or certificate.

**Verification record.** The finite failures and conditional norm
inequalities are author-recorded. HIGH, OH, later absolute bounds,
pointwise TAIL, D16 and convergence remain open. The native 3x-1 and
5x+1 controls are retained by the shared evidence; their complete guarded
populations need not equal the plus-map population, even when their
unconditioned parity-word counts agree.
