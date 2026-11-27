---
name: theory/g2_divergence/L4671_finite_carry_transfer/_proof
title: Proof of the finite-state transfer estimates
desc: Complete binary and ternary guards and the no-repetition bound inside an output odd
  run.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: '2026-10-27T18:00:00Z'
---

# Proof of the finite-state transfer estimates

***

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

## Actual guards

For a fixed positive pair `(n,y0)`, let epsilon_t and eta_t be their actual
parities, and Delta_t their odd-count difference, output minus input. Put

    a_t=(43/64) 3^Delta_t,
    z_y(t)=a_t z_x(t)+b_t.

Then, with no selected or refreshed output word,

    a_(t+1)=a_t 3^(eta_t-epsilon_t),
    b_(t+1)=[3^eta_t b_t+1-eta_t-a_(t+1)(1-epsilon_t)]/2.

For an extended entrance with initial exponent j, use
`Delta_t=j+O_y(t)-O_x(t)` instead; the original three graph starts have j=0.
The state and guard calculations, as well as every closed-walk argument,
are unchanged. An initial exponent is not an unperformed odd step.

The state `(Delta,b)` fixes the input residue modulo 64, since a has binary
valuation -6. One more binary digit fixes the actual output parity and the
next state. The finite automaton exploration is therefore legitimate as a
space of possible finite paths, but has an arithmetic entrance condition.

For Delta=-k<0 put `B=64*3^k*b`. An actual pair has B integral and requires

    43 z_x+B = 0 mod (64*3^k).

For Delta>=0 the corresponding condition is
`43*3^Delta*z_x+64b=0 mod 64`, with 64b integral. These are the complete
binary and ternary guards at an initial state. Later ternary integrality
follows automatically for an already actual pair. A census over n modulo a
power of two alone does not certify the negative-Delta initial states.

If `|Delta|<=K` and `|b|<=B0`, the actual b denominators divide
`64*3^max(0,-Delta)`. Hence these bounds leave finitely many states. This
is the precise finiteness used below, not a real compactness argument.

## A finite set at every clock

Suppose the carry path of one actual pair remains in a finite set F. Its
slopes have a positive minimum and its intercepts are bounded. Thus divergent
input gives divergent output, first along an unbounded sequence and then along
the whole ordinary orbit.

During an uninterrupted output odd run, repetition of a state forces Delta
to return. All input steps between those occurrences were therefore odd.
The intercept then multiplied by `(3/2)^ell`; repetition forces b=0. Thus
nonzero states cannot repeat within one output odd run. At a zero state
`d(y)=d(x)-6`, and as long as the output stays odd both input and output are
odd, so b remains zero. There are at most |F| steps before this terminal
tracking part, or before the output run ends. Consequently

    d(y_t) <= |F| + max_(0<=j<=|F|) d(x_(t+j)),
    D(y_t) <= D(x_t)+5|F|.

This proves H2 transfer. A fixed paid cut m of y0 then contradicts the
minimum. Nothing in the proof supplies a finite F for an arbitrary original.

## Nonzero states at selected clocks

This allows unrestricted states between selected returns. It uses a finite affine-state hypothesis at selected clocks only.

Let the same actual pair have selected clocks `t_0<t_1<...` at which
`(Delta,b)` lies in one finite set F, **all of whose intercepts are nonzero**.
Write N=|F|, M=N+1, `ell_j=t_(j+1)-t_j`, C=6M, and

    E_i=sup_(j>=i) [C*ell_j-2(t_j-t_i)].

This supremum is over the complete future. Then

    D(y_(t_i)) <= (3/4) E_i.

If x diverges, y diverges because the positive slopes and bounded offsets
at these cuts give an unbounded output subsequence. If also
`liminf_i E_i<infinity`, then y is H2. A paid original cut therefore
contradicts the proper minimum. No global bound on slopes, intercepts, or
odd-count defects between the cuts is assumed.

Proof of the envelope. The no-repetition argument of the preceding finite-state argument shows that an
uninterrupted output odd run cannot contain N+1 selected cuts: a repeated
nonzero state would force b=0. For `t_a<=u<t_(a+1)`, therefore,

    d(y_u)<=t_(a+M)-u.

If E_i is infinite the claim is immediate. Otherwise its definition implies

    t_(j+1)-t_i <= (1+2/C)(t_j-t_i)+E_i/C.

Iterate M times. With `G=(1+2/C)^M=(1+1/(3M))^M`, the binomial theorem
gives `G<=sum_(j>=0)(1/3)^j=3/2`. Put `r=t_a-t_i` and `delta=u-t_a`.
Then

    3d(y_u)-2(u-t_i)
      <= (3G-5)r-5delta+(3/2)(G-1)E_i
      <= (3/4)E_i.

Taking the whole future supremum proves the result. The graph anchors have
N=3 and hence C=24. The output odd-run interpretation is literal ternary
depth, and all selected clocks are clocks of the same paid original.



Both conclusions use one fixed positive pair throughout. The estimate at
selected cuts uses an infinite future supremum. Existence of these returns
and their gap envelope for an arbitrary divergent H2 input is open.
