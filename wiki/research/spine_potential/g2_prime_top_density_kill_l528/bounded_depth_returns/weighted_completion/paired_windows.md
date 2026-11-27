---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/paired_windows
title: Paired windows, selected classes and exact failures
desc: "The legal paired coordinate, nonvanishing selectors, cyclic target orders, source-filter costs and failed shortcuts, with their exact scope."
tags: []
sources: []
created: 2026-10-26T13:20:17Z
updated: 2026-10-26T13:20:17Z
---

# Paired windows, selected classes and exact failures

***

Put p=243, q=128, R=115 and r=p/q. The paired-depth shortcut class
has the literal integral coordinate

```text
x_i=36v_i-5,  q v_(i+1)=p v_i-9+epsilon_i,
epsilon_i=0 for the depth pair 32 and 1 for 23.
```

It is a proper restricted grammar, not all depth-{2,3} words and not
all H2. The coordinate `y_i=115v_i-9` gives
`q y_(i+1)=p y_i+115epsilon_i` and must retain `y_i=106 mod 115`.
A periodic tail in the v coordinate has its unique two-adic seed in
[8/115,9/115]; it cannot be a positive integer. Consequently every
infinite positive integral paired chain has an aperiodic binary tape.

## Select a nonzero class before estimating height

For constant-column relations `(gamma,t)` put `f=t-9 sum gamma_i`
and `N_s=115 sum gamma_i v_(i+s)+f`. Then

```text
q N_(s+1)=p N_s+115 delta_s,
delta_s=sum gamma_i epsilon_(i+s)-t.
```

[[theory/g2_divergence/L4351_paired_modular_nonvanishing_selection/_index|L4351 proves two exact selectors]]:
f nonzero modulo 5 or 23 forces a nonzero integer value, and a next
defect not divisible by 128 gives exact valuation
`7m+v_2(delta_m)`. A leading normal order modulo 5 or 23 supplies
the first selector; a leading normal order modulo two supplies an odd
next defect. All these existence results leave selected height open.

A separate low-weight fact uses the binary alphabet. If N_0=0 and
`sum|gamma_i|<128`, the first later defect, if any, is a multiple of
128 but has absolute value at most `sum|gamma_i|`: subtract an already
constant binary column. It must vanish. Induction forces the relation
at every shift, and the last nonzero gamma coefficient determines a
finite-state recurrence. The tape becomes eventually periodic. Thus
such a nontrivial low-weight relation cannot vanish on an infinite
positive paired chain. This is an absolute threshold, not a bound for
coefficients growing with m.

## A source-free legal zero line

The exact retained word is `111100000010110001`, with m=6, n=12 and

```text
v_0=389961010600340513669297705657816,
t=-35848908916,
gamma=(-21884509439,-10950369203,-1940841847,12838803096,
       46344884148,8292690286,26805459550,9230180655,-39356694626,
       -23297673840,103093708,36239570644,-14015085231).
```

Its six columns are constant, all thirteen length-six windows are
distinct, `sum|gamma|=251299856273<128^6/2`, and
`128^12 gamma(243/128)=1`. Nevertheless the full v image is
`(115,-115v_0)`, whose primitive pair `(1,-v_0)` evaluates to zero.
Its displayed precision is 126 and its height lies between 2^108 and
2^109. Thus short constant columns, a nonzero source coefficient and
distinct windows do not imply nonzero evaluation. This finite example
does not refute weighted dominance or a cofinal selected-class theorem.

The next full-digit continuation digit is 71, outside {0,1}, and the
next defect is -840602047488, divisible by 128. Also f is divisible
by 115. Both selectors reject the witness, as they must. Its actual
shortcut seed is x_0=36v_0-5; the retained evidence replays the paired
prefix and the affine image. No infinite paired continuation is asserted.

## Cyclic target orders distinguish rank from affordable lifting

Choose an invertible binary circulant of period m and weight w=3m/8,
where m is 40,80 or 160 and `w-9m=0 mod 115`. Extend the period to
length n+m with n=3m/2, and flip only its last bit. Every constant-column
relation avoiding the final target has f=0 modulo 115. Indeed, after
equal cyclic rows are combined, circulant invertibility forces constant
combined coefficients, so f is a multiple of w-9m.

Let u be the inverse of the period polynomial modulo X^m-1. The order
of a coordinate unit in the quotient by the cyclic rows and the constant
row is exactly

```text
c=lcm(denominator(u_i-u_0) for i<m, denominator(w u_0)).
```

To see this, solve `C a+c e=t 1`. Up to cyclic orientation,
`a_i=t/w-c u_i`. Its entries are integral precisely when all
`c(u_i-u_0)` are integral and an integer t can satisfy
`t/w-c u_0 in Z`, equivalently `w c u_0 in Z`. This proves the
minimum, without a search cutoff. A modular escape must use the final
target with a nonzero coefficient divisible by c, so its weighted norm
is at least `115 c r^n`.

The exact target orders retained in the fixtures are:

| m | c |
| --- | --- |
| 40 | 11892754395449825 |
| 80 | 206247125753588769776984719522115520 |
| 160 | 150407356642741558398907316793311846553648470920177857662261812951682925859442823704893948209925073775951200 |

These examples defeat a claim that binary escape norms always stay
within a constant factor of the trivial r^n scale. They do not refute
an eventual `2^(7m-o(m))` bound or repetition-or-completion: their
periodic prefixes already supply affordable repeated windows.

Moving the defect to position 2m makes the leading order-(m+1)
Hankel determinant nonzero, including modulo 23 in all three retained
cases. The additional shifts expose the defect in more coordinates,
and exact selected vectors have substantially smaller weights. The
late version has zero leading determinant despite later rectangular
rank. This motivates selection at leading normal orders, but the
finite improvement is not a uniform integral lifting theorem.

[[theory/g2_divergence/L4352_unit_defect_integral_window_lift/_index|L4352 supplies an exact lift when the first defect is an integer unit]].
Its triangular coefficients are bounded geometrically, and f is
preserved. Its hypotheses already contain a length-(m-1) repetition.
The same claim's bidiagonal binary examples with odd pivot D require
target multiplier D^k. Invertibility modulo two alone cannot replace
an integral unit pivot.

## Source division preserves a useful bound, not nonvanishing

[[theory/g2_divergence/L4354_weighted_source_filter_deflation/_index|L4354 bounds repeated source-filter division]]:
if `gamma=(128X-243)^k beta`, deg gamma<=n, then

```text
U_r(beta)<=binom(n,k)243^(-k)U_r(gamma)
          <=(244/243)^n U_r(gamma).
```

Under `128^m>2 sum|gamma|`, division gains one constant column per
factor, loses one degree, and divides the constant t by -115 each
time. Total original precision `128^(m+n)` stays fixed. The filter
`(243,-371,128)` divides to X-1, so a useful shorter repetition can
sometimes be exposed. The legal zero line above proves that source-free
does not mean nonzero at the integer seed.

## Failed global shortcuts and the remaining repair

A universal exclusion of all small rational legal seeds is false:
y=0 with the all-zero word and y=-1 with the all-one word are height-one
examples of arbitrary length. Even if the word is later extended
aperiodically, the finite claim stays false. A positive-seed version
requires a new proof; it is not equivalent to a short-image test merely
by naming the same lattice.

Formal H2 does not bound return gaps or interior depths. A stage built
by `d=floor((2s+6)/3)`, `s<-s+d+1`, begins at depth two and obeys
`3d-2s<=6`. Concatenating increasingly long stages keeps every stage
start formally pd while the interiors and gaps grow. The finite
staircase in the evidence has endpoints 0,3,19,168,9269 and distinct
designated interval lengths. Grouping starts by their entire future
profile then loses adjacent-row shifts and offers no affordable common
group. The full-tape clock in L4350 replaces that unproved extraction.

The live question is a selected-height theorem in the legal integral
lattice, with the full prefix and content. Controlled saturation is a
tested possible repair. A larger census or an unrestricted rational
Hankel annihilator is not such a theorem.

## Finite calibration and the scalar firing test

For the full-digit ceiling orbit `U(y)=ceil(243y/128)` from y=4,
the retained coefficient vector at m=16,n=36 has l1 norm 476,
constant column value 7015, no source factor, and zero realized value.
Its first defect is -256 at shift 16. Thus the single inequality
`|delta|<=sum|gamma|`, though necessary for binary columns, does not
separate this full-digit zero direction. The columns themselves are
not binary, and the vector need not satisfy other binary restrictions.
The coefficient vector is retained in `evidence/assets/scalar_firing.json`.

A separate exact finite calculation finds the least positive y whose
first k ceiling-map digits lie in {0,115}, without imposing y=106
modulo 115. At k=35 this minimum is

```text
1398767431287985037006256612273899104781619455468090554447568255.
```

The residue of a word is
`-115 sum epsilon_j 128^j 243^(-j-1) mod 128^k`.
Splitting the sum into two banks gives an exact meet-in-the-middle
minimum: sort both residue banks, check the smallest positive sum below
the modulus, and scan the least sums just above it with a descending
pointer. Any pair discarded by that pointer increases at later first-bank
entries and cannot improve the recorded minimum. The all-zero residue
has least positive lift 128^k. The checker compares this method with
exhaustive residue generation through k=20 and retains minimizing words
for k=8,16,20,28,35. The two k=35 banks have 131072 and 262144 entries.
These are finite floors, also valid for the smaller legal residue class,
with no asymptotic extrapolation and no fixed infinite integer seed.
