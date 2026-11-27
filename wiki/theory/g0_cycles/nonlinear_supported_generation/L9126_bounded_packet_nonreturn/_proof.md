---
name: theory/g0_cycles/nonlinear_supported_generation/L9126_bounded_packet_nonreturn/_proof
desc: "Exact packet formulas trap real values while a dyadic valuation prevents every return."
tags: []
sources: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9126_bounded_packet_nonreturn/_proof

***

The word w=1111312123 has length 10, total exponent 16 and conductor D=2^16-3^10=6487=13*499. Its native offset-499 cyclic integer states, indexed from zero, are

\[
(7085,10877,16565,25097,37895,14273,21659,16369,24803,18727).
\]

Every edge satisfies 3x_i+499=2^(w_i)x_(i+1), including the closing edge. The states are odd, so the exponents are exact. In particular phases 0 and 3 have exponent one, while phase 9 has exponent three.

For I=[10000,20000), define

\[
b(z)=\begin{cases}1&3z+499<40000,\\2&3z+499\ge40000,\end{cases}
\qquad F(z)=\frac{3z+499}{2^{b(z)}}.
\]

The threshold is z=13167. The first branch maps [10000,13167) into [30499/2,20000), and the second maps [13167,20000) into [10000,60499/4). Both images lie in I.

On the first branch use phases (0,3) and weights

\[
\left(\frac{25097-z}{18012},\frac{z-7085}{18012}\right).
\]

They are positive, sum to one, and give scalar z. Their power moment is two. On the second branch put t=(3z-32897)/36024 and use phases (0,3,9), with weights

\[
\left(\frac{2(1-t)}3,\frac{2t}3,\frac13\right).
\]

Here 0<t<1 throughout the branch. The scalar is z and the power moment is (2/3)*2+(1/3)*8=4. A one-letter carry is one, so the carry condition is automatic in both cases. Evolving the weights to beta_i=alpha_i*2^(w_i-b(z)) gives positive coefficients summing to one at the endpoint F(z). At that endpoint choose the indicated new representation; equality of the scalar makes this a legitimate reset.

For a dyadic z, every coefficient denominator has prime factors only among 2,3,19,79, since 18012=4*3*19*79 and 36024=8*3*19*79. These primes are coprime to 6487. All values remain below 20000, hence strictly below the complete source maximum 37895.

Start z_0=20001/2. If z_i=n/2^s in lowest terms, with n odd and s at least one, then

\[
z_{i+1}=\frac{3n+499\,2^s}{2^{s+b(z_i)}}.
\]

Its numerator is odd. The reduced denominator exponent therefore increases by b(z_i), which is one or two. The infinite path cannot repeat. Checking 80 steps, ending with denominator 2^129, is a regression of these formulas; the preceding parity argument proves nonreturn for all steps.

## The integer-section repair

An ordinary native odd state has a unique exact next exponent. The packet branch rule does not preserve this requirement: at z=10007 it chooses b=1 and gives the even integer 15260, whereas the exact odd successor is 3815 with exponent three, outside I.

The full restricted integer graph has vertices 10001,10003,...,19999. For each vertex x retain its unique exact native successor (3x+499)/2^v2(3x+499) only when it lies in that set. The evidence visits every vertex, marking each path until it exits, reaches a previously finished path or repeats. No path repeats within the set; the 5000 vertices are all covered. Thus no nonempty invariant integer section of this interval exists.

Allowing excursions does change the example. The exact orbit of 10007 has a transient of length 35 and then the cycle

\[
(1199,1,251,313,719,83,187,265,647,305,707,655,77,365,797,1445,2417,3875,3031).
\]

Its maximum 3875 is below the minimum source state 7085. A high transient anchor cannot be used as a periodic source-hull boundary. This observation does not exclude different intervals or coarser source-conditioned constructions.

Dividing the entire example by 499 gives a unit-offset rational source and path, not an ordinary integer source. The argument therefore refutes the claimed general return implication without asserting anything false about an actual positive ordinary unit-offset cycle. Uniform bounded denominators would supply finiteness and a repeated value in a bounded interval, but no such bound follows here from coefficient payment.
