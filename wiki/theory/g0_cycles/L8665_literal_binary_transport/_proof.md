---
name: theory/g0_cycles/L8665_literal_binary_transport/_proof
desc: Local binary addition gives the unique digits, and cyclic weighted cancellation gives the charge identity.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L8665_literal_binary_transport/_proof

***

Write b_(i,j) for the bit of phase i at column j, and h_(i,j) for
its addition carry. With negative-column data zero, the unit row is

$$
b_{i,j}+b_{i,j-1}+h_{i,j-1}+\mathbf1_{j=0}
 =b_{i+1,j-e_i}+2h_{i,j}.
$$

At column zero every bit and carry is one. At later columns put
t_i=b_(i+1,j-e_i). The equation requires b'_i=q_i modulo two,
where q_i=b_i+h_i-t_i, and then h'_i=(q_i+b'_i)/2. Since
q_i is -1, 0, 1 or 2, both outputs are Boolean. The next column is
unique. Phase i stores e_(i-1) bits, so the buffers contain E bits
and the carries another K.

The rational cyclic solution has odd denominators dividing D, hence
well-defined 2-adic expansions. The bit recurrence agrees with its
rows and is unique, proving the digit assertion. If the whole state
becomes zero, all subsequent digits and carries vanish, so each phase
is an ordinary nonnegative integer satisfying the same exact closed
rows. The unique rational solution is positive, making all of these
integers positive. Conversely, an integral positive solution has
finite expansions. After its highest bit and all finite buffer delays,
the displayed row equation forces the carries to vanish too.

For the charge, put f_i=b_i+h_i. Let tau_i encode the length-e_i
buffer of phase i+1 in reverse order: its oldest bit t_i has weight
one and its current bit has weight 2^(e_i-1). The update gives

$$
2f'_i=f_i-t_i+3b'_i,\qquad
2\tau'_i=\tau_i-t_i+2^{e_i}b'_{i+1}.
$$

Multiplication by W_i and summation cancel the cyclic internal bits,
because W_i 2^e_i=3W_(i+1) except at the wrap. The wrap leaves
(3^K-2^E)b'_0. Therefore 2J(next)=J(state)-D b'_0 on every state.
Initially f_i=2 and tau_i=2^(e_i-1). Since
sum_i W_i 2^e_i=3C+D, its initial value is (C-D)/2.

Let r_p be the first p bits of phase zero interpreted as an ordinary
integer. Induction in the update gives, at precision p,

$$
J=\frac{C-Dr_p}{2^p}.
$$

For any odd divisor d>1 of D, the residue of J is multiplied by
2^(-1) at every transition. If d does not divide C, its initial
residue is nonzero and zero is unreachable. If D divides C, all
these divisor residues vanish. Thus the charge is exact integrality
detection, not an additional exclusion of the integer branch.

Full forcing one is used in the initial pulse. A different forcing
must supply its actual digits or a signed integer carry. A different
multiplier changes the addition gates. Applying the unit initial
state to those controls would not test their physical cycles.
