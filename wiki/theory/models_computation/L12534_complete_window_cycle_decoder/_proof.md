---
name: theory/models_computation/L12534_complete_window_cycle_decoder/_proof
desc: "Adaptive transported windows characterize integral cycle closure and compile every empty residue window with finite literal cost."
tags: []
sources: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/models_computation/L12534_complete_window_cycle_decoder/_proof

***

## Adjacent consistency and closure

The original denominator D is odd and coprime to three, and the
original cyclic numerators are odd. Thus x_r defines a residue class
modulo every power of two. Let W_r=|J_r|. The stated bound implies
W_r<2^{F_r}, so a nonempty window has a unique integer f_r in its
class. Since F_r>=e_r+1, the value

    t_r=(3f_r+1)/2^{e_r}

is an odd integer congruent to x_{r+1} modulo 2^{F_r-e_r}.
It belongs to J_{r+1}. For r<K-1, both t_r and f_{r+1} agree with
x_{r+1} modulo the lesser of their two powers of two, and

    W_{r+1}=3W_r/2^{e_r}<2^{F_r-e_r}/R,
    W_{r+1}<2^{F_{r+1}}.

Their difference is therefore zero.

The full affine word map fixes x_0 and has slope 1/R<1. Hence
J_K is contained in J_0, and W_0=R W_K. The last depth bound gives

    W_0=3R W_{K-1}/2^{e_{K-1}}<2^{F_{K-1}-e_{K-1}}.

Also W_0<2^{F_0}. The same congruence comparison between t_{K-1}
and f_0 now takes place inside J_0 and closes the integer cycle.
The affine map has only one fixed point, so f_0=x_0. Positivity
comes from J_0, and the prescribed valuations are exact because
all f_r are odd. Conversely, an integral cyclic source supplies the
integer in every window. Singleton intervals satisfy the same proof.

## Literal compiler at an empty window

Let M=2^{F_r} and let cc be the class integer immediately below J_r.
Emptiness means the whole interval lies strictly between cc and cc+M,
so Phi=(x_r-cc)/M is strictly between zero and one throughout it.
Take the least actual forward segment of length L whose weight E is
at least F_r. Its recurrence has the form

    3^L x_r+c'=2^E x_end,

with integer c'. Choose integers s,t with s3^L+tM=1, for example
by the centered inverse of 3^L modulo M. The source residue implies
B=(c'+3^L cc)/M is integral. A direct substitution yields

    Phi=s2^{E-F_r}x_end+t x_r+C,
    C=-sB-t cc=-(s c'+cc)/M.

Replace its integer constant with C times the actual unit
U_h=2^{e_h}E_{h+1}-3E_h. The literal vector has support at most
four and mass at most

    |s|2^{E-F_r}+|t|+(3+2^{e_h})|C|.

If its coefficient sum is odd, use U_h-Phi; if even, retain Phi.
Both are strict even-sum images in (0,1), with no additional support
and mass at most the preceding bound plus 3+2^{e_h}. Height is at
most mass. This is a finite explicit construction on the original
word, allowing repeated traversal of it.

For an above-one positive 3x+1 cycle some e_h=1: if all e_h>=2,
every transition from x>1 would strictly decrease. In that case the
unit price is five. It cannot be used uniformly on arbitrary words:
for w=(4), x_0=1/13, a one-coordinate literal unit has coefficient
13. The generic price 3+2^{e_h} remains a valid upper bound.

## Closure rigidity and the remaining gap

A related exact statement makes the limitation visible. If an integer
n agrees with x_0 modulo 2^{A+1}, it follows the prescribed complete
word with exact odd transitions. Its displacement is

    T_w(n)-n=D(x_0-n)/2^A.

If |n-x_0|<2^A/D, this integer displacement has magnitude below
one; it must be zero, and hence n=x_0. Decoding and rigidity identify
the closed integral branch. Neither excludes it.

The replay enumerates all 2843 positive-conductor words with K<=7,
A<=12, three positive nonsingleton enclosures each, and compiles all
42297 fired windows. Five singleton examples and fifteen complete
native cycle repetitions supply further checks. Negative signed
conductors in the 3x-1 controls are checked with larger depths for
soundness; the contraction theorem above is stated only for D>0.
These are author checks of a proved algebraic characterization, not
a finite reduction of cycle exclusion or an independent review.
