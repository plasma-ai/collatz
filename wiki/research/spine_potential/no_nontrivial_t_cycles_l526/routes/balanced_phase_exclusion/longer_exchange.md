---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/longer_exchange
desc: |
  A balanced-prefix involution maximizes first-bit pairings within each
  free tail. Shared-prefix winding proves exact right-tail cancellation.
  Ballot-fixed and historical-boundary terms remain unpaid; a repeated
  trivial-cycle control refutes a generic bounded-history payment.
tags: []
sources: []
created: 2026-10-21T02:25:41Z
updated: 2026-10-21T02:25:41Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/longer_exchange

***

This author-recorded attempt by Plasma AI tries to supply the compensation
in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/unit_rotation_balance|unit-rotation
balance]]. Keep that page's original crossing product, residues `z_t`,
survivor events `E_t`, radius `h` and horizon `R`. The target remains a
whole-measure bound strong enough for the explicit repetition consumer.
The longer involution is constructed and its internal cancellation is
proved in the stated regime. Its boundary payment remains open.

## Complement the first balanced prefix

At a time `t` with original position `t+1` free, take the block from that
position to the end of the same free tail. Do not cross a forced bit or
the original word's end. Complement the shortest nonempty prefix `B`
having equally many zeros and ones. If none exists, fix the word.
Call this map `tau_t`.

Complementing `B` preserves its weight. The first return of its partial
sum of `2b-1` to zero is unchanged, so `tau_t` is a mass-preserving
involution of the original product. It flips the bit at `t+1` on every
nonfixed label. Repetitions are retained.

In an unconditioned block of length `L>=1` and weight `j`, the fixed
fraction is exactly

\[
                         |2j-L|/L.                  \tag{63}
\]

For `j>L/2`, every word starting with zero must reach partial sum zero
before ending positive. The involution pairs all these words with words
starting with one. The remaining words are the strictly positive ballot
paths, with count `binom(L-1,j-1)-binom(L-1,j)`, proving (63).
Reverse all bits for `j<L/2`; at equality the full block is balanced.
This is maximal pairing among involutions that flip the first bit,
since the excess starting-bit class cannot be paired within the fiber.
Formula (63) does not describe the conditioned law on `E_t`.

If `B` has length `2r`, a first-return prefix starting with one has its
`i`-th one before its `i`-th zero. Complementation increases each one
position and hence the carry. The difference `L_B` is odd, and the
fixed-weight carry range gives

\[
               1\le L_B\le(2^r-1)(3^r-2^r).          \tag{64}
\]

The full divided-carry jump at time `t` is `J=3^s L_B`, where `s`
counts the ones after `B` in the rotated word. No offset is deleted.

## Shared-prefix winding and right-tail cancellation

Define the exact folding integer by

\[
 z_t(\tau_t w)-z_t(w)=\sigma J-D\kappa_t,
                 \qquad \sigma\in\{-1,1\}.          \tag{65}
\]

Even `kappa_t` gives opposite parity signs; odd `kappa_t` gives equal
signs. A long jump can introduce this extra internal term.

Both words agree in the first `t` original bits. Let `k_t` be their
weight. Literal rotation gives `2^t Delta Z_t=3^k_t Delta Z_0` for
the divided-carry differences. The differences are integers even when
the individual divided carries are half-integral. For two labels in
`E_t`, zero winding gives the same relation for balanced differences.
Subtracting yields

\[
                  2^t\kappa_t=3^{k_t}\kappa_0.       \tag{66}
\]

Thus `3^k_t` divides `kappa_t`. The jump contains the same factor,
because its rotated suffix includes the original common prefix.
Write `J=3^k_t J_red`, `kappa_t=3^k_t nu` and
`y_t=z_t/3^k_t=z_0/2^t`. On `E_t`, the `y_t` are integers and

\[
 y_t(\tau_t w)-y_t(w)=\sigma J_{\rm red}-D\nu,
                  \qquad |y_t|\le h/3^{k_t}.         \tag{67}
\]

There is no automatic divisor gain. The sufficient no-fold condition is

\[
                     J_{\rm red}+2h/3^{k_t}<D.       \tag{68}
\]

It holds uniformly for these exchanges in the original right tail with
`t>=m`. The suffix has `n=A-t<=m` bits and the same first bit in both
labels, giving `J_red=|S(suffix')-S(suffix)|/2<3^n/2`. Hence

\[
 J_{\rm red}/D<(3/4)^m,\qquad
 2h/(3^{k_t}D)<1/(4\,3^{k_t})\le1/4.
\]

Their sum is below one for `m>=2`. Every nonfixed right-tail pair
whose labels both survive therefore cancels exactly in parity. The
large remaining-tail dilation prevents this same automatic argument
on the left tail.

## The full boundary and its first-failure transfer

Put `chi_t(w)=(-1)^z_t(w)`. Among surviving labels, let `F_t` be
those fixed by `tau_t`, `B_t` those whose partners are outside `E_t`,
and `O_t` the nonfixed labels whose partners survive but whose winding
`kappa_t` is odd. Pairing all remaining internal orbits gives

\[
 \mathbb E[\mathbf1_{E_t}\chi_t]
 =\mathbb E[\mathbf1_{F_t}\chi_t]
  +\mathbb E[\mathbf1_{B_t}\chi_t]
  +\mathbb E[\mathbf1_{O_t}\chi_t].                   \tag{69}
\]

There is no factor two on the last term: `O_t` counts both labels.
It is empty in the right-tail regime above. The remaining terms retain
their original masses and history.

Split `B_t` by the partner's first failed test `j<=t`, with
`E_(-1)=Omega`. The involution gives an injective, mass-preserving map

\[
                B_{t,j}\longrightarrow E_{j-1}\setminus E_j.
                                                               \tag{70}
\]

This accounting supplies no contraction discount. A charge placed at
time `j` and propagated at `q=401/800` has only `q^(t-j)` of its
value at time `t`. Equation (70) supplies the original mass, not that
discounted amount. Charging every old loss in full gives only `1-p_t`;
using it again at later times does not prove the weighted terminal budget.

The actual partner history has the formula, for `w in E_t`,

\[
 z_i(\tau_t w)=\operatorname{bal}_D
       \bigl(2^{t-i}3^{k_i}(y+\sigma J_{\rm red})\bigr),
 \quad y=z_0(w)/2^t,\quad 0\le i\le t.                \tag{71}
\]

Here `k_i` is the original prefix weight. This follows by literal
rotation along the common prefix and retains every fold. Current
closeness cannot replace the partner's history.

## A late partner may have failed at time zero

Consider the proposed payment that pairs each nonfixed boundary label
with its `tau_t` partner and assumes a uniformly bounded delay since
that partner's failure. The following family refutes this premise using
deep positive conductors and actual repetitions. Its density is outside
the nontrivial-cycle strip; it tests the stated local mechanism, not a
properly target-specific estimate.

For even `m>=6` take

\[
 w=(01)^m,\quad A=2m,\quad K=m,\quad
 D=4^m-3^m,\quad t=A-4=R-1.
\]

This word lies in the preferred crossing slice and has `S(w)/2=D`.
All its errors vanish. Its remaining free block at time `t` is `101`.
Complementing the first balanced prefix `10` changes its final `0101`
to `0011`. For the partner `w'`, direct carries give

\[
            z_0(w')=3\,2^{A-4}>h,\qquad
            z_t(w')=3^{m-1}\le h.                    \tag{72}
\]

The first integer is below `D/2`, so it is already balanced. The
second inequality is equivalent to `11*3^(m-1)+1<=4^m`, which holds
at six and is preserved on increasing `m`. Also `R=A-3` in this
family. The nonfixed partner failed at time zero but is currently close
at the final filter step. Transport, deepness and exchange geometry
alone cannot justify a bounded-history payment.

This does not exclude a different matching or a use of the nontrivial
density fence. It shows why historical failures cannot simply be assumed
recent. Any hypothetical nontrivial closing labels must likewise remain
in the measure: charging their late occurrences by unsigned mass would
require paying that mass times `D` near the terminal horizon.

## Post-mortem and remaining construction

The longer involution repairs the adjacent exchange's inability to cross
an equal-bit prefix. It removes every fixed label in balanced remaining
fibers, gives the exact unconditioned fixed fraction otherwise, and
proves internal cancellation on the right tail. These are held
author-level interfaces.

The signed ballot-fixed and historical-boundary terms are still unpaid.
Odd-winding interiors are an additional left-tail obligation. The
recent-partner payment fails at the scope of its premises by (72).
A repair must transfer charge across different original prefix/lift
fibers, with an affordable initial budget and all subsequent discounts.
No such transfer is constructed; calling the unpaid sum a potential
does not bound it.

The route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|finite
evidence]] checks the involution, its fixed counts, literal jumps and
late-boundary control. The full statements rest on the proofs here;
the signed estimate and L526 remain open.
