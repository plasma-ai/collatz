---
name: theory/g2_divergence/L4924_guarded_original_graph_acquisition/_proof
title: "Proof of L4924"
desc: "A literal binary cylinder pays one fixed positive source whose graph has slope 17/36 and follows every subsequent depth-two or depth-three unit gap."
tags: []
sources: []
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T20:50:00Z
---

# Proof of L4924

***

## Conventions and original payment

For the literal bit $i$, the positive ternary map in $z=x+1$ is

$$
F_1(z)=3z/2,\qquad F_0(z)=(z+1)/2.
$$

Words are read from left to right. Write
$F_w(z)=(3^{o(w)}z+e(w))/2^{|w|}$, where
$e(w1)=3e(w)$ and $e(w0)=e(w)+2^{|w|}$. Define $I,R_d,U,G,M$ as in
the statement. Direct substitution gives

$$
G F_{UR_3}=F_{1111}M. \tag{1}
$$

The binary cylinder $UR_3 11$ has length 25 and, in $z$ coordinates,
residue $2207740$ modulo $2^{25}$. This follows either by the displayed
recursion for $e$ or from
$z\equiv-e(w)3^{-o(w)}\pmod {2^{|w|}}$.
Its least positive image under $M$ is $352256$, and increasing $z$ by
$2^{25}$ increases $M(z)$ by $16\cdot334611$. Hence $M(z)$ is a positive
integer divisible by 16. The input has $d(n)=v_2(n+1)=2$.
The slope and intercept of $M$ are positive and their sum is less than
one, so $M(z)<z$ for $z\ge1$. Therefore

$$
\frac{J_9(m)}{J_9(n)}
 =\left(\frac{M(z)}z\right)^9 2^{16-8d(m)}
 <2^{-16}.
$$

This is a payment from the original $n$, with no change of original when
the later input word changes.

At clock 23, the last $R_3$ gives $X\equiv5\pmod9$, and the next two
odd letters give $X\equiv0\pmod4$. These imply $G(X)\in\mathbb Z$.
The four-odd source prefix is literal because $16\mid M(z)$.
Equation (1) thus compares actual ordinary trajectories.

## Whole depth-two and depth-three continuation

The exact graph identities are

$$
G F_I=F_I G,\qquad G F_{R_3}=F_{0111}G. \tag{2}
$$

At every input return boundary, $X\equiv5\pmod9$ is preserved by both
return maps, and the next depth at least two supplies $4\mid X$.
Thus the output endpoint in (2) is integral. Integrality of the endpoint
of a prescribed length-$l$ word is equivalent to its input's binary
parity cylinder: the odd numerator $3^{o(w)}$ is invertible modulo
$2^l$. This proves all output guards, not only the formal identities.
Both source branches preserve positivity.

The input return gain is at least $9/8$, so the boundary values tend
to infinity. Equation (2) makes the source boundary values $G(X)$ tend
to infinity too. A deterministic positive integer orbit with an
unbounded subsequence cannot repeat a state, and hence tends to infinity.

The output consists of the prefix $1111$ followed by blocks $110$ and
$0111$. Runs of ones have length at most five in the tail, and at most
six including the prefix. For a literal positive shortcut orbit, current
depth equals the length of its next run of ones. Consequently
$d(T^s m)\le6$ at every clock and

$$
D(T^t m)=\sup_{s\ge0}\{3d(T^{t+s}m)-2s\}\le18.
$$

This proves H2 for this whole language. It does not prove that an
arbitrary H2 input ever acquires this original guard.

## A finite backward certificate

The retained exact witness is

$$
n=36780625642166553222950907,\qquad
m=5868531192183967848055279.
$$

At input clock 73 and source clock 54 both sides of the $G$ relation
equal $11881768730672682431049388028$ in $z$ coordinates. The source word is

$$
111101110111011101110111011101110111011101110111110110.
$$

Its original price satisfies $2^{39}J_9(m)<J_9(n)$. The evidence checks
these integers directly; it does not repeat a backward discovery search
or infer a universal backward-incidence theorem.

## Controls and scope

The payment uses positive ordinary integers and a complete original
binary cylinder; rational shadows alone do not supply it.
Equations (1) and (2) use the literal $3x+1$ branches. In the same
$z=x+1$ coordinate native $5x+1$ has odd branch $(5z-2)/2$,
and these identities do not transfer. Signed controls do not have the
same positive-coordinate dynamics. None of the native control cycles
is excluded by this restricted theorem.
