---
name: theory/g0_cycles/L2795_dual_clock_spacing_descent
desc: "Reversed shortcut convolution has an exact crossing identity and a conditional integer descent guard using the missing multiples of three."
tags: []
sources: []
id: L2795
statement: |
  Let x be a primitive nontrivial positive ordinary shortcut cycle,
  with binary word b of length N and K ones. Put v_j=b_(-j-1),
  z_j=-2x_(-j)-1, R_(j+1)-R_j=v_j, and D=2^N-3^K>0.
  Suppose beta_t>=0, not all zero, have denominators coprime to D;
  periodic integer carries c_j make sigma(j)=j-c_j a permutation
  modulo N; and H_(i+N)=H_i+K with f_i=H_(i+1)-H_i in {0,1}
  satisfies Z_j=sum_t beta_t 3^R_(j-t)=2^c_j 3^H_(sigma(j)).
  Then the decoded target is a whole positive integer shortcut cycle
  with the same counts and a source-conditioned decorated inverse.
  Write u_j=Z_j/2^(j+1), omega_(j,t)=beta_t 3^R_(j-t)/Z_j, and
  E_j=(sum_(i>j,sigma(i)<sigma(j))u_i
      -sum_(i<j,sigma(i)>sigma(j))u_i)/(2u_j), over integer lifts.
  Its reversed original-coordinate target is sum_t omega_(j,t)x_(-(j-t))
  minus E_j/2. If -E_j/2-sum_t omega_(j,t)floor(3 rank(x_(-(j-t)))/2)<1
  for every j, a nonrotation target has smaller maximum and decreases
  the original rank (primitive odd period, odd maximum). Here rank counts
  larger source shortcut phases. Carry span at most three suffices.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:49:13Z
---

# theory/g0_cycles/L2795_dual_clock_spacing_descent

[[theory/g0_cycles/_index|..]]

***

## Literal transport

Reversing a shortcut edge gives z_(j+1)=(2z_j+1)/3^v_j for
z_j=-2x_(-j)-1. Its exponent is zero or one. Extend all prefixes and
carries to integer indices. Let C_v=sum_j 2^(N-1-j)3^R_j. Multiplying
the convolution rows by 2^(N-1-j), summing a traversal, and reindexing
both permutations gives, modulo the full D,

\[
 3^{H_0}C_f=\left(\sum_t\beta_t2^{-t}\right)C_v \pmod D.
\]

Moving an index by N multiplies its weight by 3^K/2^N, which is one
modulo D. All coefficient denominators and 2,3 are units there. Thus
ordinary closure transfers to the whole dual target. Its fixed phases
are integers, since their denominator divides D. Their numerators and
D are odd, so z' is odd and y=-(z'+1)/2 is integral. Decoding reversed
edges gives the usual shortcut map: an exponent zero decodes an even
source and an exponent one decodes an odd source. The decoded binary
word has N steps and K odd steps. Its affine fixed-point numerator is
positive and D>0, proving positivity of every rotation.

The inverse is source-conditioned: retain relative source prefixes,
carries, and r_j=H_(sigma(j))-R_j. Its normalized row is
sum_t beta_t 3^(R_(j-t)-R_j)=2^c_j 3^r_j. Those decorations restore
the admitted source word and its unique fixed point. No arbitrary
target decoration is promised an ordinary inverse.

## Crossings with the convergent tail

Put a_j=3^R_j/2^(j+1). Its period ratio rho=3^K/2^N is below one.
The correct convergent expression is the future tail

\[
 z_j=-\frac{\sum_{i\geq j}a_i}{2a_j},\qquad
 \bar z_j=-\frac{\sum_{i\geq j}u_i}{2u_j}
          =\sum_t\omega_{j,t}z_{j-t}.
\]

The carry row identifies u_j with the target atom at sigma(j).
Subtracting the two future index sets gives z'_(sigma(j))=bar z_j+E_j
with precisely the signed finite crossings in the statement. Thus the
decoded original coordinate is the weighted source average minus E_j/2.
All crossings have |i-j|<R, where R=max c-min c; the sums are finite
even when their integer lifts cross many displayed periods.

For an adverse term in -E_j/2, put l=sigma(i)-sigma(j)>0 for i<j.
Then l<=R-1 and its contribution is
u_i/(4u_j)=2^(-l)3^(H_(sigma(j)+l)-H_(sigma(j)))/4, at most
(3/2)^l/4 because f is binary. Target labels are distinct. Dropping
the favorable terms yields

\[
 -E_j/2\leq\frac14\sum_{l=1}^{R-1}(3/2)^l.
\]

For R<=3 this is at most 15/16<1 (and is zero at R=0).

## Spacing and the original rank

A positive ordinary shortcut cycle contains no multiple of three.
Such a phase would have only its doubled even predecessor, and repeated
backward doubling cannot lie in a finite positive cycle. Its maximum
M_T has an odd predecessor, since an even predecessor would be larger.
Hence M_T=(3x+1)/2 is 2 modulo three. Counting down from M_T through
integers not divisible by three shows that the r-th largest distinct
phase is at most M_T-floor(3r/2). The stated guard therefore makes every
target phase less than M_T+1 and hence at most M_T.

If a target attains M_T, determinism makes it the same cycle, so a
nonrotation target has strictly smaller maximum. Its primitive shortcut
period divides N, with the corresponding number of odd phases dividing
K; hence its primitive odd period is at most K. Also
M_T=(3M_odd+1)/2: the maximum is the immediate image of the largest odd
phase, and all later even divisions decrease it. The original rank
therefore falls. The nontrivial source gives N<2K by its odd product
identity; a same-count target cannot repeat the trivial (1,0) word.

## Standing and controls

**Standing.** Author-recorded proof, tier 0. The
[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|three exact dual certificates check full rows, inverse decorations and crossing sums]].
The binary rational witness passes the refined guard, and the
prime-186793 witness has actual primitive odd period five. These
rational sources do not supply the ordinary hypothesis.

At forcing d the decoded correction is -d E/2, changing the guard.
For multiplier five the analogous span-three estimate is 35/32,
which is not below one; the missing-multiples spacing also changes.
Negative forcing changes the sign and positivity analysis. Thus no
unchanged exclusion is carried to the required controls.

## Roadmap

The conditional consumer is proved. A uniform joint construction of
the target, admissible coefficients and accepted guard remains open;
[[research/g0_cycles/nonaffine_words/residue_transducer/dual_clock|the retained dual tests state that gap]].
