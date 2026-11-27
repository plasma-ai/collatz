---
name: theory/g0_cycles/L2116_macro_context_rigidity/_proof
desc: "Disjoint ordinary domains make word maps distinct; a local numerator bound and the full conductor force replacement rigidity."
tags: []
sources: []
created: 2026-10-26T15:56:48Z
updated: 2026-10-26T15:56:48Z
---

# theory/g0_cycles/L2116_macro_context_rigidity/_proof

***

Write the unreduced map of a chronological word T as

$$F_T(X)=(p_TX+c_T)/q_T,\qquad
p_T=3^{v_T},\quad q_T=2^{u_T},$$

where v_T=12a_T+10b_T and u_T=17a_T+16b_T. Concatenation has
c_(UV)=p_V c_U+q_U c_V. Both choices of coordinate in the statement
have nonnegative offsets, and a mixed word has a positive offset.

## Ordinary domains distinguish the word maps

An integer final value of a word implies integer values at all its
intermediate boundaries. Indeed, reduction of its numerator modulo any
prefix denominator q_P leaves p_suffix times the prefix numerator;
the multiplier is odd. Hence every prefix denominator divides its
numerator.

For W, the integer input domain of A is odd, since 111031013 is odd,
whereas B requires divisibility by 2^16. For Y the two domains are
703 modulo 2^17 and 31 modulo 2^16, respectively. They are disjoint.
Suppose two different words have the same counts and the same c_T.
Their p_T and q_T also agree. Choose an ordinary input in the residue
class solving p_T X+c_T=0 modulo q_T. Both final values, and hence all
their intermediate values, are ordinary. The first letter is forced by
the disjoint domains; cancelling it repeats the argument. The words
must agree, a contradiction. Thus different equal-count words have
different unreduced offsets.

## A uniform upper bound for a window numerator

For either coordinate let M_A=3^12 and M_B=2^16. Each letter's
offset is less than 256 times its M, and both its numerator multiplier
and denominator are at most M. Expanding a word of L letters into its
L nonnegative forcing contributions therefore gives

$$0\le c_T<256L\prod_{j\in T}M_j
 \le256v_T\,2^{8v_T/5}. \tag{1}$$

The final estimate uses 3^5<2^8. In particular, two equal-count
windows R,R' of weight w have

$$0<|c_{R'}-c_R|<256w\,2^{8w/5} \tag{2}$$

when they are distinct. The nonzero assertion is the domain argument
above. The factor 256 covers the fixed coefficient 111031013, as well
as the smaller Y offsets. It is not uniform under arbitrary forcing
rescaling.

## The full conductor exceeds the local difference

Let D=2^u-3^v for the whole source. Positive closure implies D>0.
The qualified L328 consequence is

$$D>\frac{3^v}{720v^{14}}. \tag{3}$$

For every integer v>=20000,

$$\frac{3^v}{720v^{14}}>256v\,2^{196v/125}. \tag{4}$$

Here are exact constants proving the entire tail. First 3^125>2^198.
Put j=floor(v/125)>=160, so v<125(j+1). The comparisons

$$4^{160}>184320(125\cdot161)^{15},\qquad
4\cdot161^{15}>162^{15}$$

imply by induction that 4^j>184320(125(j+1))^15. Therefore
2^(2v/125)>=4^j>184320v^15, which together with 3^125>2^198
proves (4). If w<=49v/50, equations (2)-(4) give

$$0<|c_{R'}-c_R|<D. \tag{5}$$

Write the full words as P R Q and P R' Q. Their equal-count
windows have the same p_R,q_R, so their full numerator difference is

$$c_{PR'Q}-c_{PRQ}=q_Pp_Q(c_{R'}-c_R). \tag{6}$$

Their conductors are equal. If both fixed points were ordinary, D
would divide both full numerators, and hence (6). Since D is coprime
to six, it would divide c_(R')-c_R, contrary to (5). This proves the
replacement assertion. The first paragraph lets the same argument start
at any cyclic position.

## Separated contexts

Suppose a primitive ordinary cyclic word has equal proper blocks T at
two different cyclic positions, with v_T>=v/50. Rotate the source to
those two positions and write the resulting words T R and T R'. The
rotated fixed points are ordinary, and the two complementary windows
have equal counts and weight v-v_T<=49v/50. Primitivity ensures R
and R' are distinct. Equation (6), or the replacement assertion,
gives a contradiction. No consecutive power hypothesis is used.

For the cyclic Q equations, put W_i=3^(10l_(i-1)) V_i. They imply
that all V_i are odd ternary units. After A_W, the value is
2^(16l_i) V_(i+1); after j of the following l_i B_W maps it is
3^(10j)2^(16(l_i-j)) V_(i+1). These are ordinary positive values,
so the expansion supplies the stated source. Reduce the word to its
primitive period before applying the context conclusion.

## Scope

The proof requires ordinary closures of the same literal maps, not merely
inverse congruences for rational words. It gives no replacement target:
it excludes a proposed ordinary replacement. A new independent argument
forcing a forbidden repeated context would validly exclude the source;
no such supplier is assumed here. Changing the forcing changes (1),
changing the multiplier changes (3), and negative values need not give
D>0. Thus the sign, multiplier-five and forcing-59 comparison maps do
not satisfy this theorem's data.
