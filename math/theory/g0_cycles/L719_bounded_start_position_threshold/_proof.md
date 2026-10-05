---
name: theory/g0_cycles/L719_bounded_start_position_threshold/_proof
desc: |
  Proof of L719: positive-orbit growth bounds imply the position
  threshold including its equality case; the ones-run recurrence
  gives depth 85. The firing consequence uses L620(B), while the
  full-profile cylinder and Haar tail consequences assume L620(C).
tags: []
sources: []
created: 2026-09-12T00:43:02Z
updated: 2026-09-12T00:50:34Z
---

# theory/g0_cycles/L719_bounded_start_position_threshold/_proof

***

Notation is that of the
[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|claim
statement, including its finite-domain and conditional hypotheses]].
The fixed cell and band bound are supplied by
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369's certified corner
constants]]. Throughout the actual-orbit argument, x is positive and odd,
`x<2^75`, and `1<=r<=200`. No cycle hypothesis is used.

## Positive-orbit bounds

An odd step with exponent a satisfies `2^a y'=3y+1`, where `a>=1` and
`y,y'>=1`. Hence

    y'+1 <= (3/2)(y+1),
    2^a y' <= 4y.

Since `x+1<=2^75`, iterating the first inequality and multiplying the second
along j odd steps give

    y_j+1 <= (3/2)^j 2^75,
    2^c_j y_j <= 4^j x < 2^(2j+75).

The positive integer lower bound `y_j>=1` is essential. It yields
`c_j<2j+75`, and therefore

    c_j-j < j+75.

At a crossing position j=j_nu, the excess `c_j-j` is exactly D_nu:
all noncrossing letters contribute zero to the excess, and a crossing
contributes delta_i. First-order membership gives `j_1>=r+1`, so
`1<=E_nu=j_nu-r<=j_nu`.

## The position threshold and its boundary

Write `M=K-r>0`. From the preceding bounds,

    (2^D_nu-1)3^E_nu < 2^(3j_nu+75).

Indeed, `D_nu<j_nu+75` and `3^E_nu<=3^j_nu<2^(2j_nu)`. If
`6j_nu+150<=M`, then

    (2^D_nu-1)3^E_nu < 2^(3j_nu+75)
      <= 2^(M/2) < (3/2)^M.

The last strict inequality follows from `2<(3/2)^2`, equivalently `8<9`.
It remains strict when `6j_nu+150=M`. This proves H_nu, including the
equality case of the position guard.

H_nu also ensures a proper prefix. Otherwise `j_nu>=K` would give
`E_nu>=K-r=M`; as `D_nu>=1`,

    (2^D_nu-1)3^E_nu >= 3^M > (3/2)^M,

contradicting H_nu. Thus `j_nu<K`.

## The ones-run recurrence and depth 85

For any positive odd z, put `s=v_2(z+1)` and write `z=2^s u-1` with u odd.
Its first `s-1` odd-map letters are 1: after k such letters, for `k<s`,

    y_k = 3^k 2^(s-k)u-1.

At k=s-1, the next numerator is `2(3^s u-1)`. The term in parentheses is
a positive even integer, so that next letter is at least 2. The first
crossing is therefore exactly at position s. Applying the same identity
after every crossing gives

    j_1 = v_2(x+1) <= 75,
    j_(i+1) = j_i + v_2(y_(j_i)+1).

Every next crossing exists at a finite position by this identity; no
termination or eventual periodicity assumption is involved.

Since `3^5<2^8`, the growth bound on `y_j+1` implies

    v_2(y_j+1) <= log_2(y_j+1)
      <= 75+j log_2(3/2) <= 75+3j/5.

Consequently `j_(i+1)<=8j_i/5+75`. The sequence

    U_nu = 125((8/5)^nu-1)

has `U_1=75` and `U_(nu+1)=8U_nu/5+75`; induction gives `j_nu<=U_nu`.

The depth constant is an exact integer calculation. Put

    J = 27996809277222552507.

Then

    (J-1)5^85 < 125(8^85-5^85) <= J5^85,

so `J=ceil(U_85)`. The remaining arithmetic is

    6J+150 = 167980855663335315192,
    K-200 = 205632218873398596056,
    K-200-(6J+150) = 37651363210063280864 > 0.

Since U_nu increases with nu, every `1<=nu<=85` obeys the position guard
for every `1<=r<=200`. No maximality of depth 85 is claimed. A deeper
crossing can use the position form directly.

## The algebraic comparison and conditional firing

For each crossing put `w_i=2^D_(i-1)(2^delta_i-1)`. These weights telescope:

    beta_nu = sum_(i<=nu) w_i = 2^D_nu-1.

Expanding `G(j_i)=3^K q^j_i-2^K` and using `j_i=r+E_i` gives

    P_nu = 3^K q^r alpha_nu - 2^K beta_nu,
    P_nu-Nq^r
      = 2^K ((3/2)^(K-r)(alpha_nu-1)-(beta_nu-q^r)).

As E_i increases, alpha_nu has denominator dividing `3^E_nu`. Thus
`alpha_nu>1` implies `alpha_nu-1>=3^(-E_nu)`. On H_nu,

    (3/2)^(K-r)(alpha_nu-1) >= beta_nu > beta_nu-q^r,

and hence `P_nu>Nq^r`. Conversely, `beta_nu-q^r>0` because
`beta_nu>=1` and `0<q^r<1`. The displacement identity then shows that
`P_nu>Nq^r` implies `alpha_nu>1`. This proves the asserted equivalence
at every crossing covered by the position guard.

To infer exclusion as a cycle minimum, this claim assumes
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(B)'s
provisional conditional certificate for alpha_nu>1 together with H_nu]].
The position supplement discharges H_nu in its finite domain, so
alpha_nu>1 suffices there under that assumption. The equivalence does not
say that the alpha test detects every DIP or BUDGET exclusion, or that
every candidate passes it.

## Conditional cylinder-position bound

Assume
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(C)'s
provisional independent geometric law for the Haar phase]].
Write `x=2^(r+1)v-1` and `g=v_2(v)`. The first crossing is at
`j_1=r+1+g`. With `h_i=j_(i+1)-j_i`,

    E_nu = g+1+sum_(i<nu) h_i,
    D_nu = sum_(i<=nu) delta_i.

For a full profile fixing g, all nu jumps delta_i and the nu-1 runs h_i,
the assumed law gives its probability as

    2^(-(g+1)) product_(i<=nu) 2^(-delta_i)
      product_(i<nu) 2^(-h_i) = 2^(-E_nu-D_nu).

A residue cylinder in v modulo `2^ell` has Haar mass `2^-ell`.
If it fixes this full profile, it is contained in the profile event.
Comparing their masses gives

    2^-ell <= 2^(-E_nu-D_nu),
    E_nu+D_nu <= ell,
    j_nu = r+E_nu <= r+ell.

This is a conditional consequence of the phase law and the full-profile
property. A cylinder fixing only a pass decision or selected profile
statistics does not meet that hypothesis.

For an integer member satisfying the finite-domain hypotheses, `r=20` and
`ell<=644` imply

    j_nu <= 664,
    6j_nu+150 <= 6*664+150 = 4134 < K-20.

The position proof therefore applies, irrespective of whether nu exceeds
85. A measured modulus near `2^644` at depth near 147 does not construct
a family fixing every required profile with a uniform modulus bound.
Neither the existence of such a family nor complete cut coverage is
asserted here.

## Conditional Haar tail bound

Continue to assume L620(C). Both E_nu and D_nu are sums of nu independent
geometric variables with masses `Pr(k)=2^-k` for `k>=1`: the first
summand of E_nu is g+1. For one such variable X,

    E[(3/2)^X] = sum_(k>=1) (3/4)^k = 3.

Thus each of E_nu and D_nu has `(3/2)` moment `3^nu`. No independence
between the two sums is needed in the following union bound.

The set identity for the defined survival probabilities is

    tau_nu-sigma_nu = Pr(alpha_nu>1 and H_nu fails) >= 0.

Let `M=K-r` and `t=floor(M/8)`. Failure of H_nu implies

    2^(D_nu+2E_nu) > (2^D_nu-1)3^E_nu
      > (3/2)^M > 2^(M/2).

It follows that `D_nu+2E_nu>M/2`, so `D_nu>M/4` or `E_nu>M/8`.
Markov's inequality therefore gives

    Pr(H_nu fails)
      <= 3^nu (2/3)^(M/4) + 3^nu (2/3)^(M/8)
      <= 2*3^nu*(2/3)^t
      < 2^(1+2nu-floor(t/2)).

For the last strict inequality, use `3^nu<2^(2nu)` and pair factors
using `(2/3)^2<1/2`. For `1<=r<=200` and `1<=nu<=85`, the exact
worst-case exponent comparison is

    floor(floor((K-200)/8)/2)-171
      = 12852013679587412082 > 10^18.

This proves the stated bound below `2^(-10^18)`. It bounds a Haar
probability under the assumed phase law. It neither proves H_nu on all
Haar profiles nor controls endpoint discrepancies for a finite interval.
A finite-band exclusion still requires exact integer counts and sound
treatment of every residual candidate.
