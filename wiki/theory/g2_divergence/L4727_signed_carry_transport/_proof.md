---
name: theory/g2_divergence/L4727_signed_carry_transport/_proof
title: Proof of signed carry transport
desc: A negative-scale lattice estimate and a centered-carry run comparison prove the stated transport clauses.
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:12:00Z
---

# Proof of signed carry transport

***

**Verification record.** Complete author derivation, with exact finite
tests linked from the claim. No independent review is recorded.

## Actual recurrence and the lower scale bound

Use the claim's two histories and notation. Direct substitution gives

$$q_{j+1}=\frac{3q_j-1+2^{-s_j}}{2^{a_j}}. \tag{1}$$

At s=-k<0, q=2^k y-x is an odd integer. Set D=3q-1, which is
nonzero. The two useful identities are

$$3x+1=3\,2^k y-D,\qquad 2^a q'=D+2^k. \tag{2}$$

If 2^k<=|D|, the claimed bound is immediate. Otherwise the first
identity has summands of different valuations, so a=v2(D) and
2^a<=|D|. The second then gives

$$2^k\le C2^a+|D|\le(C+1)|D|\le(C+1)(3C+1). \tag{3}$$

Thus s>=-B at every clock. This uses bounds on both q and q' and
ordinary integrality; it is not an assumption on orbit height.

## Divergence, potential and the negative branch

On a divergent original, x_j tends to infinity. Inequality (3) gives
y_j>=2^-B(x_j-C), so the companion odd states tend to infinity.
Every intervening shortcut even state is at least its following odd
state. Thus the whole companion shortcut history diverges.

By L4706 both histories have finite positive limiting potentials and
P_j=3^j/2^L_j tends to infinity. With P'_j=3^j/2^E_j,

$$\frac{y_j}{P'_j}=2^{s_0}\left(\frac{x_j}{P_j}+\frac{q_j}{P_j}\right).$$

The bounded second term vanishes, proving the potential identity.
If s>=0 from J onward and q_k<0 at some k>=J, put p=-q.
Negativity is absorbing by (1), and

$$p_{j+1}=\frac{3p_j+1-2^{-s_j}}{2^{a_j}}
 \ge\frac{3p_j}{2^{a_j}},\qquad
p_j\ge p_k\frac{P_j}{P_k}\longrightarrow\infty.$$

This contradicts bounded carry. Hence q>=0 on that tail. A convergent
pair may have bounded negative carry because its multiplier need not
tend to infinity.

For the H2 part assume |s|<=S and |q|<=C with integer bounds.

## A future-envelope characterization

For a positive shortcut history put d_t=v2(x_t+1), and

    W(t)=sup_(u>=t) [3d_u-2(u-t)].

One has d_(t+1)>=d_t-1: an odd step decreases depth by exactly one,
and an even state has depth zero. Thus d_(t-h)<=d_t+h.

H2 is equivalent to W(t) being bounded on a cofinal set of times.
The forward direction follows from W(t)=3d_t at a pd time.
Conversely suppose W(t)<=B along a cofinal sequence, with B>=0 fixed.
Set J=floor(B/2)+1 and take t>=J. Write S_u=3d_u-2u. For u>=t,

    S_u <= B-2t < -2(t-J) <= S_(t-J).

The maximum of S on [t-J,infinity) is therefore attained in the
finite interval [t-J,t-1]. Any maximizing r is pd. Also

    d_r <= d_t+(t-r) <= B/3+J.

These r are cofinal, proving H2. This uses actual depths, including
their one-step backward bound, rather than a general record sequence.

## Run matching from the centered carry

Define

    r_j=q_j-1+2^(-s_j)
       =(y_j+1)/2^(s_j)-(x_j+1).

It lies in 2^(-S)Z and |r_j|<=R=C+1+2^S. Choose H>=1 least with
3^H>2^H*2^S*R, and put K=(2S+1)H.

Consider the D=d_y(E_j) vertices of one complete companion odd run,
j,...,j+D-1. Every internal transition has e=1. On such a transition

    s'=s+a-1 >= s,
    r'=(3r+2-2^a)/2^a.

There are at most 2S transitions with a>=2, hence at most 2S+1
maximal blocks whose internal edges have a=e=1. Within such a block
r'=3r/2. If nonzero, a block has at most H vertices, by the nonzero
lattice lower bound 2^(-S) and the upper bound R.

There is at most one zero block. Indeed r<0 is absorbing while e=1,
and r=0 followed by a>=2 becomes negative. A positive r can enter
zero, but cannot return after leaving it. Consequently all vertices
outside the possible zero block number at most K.

If there is a zero block, let j' be its first vertex and Z its number
of vertices. Then j'<=j+K, D<=Z+K and d_x(L_(j'))>=Z. If there is
no zero block, D<=K and choose j'=j. In both cases,

    j <= j' <= j+K,
    d_y(E_j) <= d_x(L_(j'))+K.                 (2.1)

The chosen j' is within the same companion odd run, so
E_(j')-E_j=j'-j. Therefore

    L_(j')-E_j <= K+S-s0,
    3d_y(E_j)-2E_j
      <= 3d_x(L_(j'))-2L_(j')+5K+2S-2s0.    (2.2)

All positive-integer ternary odd runs are finite, since their initial
depth is the finite valuation v2(y+1). No future periodicity, merge,
bounded original depths, or eventual orientation is assumed.

## Envelope transport

Fix t and let u=t+s0+S. Since |s0|<=S, u>=t. If E_j>=u then
L_j=E_j-s0+s_j>=t, so the L_(j') selected in (2.1) is also >=t.
Applying (2.2) and adding 2u yields

    3d_y(E_j)-2(E_j-u) <= W_x(t)+5K+4S.

At even companion times depth is zero. Taking the supremum gives

    W_y(t+s0+S) <= W_x(t)+5K+4S.             (3.1)

The envelope characterization now transfers H2 from x to y. Reverse the histories:
the new scale is -s and new normalized carry is -2^s q, bounded by
2^S C. The same proof gives the converse.

If the bounds hold only eventually, discard a finite odd-clock prefix
and restart both clocks at zero with the current s as the new s0.
H2 is unchanged by a finite prefix, so the same conclusion follows.

## Scope and controls

The result uses ordinary integer states in the lattice gap for r.
A bounded real or formal centered carry need not have that gap.
The result transfers H2 conditionally and supplies neither a positive
companion, a paid inverse tail, nor a divergence exclusion.

For a general odd multiplier A>=3 and offset b=+/-1, the exact pair
law is q'=(Aq-b+b2^(-s))/2^a. With c=b/(A-2), the centered quantity
r=q-c+c2^(-s) obeys, on e=1,

    r'=(A*r+c*(2-2^a))/2^a.

On a=e=1 it expands by A/2. For c>0 the negative half-line is
absorbing; for c<0 the positive half-line is absorbing. Zero exits
into that absorbing side at a>=2. Signed cycles and quinary paths
therefore remain compatible with the mechanism. A full control-map
H2 theorem is not needed or asserted here; their run-depth conventions
and the signed fixed point require their own stated scope.

The lower-scale argument uses D=Aq-b, a nonzero integer, and gives
2^(-s)<=(C+1)(AC+1) for either control. For 3x-1 the negative-branch
recurrence is p'=(3p-1+2^-s)/2^a, so the growth inequality used for
the positive ternary divergence clause is unavailable. For 5x+1 the
pair recurrence alone supplies no ternary occupancy theorem or
ordinary-source occurrence. Neither control is excluded.
