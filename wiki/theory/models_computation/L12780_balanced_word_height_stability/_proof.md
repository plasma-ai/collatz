---
name: theory/models_computation/L12780_balanced_word_height_stability/_proof
title: "Proof of L12780"
desc: "Cyclic discrepancy pivots give both extremal rotations and the exact compatible-path slack."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Proof of L12780

***

For the binary word in
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780]],
write the positive gaps between successive ones as e_0,...,e_(k-1),
with sum p. At a chosen one position set E_0=0 and E_j=sum_(i<j)e_i.
Its fixed-point numerator is

    rho(e)=sum_(j=0..k-1)3^(k-1-j)*2^E_j.

Define H_j=kE_j-pj and extend it periodically: H_k=H_0=0. Rotate
the gap sequence at a minimum of H. Every rotated prefix discrepancy is
nonnegative, hence E_j>=ceil(jp/k). Rotating at a maximum gives
E_j<=floor(jp/k). All coefficients in rho are positive. Consequently
some one-phase is at least rho_plus/D and some one-phase is at most
rho_minus/D.

Every positive one branch increases and every zero branch halves.
A complete minimum must occur at a one position: a zero position would
be followed by a smaller value. A complete maximum follows a one
position, because it cannot follow a zero. The greatest one-phase y
therefore gives complete maximum (3y+1)/2. These observations prove
both inequalities in the statement.

For the balanced mechanical gap sequence, every rotated prefix is between
floor(jp/k) and ceil(jp/k), and the extremal rotations realize these two
bounds. This includes nonprimitive mechanical words. Conversely, equality
for the complete maximum forces equality term by term at the minimum-H
rotation, so E_j=ceil(jp/k) for every j. Taking successive differences
identifies the upper mechanical gap sequence. Equality for the minimum
identifies the lower mechanical sequence in the same way. For an explicit rotation, reduce p/k to coprime p_prime/k_prime and
choose h with h*p_prime=-1 modulo k_prime (h=0 if k_prime=1).
The lower mechanical gap sequence started at h has prefix
floor(j*p_prime/k_prime+(k_prime-1)/k_prime)=ceil(jp/k).
Thus the upper and lower sequences are rotations of the same balanced
necklace, with repetitions when gcd(p,k)>1. At any other rotation the
prefix is floor(j*p_prime/k_prime+r/k_prime), with 0<=r<k_prime,
which lies between the displayed floor and ceiling.

At a minimum-H rotation of an unbalanced word, at least one j with
1<=j<k has E_j>=ceil(jp/k)+1. That term adds at least

    eta=min_(1<=j<k)3^(k-1-j)*2^ceil(jp/k)

to rho_plus. This proves the stated gap. The k=1 words are all balanced,
so the unbalanced clause has k>=2 automatically.

More exactly, put t_j=E_j-ceil(jp/k)>=0 and
c_j=3^(k-1-j)*2^ceil(jp/k). Then

    rho=rho_plus+Delta(t),
    Delta(t)=sum_j c_j*(2^t_j-1).                        (1)

The path retains E_0=0, E_k=p and E_(j+1)-E_j>=1. Its t_j are
not independent variables. An ordinary unit word additionally requires
Delta(t)=-rho_plus modulo D. Neither (1) nor the height bound supplies
such a congruence solution or excludes all of them.

The bound can be sharp with a nontrivial proper divisor. At p=13,k=8,
D=1631, rho_plus=26815 and eta=2592. The word 0101011011011 has
greatest one-phase numerator 29407=rho_plus+eta and gcd(29407,D)=7.
Its full maximum is 44926/1631. Thus geometric strictness alone is not
an amplifier from a proper divisor to full unit integrality. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/balanced_slack|balanced-slack analysis]]
retains this limitation and the cancelled-conductor issue for powers.
